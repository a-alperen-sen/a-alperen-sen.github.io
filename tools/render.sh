#!/bin/sh
# Render the link preview and the favicon from tools/og.html and tools/icon.html.
# Needs firefox and ImageMagick (magick). Run from anywhere:  sh tools/render.sh
set -e
site=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

shot() {  # shot PAGE WIDTH HEIGHT OUT
  firefox --headless --no-remote --profile "$tmp" --window-size="$2,$3" \
    --screenshot "$4" "file://$site/tools/$1" >/dev/null 2>&1
}

shot og.html 1200 630 "$site/assets/og.png"
shot icon.html 512 512 "$tmp/icon.png"
# Black-on-white to a shape: the darkness of each pixel becomes the alpha of
# the accent color, so the A's antialiased edges blend on any tab color.
magick "$tmp/icon.png" -colorspace gray -negate -alpha copy -fill '#b4441c' -colorize 100 \
  -trim +repage -gravity center -background none -extent '%[fx:max(w,h)]x%[fx:max(w,h)]' \
  "PNG32:$tmp/icon-t.png"
magick "$tmp/icon-t.png" -resize 32x32 "PNG32:$site/assets/icon-32.png"
# Apple touch icons get no transparency: the A on the site's paper color.
magick "$tmp/icon-t.png" -resize 140x140 -background '#faf8f3' -gravity center -extent 180x180 "$site/assets/icon-180.png"
magick "$site/assets/og.png" -strip "$site/assets/og.png"
echo "wrote assets/og.png, assets/icon-32.png, assets/icon-180.png"
