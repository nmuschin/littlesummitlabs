"""Build the icons for the three Polestar side projects (MileMarker, Poley Remote, ChargeLedger).

All three share a graphite tile with one accent each; text is converted to outlines so no font is needed.
Usage: python3 build_polestar_trio.py <fontDir> <outDir>
Writes <outDir>/<app>/app-icon.svg (full-bleed, for iOS icon slots), tile.svg (rounded, for READMEs),
and for ChargeLedger social-preview.svg (1280x640, GitHub's social preview).
"""
import os
import sys

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONT_DIR, OUT = sys.argv[1], sys.argv[2]

GRAPHITE_TOP, GRAPHITE_BOTTOM = "#2B2F37", "#1D2026"
PAPER, GRAY = "#F5F5F7", "#A4A7AE"
GREEN, GOLD, ORANGE, ORANGE_DEEP = "#2BB673", "#FFC83D", "#FF8A1F", "#D96C00"

fonts = {w: TTFont(os.path.join(FONT_DIR, f"PlusJakartaSans-{w}.ttf")) for w in (500, 700, 800)}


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
            f'<stop offset="0" stop-color="{GRAPHITE_TOP}"/><stop offset="1" stop-color="{GRAPHITE_BOTTOM}"/>'
            f'</linearGradient></defs><rect width="{w:g}" height="{h:g}" rx="{rx:g}" fill="url(#{gid})"/>')


# --- Marks, drawn on a 100 x 100 grid -------------------------------------------------------------

def odometer():
    """MileMarker: an odometer window, 0 4 2 in white, the last wheel turning 7 -> 8 in green.

    Digits on the wheel sit 22 apart, so the whole 7 shows with the top of the 8 rolling in below.
    """
    d = lambda t, x, y: text_path(t, 700, 21, x, y, anchor="middle")
    return (
        '<defs><linearGradient id="mmwin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#08090B"/>'
        '<stop offset=".5" stop-color="#15171B"/><stop offset="1" stop-color="#08090B"/></linearGradient>'
        f'<linearGradient id="mmroll" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F8F58"/>'
        f'<stop offset=".5" stop-color="{GREEN}"/><stop offset="1" stop-color="#1F8F58"/></linearGradient>'
        '<clipPath id="mmcell"><rect x="68" y="36" width="17" height="28" rx="2.5"/></clipPath></defs>'
        '<rect x="11" y="32" width="78" height="36" rx="8" fill="#3A3F49"/>'
        '<rect x="13" y="34" width="74" height="32" rx="6.5" fill="url(#mmwin)"/>'
        '<g fill="#1E2127"><rect x="15" y="36" width="17" height="28" rx="2.5"/>'
        '<rect x="33" y="36" width="17" height="28" rx="2.5"/><rect x="51" y="36" width="16" height="28" rx="2.5"/></g>'
        f'<path fill="{PAPER}" d="{d("0", 23.5, 57.5)} {d("4", 41.5, 57.5)} {d("2", 59, 57.5)}"/>'
        '<g clip-path="url(#mmcell)"><rect x="68" y="36" width="17" height="28" fill="url(#mmroll)"/>'
        f'<path fill="#0C0D10" d="{d("7", 76.5, 53.5)} {d("8", 76.5, 75.5)}"/></g>'
        '<rect x="13" y="34" width="74" height="8" rx="4" fill="#fff" opacity=".05"/>'
    )


