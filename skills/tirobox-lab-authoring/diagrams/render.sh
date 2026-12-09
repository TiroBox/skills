#!/bin/sh
# render.sh file.svg [more.svg ...]: each SVG to a PNG beside it at 2x (the SVG is removed), with the
# skill's own Inter and JetBrains Mono. PANGOCAIRO_BACKEND=fc is required on macOS:
# without it the renderer ignores this fontconfig and falls back to a system font.
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
cache=${TMPDIR:-/tmp}/tirobox-fontcache
mkdir -p "$cache"
conf=$cache/fonts.conf
cat >"$conf" <<EOF
<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig><dir>$here/fonts</dir><cachedir>$cache</cachedir></fontconfig>
EOF
for svg in "$@"; do
  PANGOCAIRO_BACKEND=fc FONTCONFIG_FILE="$conf" rsvg-convert -z 2 "$svg" -o "${svg%.svg}.png"
  rm "$svg"   # the lesson keeps PNGs only; draw.py makes the SVG again
  echo "${svg%.svg}.png"
done
