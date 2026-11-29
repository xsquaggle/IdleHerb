#!/bin/sh
# Makes the Latin subset of Galmuri9 that the game ships (packages/game/src/assets/fonts).
# Galmuri is a bitmap-style pixel font under the SIL Open Font License 1.1 with no reserved font
# name; the full family is the npm package `galmuri`. Needs `pip install fonttools brotli`.
#   npm pack galmuri@2.40.3 && tar xzf galmuri-2.40.3.tgz && tools/fonts/subset_galmuri.sh package/dist
set -e
SRC="${1:?folder with Galmuri9.ttf}"
OUT="$(dirname "$0")/../../packages/game/src/assets/fonts"
pyftsubset "$SRC/Galmuri9.ttf" --unicodes="U+0020-007E,U+00D7,U+2022,U+2026,U+2019,U+2013" \
  --flavor=woff2 --layout-features='' --no-hinting --output-file="$OUT/Galmuri9-latin.woff2"
cp "$SRC/LICENSE.txt" "$OUT/Galmuri-OFL.txt"
