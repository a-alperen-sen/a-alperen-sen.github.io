#!/usr/bin/env python3
"""Render Oriedita crease patterns (.ori, JSON) for the site.

    python3 tools/ori2svg.py ../origami          # from the website folder

For every <name>.ori in the given folder this writes assets/cp/<name>.svg, a
standalone picture of the pattern. It carries its own colors, dark mode
included, so it works in an <img> (the origami page).

It also writes an inline copy of the hero pattern (HERO) into index.html,
between the markers <!-- cp:hero --> and <!-- /cp -->. Inline, because the hero
animates its lines with the page's CSS, which an <img> can't reach. Each line
carries --d, the delay before it draws: creases near the centre first, so the
pattern grows outwards, and the paper's edge last.

Oriedita colors: RED_1 is a mountain fold, BLUE_2 a valley fold, BLACK_0 the
paper's edge. Anything else (auxiliary lines) is skipped.
"""
import json
import math
import re
import sys
from pathlib import Path

KIND = {"RED_1": "m", "BLUE_2": "v", "BLACK_0": "e"}
SITE = Path(__file__).resolve().parent.parent
SIZE = 400   # patterns are scaled into [0, SIZE]^2
MARGIN = 6   # around the square, so edge lines aren't clipped
HERO = "mosquito"

STANDALONE_STYLE = """
  line { stroke-linecap: round; }
  .m { stroke: #b4441c; stroke-width: 1.1; }
  .v { stroke: #2f5d8a; stroke-width: 1.1; }
  .e { stroke: #3a3934; stroke-width: 1.6; }
  @media (prefers-color-scheme: dark) {
    .m { stroke: #ec8a5e; } .v { stroke: #7fb0dd; } .e { stroke: #d6d3cb; }
  }
"""


def point(s):
    x, y = s.split(",")
    return float(x), float(y)


def load(path):
    """The creases of one file as (kind, x1, y1, x2, y2), scaled into [0, SIZE]^2,
    edges last, so that drawn in order the square closes the picture."""
    segs = []
    for seg in json.loads(path.read_text())["lineSegments"]:
        kind = KIND.get(seg["color"])
        if kind:
            segs.append((kind, *point(seg["a"]), *point(seg["b"])))
    xs = [c for s in segs for c in (s[1], s[3])]
    ys = [c for s in segs for c in (s[2], s[4])]
    x0, y0 = min(xs), min(ys)
    scale = SIZE / max(max(xs) - x0, max(ys) - y0)
    scaled = [(k, (a - x0) * scale, (b - y0) * scale, (c - x0) * scale, (d - y0) * scale)
              for k, a, b, c, d in segs]
    return sorted(scaled, key=lambda s: s[0] == "e")


def delay(seg):
    """Seconds before a line starts drawing: by its midpoint's distance from the
    centre, so the pattern grows outwards; the edges last."""
    k, x1, y1, x2, y2 = seg
    if k == "e":
        return 1.8
    c = SIZE / 2
    return math.hypot((x1 + x2) / 2 - c, (y1 + y2) / 2 - c) / (c * math.sqrt(2)) * 1.6


def view_box():
    return f"{-MARGIN} {-MARGIN} {SIZE + 2 * MARGIN} {SIZE + 2 * MARGIN}"


def standalone(segs):
    body = "\n".join(f'<line class="{k}" x1="{a:.2f}" y1="{b:.2f}" x2="{c:.2f}" y2="{d:.2f}"/>'
                     for k, a, b, c, d in segs)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view_box()}">\n'
            f"<style>{STANDALONE_STYLE}</style>\n{body}\n</svg>\n")


def inline(segs):
    body = "\n".join(
        f'<line class="{k}" x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" '
        f'pathLength="1" style="--d:{delay((k, a, b, c, d)):.2f}s"/>'
        for k, a, b, c, d in segs)
    return (f'<svg class="cp" viewBox="{view_box()}" role="img" '
            f'aria-label="Crease pattern of my origami {HERO}">\n{body}\n</svg>')


def main(folder):
    out = SITE / "assets" / "cp"
    out.mkdir(parents=True, exist_ok=True)
    for ori in sorted(Path(folder).glob("*.ori")):
        segs = load(ori)
        (out / f"{ori.stem}.svg").write_text(standalone(segs))
        print(f"{ori.stem}: {len(segs)} lines")
        if ori.stem == HERO:
            index = SITE / "index.html"
            svg = inline(segs)
            page = re.sub(r"(<!-- cp:hero -->).*?(<!-- /cp -->)",
                          lambda m: f"{m[1]}\n{svg}\n      {m[2]}",
                          index.read_text(), flags=re.S)
            index.write_text(page)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../origami")
