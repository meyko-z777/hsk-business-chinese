#!/bin/bash
# Print every lesson page of each level to one PDF (macOS + Google Chrome). Run from the repository root.
set -e
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
JOIN="/System/Library/Automator/Combine PDF Pages.action/Contents/MacOS/join"
pdf_level() {  # $1 = folder, $2 = output name, rest = pages
  local dir=$1 name=$2; shift 2
  local TMP; TMP=$(mktemp -d); local i=10
  for p in "$@"; do
    "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=3000 \
      --print-to-pdf="$TMP/$i-$p.pdf" "file://$PWD/$dir/$p.html?print" 2>/dev/null
    i=$((i+1))
  done
  "$JOIN" -o "print/$name" "$TMP"/*.pdf; rm -rf "$TMP"; echo "print/$name"
}
pdf_level hsk1 HSK1-business-chinese.pdf p1 p2 p3 p4 chart u01 u02 u03 u04 u05 u06 u07 u08 u09 u10 words
pdf_level hsk2 HSK2-business-chinese.pdf q1 q2 u01 u02 u03 u04 u05 u06 u07 u08 u09 u10 words
