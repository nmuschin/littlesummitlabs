# Polestar trio: icons

The three Polestar side projects share one look: a graphite tile (`#2B2F37` → `#1D2026`, top to bottom), with one accent each. Text is converted to outlines, so no font is needed. Chosen on 2026-12-02 from the sketches at https://claude.ai/artifact/UcFFAT3miur1JQM9pcLzuv.

| App | Icon | Accent | Where it's used |
|---|---|---|---|
| MileMarker | An odometer, 0 4 2, with the last wheel turning 7 → 8 in green | `#17854D`, dark `#2BB673` | `AppIcon` and `AccentColor` in nmuschin/MileMarker |
| Poley Remote | A key fob with the lock button lit in orange | `#D96C00` (the app's existing accent) | `AppIcon` in nmuschin/poley-remote |
| ChargeLedger | A battery whose charge bars are ledger rows | gold `#FFC83D`, icon only | GitHub social preview and `docs/brand/` in nmuschin/ChargeLedger |

## Files

| File | Use |
|---|---|
| `<app>/app-icon.svg`, `app-icon-1024.png` | Full-bleed 1024 square for iOS icon slots, which apply their own corner mask. The PNG has no alpha, as the App Store requires. |
| `<app>/tile.svg` | Rounded tile for READMEs and docs |
| `chargeledger/tile-512.png` | ChargeLedger's tile as a PNG |
| `chargeledger/social-preview.svg`, `social-preview-1280x640.png` | GitHub social preview. Upload it in the repo's Settings → General → Social preview; GitHub has no API for it. The gold curve is decoration, not data. |

## Rebuilding

Edit `tools/build_polestar_trio.py`, never the generated files, then run `tools/build.sh` (or just the two lines for this kit in it). Copy the results into the app repos by hand.

Steer clear of Polestar's star emblem, its wordmark and the Polestar 2's real outline: these apps use an unofficial API, and their icons shouldn't suggest Polestar made them.
