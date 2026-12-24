"""Build TrialRun's icon and podcast cover: a speech bubble holding a small forest plot, on navy with a coral diamond.

Text is converted to outlines so no font is needed.
Usage: python3 build_trialrun.py <fontDir> <outDir>
Writes app-icon.svg (full-bleed, for the iOS icon slot), tile.svg (rounded, for READMEs)
and podcast-cover.svg (square, the same art with the name under it, for Apple Podcasts).
"""
import os
import sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONT_DIR, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

NAVY_TOP, NAVY = "#1C3A66", "#0E2140"
CORAL = "#FF6B5A"
WHITE = "#FFFFFF"

fonts = {w: TTFont(os.path.join(FONT_DIR, f"PlusJakartaSans-{w}.ttf")) for w in (500, 800)}


def text_path(text, weight, size, x, baseline, anchor="start", tracking=0):
    """Outlined text as an SVG path `d`. anchor="middle" centres on x by advance width."""
    font = fonts[weight]
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    scale = size / font["head"].unitsPerEm
    width = sum(hmtx[cmap[ord(c)]][0] for c in text) * scale + tracking * (len(text) - 1)
    if anchor == "middle":
        x -= width / 2
    pen = SVGPathPen(gs)
    cx = x
    for ch in text:
        name = cmap[ord(ch)]
        gs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, cx, baseline)))
        cx += hmtx[name][0] * scale + tracking
    return pen.getCommands()


def ground(gid, w=100, h=100, rx=0):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{NAVY_TOP}"/><stop offset="1" stop-color="{NAVY}"/>'
            f'</linearGradient></defs><rect width="{w:g}" height="{h:g}" rx="{rx:g}" fill="url(#{gid})"/>')


def mark():
    """The mark on a 100 x 100 grid: a speech bubble with two study rows (point estimate and
    confidence interval), the dashed line of no effect, and the pooled result as a coral diamond
    on the benefit side of the line."""
    return (
        f'<path d="M28 66 L24 84 L44 66 Z" fill="{WHITE}"/>'
        f'<rect x="14" y="16" width="72" height="52" rx="16" fill="{WHITE}"/>'
        f'<path d="M62 23 V61" stroke="{NAVY}" stroke-width="2" stroke-dasharray="3 3" opacity=".55"/>'
        f'<path d="M34 30 H56 M30 40 H54" stroke="{NAVY}" stroke-width="2.5" stroke-linecap="round"/>'
        f'<g fill="{NAVY}"><rect x="41" y="26.5" width="7" height="7" rx="1"/><rect x="38" y="36.5" width="7" height="7" rx="1"/></g>'
        f'<path d="M30 53 L43 46.5 L56 53 L43 59.5 Z" fill="{CORAL}"/>'
    )


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}" '
            f'role="img" aria-label="{label}"><title>{label}</title>{body}</svg>\n')


def write(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)


# Full-bleed square, because iOS applies its own corner mask; and a rounded tile for docs.
write("app-icon.svg", svg(1024, 1024, ground("g", 1024, 1024) + f'<g transform="scale(10.24)">{mark()}</g>',
                          "TrialRun app icon"))
write("tile.svg", svg(100, 100, ground("g", rx=22.5) + mark(), "TrialRun"))

# Podcast cover: the same mark, a little smaller and higher, with the name and a subtitle under it.
# Kept square and full-bleed; Apple Podcasts rounds the corners itself.
cover = (
    ground("g")
    + f'<g transform="translate(18 4) scale(.64)">{mark()}</g>'
    + f'<path fill="{WHITE}" d="{text_path("TrialRun", 800, 13, 50, 76, anchor="middle", tracking=-.25)}"/>'
    + f'<path fill="{WHITE}" fill-opacity=".8" d="{text_path("Drive-time MSL drill", 500, 5.5, 50, 86, anchor="middle")}"/>'
)
write("podcast-cover.svg", svg(100, 100, cover, "TrialRun podcast cover"))
print(f"wrote {OUT}/app-icon.svg, tile.svg, podcast-cover.svg")