def key_fob(hole):
    """Poley Remote: a key fob with the lock button lit in the app's orange. `hole` is the ground colour."""
    return (
        '<defs><linearGradient id="prfob" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/>'
        '<stop offset="1" stop-color="#DADDE3"/></linearGradient></defs>'
        '<ellipse cx="52" cy="90" rx="18" ry="3" fill="#000" opacity=".25"/>'
        '<rect x="31" y="9" width="38" height="80" rx="19" fill="url(#prfob)"/>'
        '<rect x="34" y="12" width="32" height="74" rx="16" fill="none" stroke="#fff" stroke-width="1.2" opacity=".8"/>'
        f'<circle cx="50" cy="21" r="4.2" fill="{hole}"/>'
        f'<circle cx="50" cy="43" r="10" fill="{ORANGE}" stroke="{ORANGE_DEEP}" stroke-width="1.5"/>'
        '<rect x="45.5" y="43" width="9" height="7" rx="1.5" fill="#fff"/>'
        '<path d="M47.3 43 v-2.6 a2.7 2.7 0 0 1 5.4 0 V43" fill="none" stroke="#fff" stroke-width="1.9"/>'
        '<circle cx="50" cy="63" r="7.5" fill="#C9CDD4"/><circle cx="50" cy="79" r="5" fill="#C9CDD4"/>'
    )


def ledger_battery(cut):
    """ChargeLedger: a battery whose charge bars are ledger rows, split by a margin line in `cut`."""
    return (
        f'<rect x="40" y="12" width="20" height="8" rx="2.5" fill="{PAPER}"/>'
        f'<rect x="24" y="20" width="52" height="68" rx="10" fill="none" stroke="{PAPER}" stroke-width="5"/>'
        f'<g fill="{GOLD}"><rect x="31" y="69" width="38" height="12" rx="2.5"/>'
        '<rect x="31" y="54" width="38" height="12" rx="2.5"/>'
        '<rect x="31" y="39" width="24" height="12" rx="2.5" opacity=".9"/></g>'
        f'<path d="M41 38 V83" stroke="{cut}" stroke-width="2.5"/>'
    )


# --- Files ----------------------------------------------------------------------------------------

def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}" '
            f'role="img" aria-label="{label}"><title>{label}</title>{body}</svg>\n')


def write(app, name, content):
    os.makedirs(os.path.join(OUT, app), exist_ok=True)
    with open(os.path.join(OUT, app, name), "w") as f:
        f.write(content)


def icon_pair(app, label, mark):
    # app-icon: full-bleed square, because iOS applies its own corner mask. tile: rounded, for docs.
    write(app, "app-icon.svg", svg(1024, 1024, ground("g", 1024, 1024)
                                   + f'<g transform="scale(10.24)">{mark}</g>', f"{label} app icon"))
    write(app, "tile.svg", svg(100, 100, ground("g", rx=22.5) + mark, label))


icon_pair("milemarker", "MileMarker", odometer())
icon_pair("poley-remote", "Poley Remote", key_fob(GRAPHITE_BOTTOM))
icon_pair("chargeledger", "ChargeLedger", ledger_battery(GRAPHITE_BOTTOM))

# ChargeLedger's GitHub social preview, 1280 x 640. The gold curve is decoration, not data.
card = (
    ground("g", 1280, 640)
    + f'<g opacity=".14" fill="none" stroke="{PAPER}" stroke-width="2"><path d="M0 520 H1280 M0 560 H1280 M0 600 H1280"/></g>'
    + f'<path d="M720 600 C830 470 990 455 1170 545" fill="none" stroke="{GOLD}" stroke-width="10" stroke-linecap="round" opacity=".35"/>'
    + '<g transform="translate(120 170) scale(3)">' + ground("gt", rx=22.5) + ledger_battery(GRAPHITE_BOTTOM) + '</g>'
    + f'<path fill="{PAPER}" d="{text_path("ChargeLedger", 800, 96, 480, 300, tracking=-2)}"/>'
    + f'<path fill="{GRAY}" d="{text_path("What a Polestar 2 really costs per mile", 500, 36, 484, 368)}"/>'
    + f'<path fill="{GOLD}" d="{text_path("Home Assistant · Python · cost, efficiency, charging loss", 500, 26, 484, 420)}"/>'
)
write("chargeledger", "social-preview.svg", svg(1280, 640, card, "ChargeLedger"))
print(f"wrote {OUT}/milemarker, poley-remote, chargeledger")
