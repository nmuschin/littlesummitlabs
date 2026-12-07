#!/usr/bin/env bash
# Rebuild the brand kits (studio, Waymark Study, the Polestar trio), the site's favicons and the zip downloads from source.
#
#   pip install fonttools
#   npm install --no-save playwright && npx playwright install chromium
#   brew install imagemagick        # or: apt install imagemagick zip
#   tools/build.sh
#
# The colours, marks and wordmark sizes live in tools/build_*.py; change them there,
# never in the generated SVGs. Plus Jakarta Sans is fetched from Google Fonts into
# tools/.fonts (git-ignored) the first time this runs.
set -euo pipefail
cd "$(dirname "$0")/.."

FONTS=tools/.fonts
mkdir -p "$FONTS"
for w in 500 700 800; do
  f="$FONTS/PlusJakartaSans-$w.ttf"
  if [ ! -s "$f" ]; then
    # A non-browser User-Agent makes the css2 API answer with TrueType URLs.
    url=$(curl -fsS -A "curl" "https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@$w" | grep -o 'https://[^)]*\.ttf' | head -1)
    curl -fsS -o "$f" "$url"
  fi
done

build_kit() { # name prefix
  local dir="brand/$1"
  rm -rf "$dir/svg" "$dir/png"
  python3 "tools/build_$2.py" "$FONTS" "$dir/svg"
  node "tools/rasterize_$2.js" "$dir/svg" "$dir/png"
  (cd "$dir/png" && convert favicon-16.png favicon-32.png favicon-48.png favicon.ico)
}

build_kit little-summit-labs littlesummit
build_kit waymark-study waymark

# The three Polestar side projects share one script; their icons are copied into each repo by hand.
python3 tools/build_polestar_trio.py "$FONTS" brand/polestar-trio
node tools/rasterize_polestar_trio.js brand/polestar-trio

# TrialRun: the app icon and its podcast cover. Copied into nmuschin/TrialRun by hand.
python3 tools/build_trialrun.py "$FONTS" brand/trialrun
node tools/rasterize_trialrun.js brand/trialrun

# Waymark Study ships as a Next.js app; these names follow the App Router's metadata files.
next=brand/waymark-study/nextjs-src-app
mkdir -p "$next"
cp brand/waymark-study/svg/favicon.svg "$next/icon.svg"
cp brand/waymark-study/png/favicon.ico "$next/favicon.ico"
cp brand/waymark-study/png/apple-touch-icon-180.png "$next/apple-icon.png"
cp brand/waymark-study/png/social-card-1200x630.png "$next/opengraph-image.png"

# The site's own icons and link-preview image.
cp brand/little-summit-labs/svg/favicon.svg favicon.svg
cp brand/little-summit-labs/png/favicon.ico favicon.ico
cp brand/little-summit-labs/png/apple-touch-icon-180.png apple-touch-icon.png
cp brand/little-summit-labs/png/social-card-1200x630.png assets/social-card.png

# One zip per kit for the brand page. -X leaves out extra file attributes.
mkdir -p brand/downloads
for kit in little-summit-labs waymark-study; do
  rm -f "brand/downloads/$kit-brand.zip"
  (cd brand && zip -qrX "downloads/$kit-brand.zip" "$kit")
done

echo "Rebuilt brand/little-summit-labs, brand/waymark-study, brand/polestar-trio, brand/trialrun, the site icons and brand/downloads."
