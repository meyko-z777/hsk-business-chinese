#!/bin/bash
# Print every HSK 1 lesson page to one PDF (macOS + Google Chrome). Run from the repository root.
set -e
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TMP=$(mktemp -d)
PAGES="p1 p2 p3 p4 chart u01 u02 u03 u04 u05 u06 u07 u08 u09 u10 words"
i=10
for p in $PAGES; do
  "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=3000 \
    --print-to-pdf="$TMP/$i-$p.pdf" "file://$PWD/hsk1/$p.html?print" 2>/dev/null
  i=$((i+1))
done
"/System/Library/Automator/Combine PDF Pages.action/Contents/MacOS/join" -o print/HSK1-business-chinese.pdf "$TMP"/*.pdf
rm -rf "$TMP"
echo "print/HSK1-business-chinese.pdf"
