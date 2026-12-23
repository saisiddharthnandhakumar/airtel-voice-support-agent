#!/bin/sh
# Rebuilds deck/airtel-pitch.pdf from build.py and values.json (macOS, needs Google Chrome)
set -e
cd "$(dirname "$0")"
python3 build.py
P=$(mktemp -d)
URL=$(python3 -c 'import pathlib;print(pathlib.Path("deck.html").resolve().as_uri())')
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --no-pdf-header-footer --user-data-dir="$P" --print-to-pdf="$PWD/airtel-pitch.pdf" "$URL" 2>/dev/null
