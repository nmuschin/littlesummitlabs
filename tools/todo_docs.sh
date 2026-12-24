#!/usr/bin/env bash
# Make Word and PDF copies of TODO.md, named "Little Summit Labs To-Do <Last updated date>".
#
#   npm install --no-save docx@9
#   brew install --cask libreoffice     # or: apt install libreoffice; gives soffice for the PDF
#   tools/todo_docs.sh [output folder]  # default: the current folder
#
# Formatting lives in tools/todo_docs.js (0.5" margins are the default).
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$(cd "${1:-.}" && pwd)"
DATE="$(grep -m1 -oE 'Last updated [0-9]{4}-[0-9]{2}-[0-9]{2}' "$REPO/TODO.md" | cut -d' ' -f3)"
NAME="Little Summit Labs To-Do $DATE"
node "$REPO/tools/todo_docs.js" "$REPO/TODO.md" "$OUT/$NAME.docx"
zip -qd "$OUT/$NAME.docx" '*/' 2>/dev/null || true   # drop folder entries docx-js adds
SOFFICE="$(command -v soffice || echo /Applications/LibreOffice.app/Contents/MacOS/soffice)"
"$SOFFICE" --headless --convert-to pdf --outdir "$OUT" "$OUT/$NAME.docx" >/dev/null
echo "$OUT/$NAME.docx"
echo "$OUT/$NAME.pdf"
