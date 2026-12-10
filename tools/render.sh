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
# The corners outside the rounded square are page background: make them transparent.
magick "$tmp/icon.png" -alpha set -fuzz 2% -fill none -draw "color 0,0 floodfill" \
  -draw "color 511,0 floodfill" -draw "color 0,511 floodfill" -draw "color 511,511 floodfill" "$tmp/icon-t.png"
magick "$tmp/icon-t.png" -resize 32x32 "$site/assets/icon-32.png"
magick "$tmp/icon-t.png" -resize 180x180 -background '#faf8f3' -flatten "$site/assets/icon-180.png"
magick "$site/assets/og.png" -strip "$site/assets/og.png"
echo "wrote assets/og.png, assets/icon-32.png, assets/icon-180.png"
