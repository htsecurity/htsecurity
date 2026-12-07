#!/usr/bin/env bash
# Usage: render.sh <page.html?query> <width> <height> <out.png> [scale]
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
page="$1"; w="$2"; h="$3"; out="$4"; scale="${5:-1}"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --default-background-color=00000000 --force-device-scale-factor="$scale" \
  --window-size="$w,$h" --virtual-time-budget=3000 --screenshot="$out" "file://$DIR/$page" >/dev/null 2>&1
echo "$out"
