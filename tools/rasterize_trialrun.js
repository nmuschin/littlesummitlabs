// Render TrialRun's SVGs to PNG with headless Chromium. Usage: node rasterize_trialrun.js <dir>
// Reads the SVGs from build_trialrun.py and writes the PNGs beside them, all opaque
// (the App Store rejects icons with alpha, and Apple Podcasts wants RGB artwork). The podcast cover
// is a JPEG to keep it small; podcast apps download it often.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const [dir] = process.argv.slice(2);

// [svg file, output name, width]; height follows the SVG's aspect ratio
const jobs = [
  ['app-icon.svg', 'app-icon-1024.png', 1024],
  ['tile.svg', 'tile-512.png', 512],
  ['podcast-cover.svg', 'podcast-cover-3000.jpg', 3000],
];

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const [src, out, width] of jobs) {
    const svg = fs.readFileSync(path.join(dir, src), 'utf8');
    const [, vw, vh] = svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
    const height = Math.round((width * Number(vh)) / Number(vw));
    await page.setViewportSize({ width, height });
    const sized = svg.replace(/width="[^"]*" height="[^"]*"/, `width="${width}" height="${height}"`);
    await page.setContent(`<html><body style="margin:0;background:transparent">${sized}</body></html>`);
    const jpeg = out.endsWith('.jpg');
    await page.screenshot({ path: path.join(dir, out), type: jpeg ? 'jpeg' : 'png', ...(jpeg ? { quality: 90 } : {}),
      omitBackground: src === 'tile.svg', clip: { x: 0, y: 0, width, height } });
  }
  await browser.close();
  console.log(`rendered ${jobs.length} images`);
})();
