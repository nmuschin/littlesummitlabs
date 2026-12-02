// Render the Polestar trio SVGs to PNG with headless Chromium. Usage: node rasterize_polestar_trio.js <outDir>
// Reads <outDir>/<app>/*.svg from build_polestar_trio.py and writes the PNGs beside them.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const [outDir] = process.argv.slice(2);

// [app, svg file, output name, width] (height follows the SVG's aspect ratio)
const jobs = [
  ['milemarker', 'app-icon.svg', 'app-icon-1024.png', 1024],
  ['poley-remote', 'app-icon.svg', 'app-icon-1024.png', 1024],
  ['chargeledger', 'tile.svg', 'tile-512.png', 512],
  ['chargeledger', 'social-preview.svg', 'social-preview-1280x640.png', 1280],
];

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const [app, src, out, width] of jobs) {
    const svg = fs.readFileSync(path.join(outDir, app, src), 'utf8');
    const [, vw, vh] = svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
    const height = Math.round((width * Number(vh)) / Number(vw));
    await page.setViewportSize({ width, height });
    const sized = svg.replace(/width="[^"]*" height="[^"]*"/, `width="${width}" height="${height}"`);
    await page.setContent(`<html><body style="margin:0;background:transparent">${sized}</body></html>`);
    // App icons must be opaque (App Store rejects alpha), so only the tile keeps a transparent background.
    await page.screenshot({ path: path.join(outDir, app, out), omitBackground: src === 'tile.svg', clip: { x: 0, y: 0, width, height } });
  }
  await browser.close();
  console.log(`rendered ${jobs.length} PNGs`);
})();
