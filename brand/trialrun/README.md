# TrialRun: icon and podcast cover

A speech bubble holding a small forest plot: two study rows, the dashed line of no effect, and the pooled result as a coral diamond on the benefit side. The app speaks and you answer, about trial results. Chosen on 2026-12-07 from the sketches at https://claude.ai/artifact/SGPU9QHLMyABnniY8fUrcM. Text is converted to outlines, so no font is needed.

## Colours

| Role | Hex |
|---|---|
| Navy, gradient top | `#1C3A66` |
| Navy, gradient bottom (and the plot lines) | `#0E2140` |
| Coral, the diamond | `#FF6B5A` |
| App accent, light / dark | `#D23F33` / `#FF6B5A` (coral darkened to 4.7:1 on white for tinted text) |

## Files

| File | Use |
|---|---|
| `app-icon.svg`, `app-icon-1024.png` | Full-bleed 1024 square for the iOS icon slot, which applies its own corner mask. No alpha, as the App Store requires. |
| `tile.svg`, `tile-512.png` | Rounded tile for READMEs and docs |
| `podcast-cover.svg`, `podcast-cover-3000.jpg` | The podcast's cover art: the same mark with "TrialRun" and "Drive-time MSL drill" under it. 3000 × 3000 RGB JPEG, as Apple Podcasts asks. In nmuschin/TrialRun it lives at `podcast/artwork/cover.jpg` and is copied into each build. |

## Rebuilding

Edit `tools/build_trialrun.py`, never the generated files, then run `tools/build.sh` (or just its two TrialRun lines). Copy the results into nmuschin/TrialRun by hand.

Avoid medical crosses, pills and stethoscopes (the deck's framing rule avoids any claim of clinical practice), and anything that looks like a journal's masthead.
