#!/usr/bin/env python3
"""Render Oriedita crease patterns (.ori, JSON) as SVG for the site.

    python3 tools/ori2svg.py ../origami          # from the website folder

For every <name>.ori in the given folder this writes assets/cp/<name>.svg, a
standalone file (it carries its own colors, dark mode included, so it works in
an <img>). It also refreshes the inline copy of the hero pattern in
index.html, between the markers <!-- cp:NAME --> and <!-- /cp -->, because the
hero animates its lines with the page's CSS, which an <img> can't reach.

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
SIZE = 400  # the viewBox is SIZE x SIZE plus a small margin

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
    """The creases of one file as (kind, x1, y1, x2, y2), scaled into [0, SIZE]^2."""
    segs = []
    for seg in json.loads(path.read_text())["lineSegments"]:
        kind = KIND.get(seg["color"])
        if kind:
            segs.append((kind, *point(seg["a"]), *point(seg["b"])))
    xs = [c for s in segs for c in (s[1], s[3])]
    ys = [c for s in segs for c in (s[2], s[4])]
    x0, y0 = min(xs), min(ys)
    scale = SIZE / max(max(xs) - x0, max(ys) - y0)

    def f(x, y):
        return (x - x0) * scale, (y - y0) * scale

    return [(k, *f(a, b), *f(c, d)) for k, a, b, c, d in segs]


def lines(segs, animated):
    """<line> elements. Animated ones get --d, their delay: creases near the
    centre are drawn first, so the pattern grows outwards."""
    c = SIZE / 2
    far = c * math.sqrt(2)
    # Edges last, so the square closes the drawing.
    segs = sorted(segs, key=lambda s: s[0] == "e")
    out = []
    for k, x1, y1, x2, y2 in segs:
        attrs = f'class="{k}" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}"'
        if animated:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            d = 1.8 if k == "e" else math.hypot(mx - c, my - c) / far * 1.6
            attrs += f' pathLength="1" style="--d:{d:.2f}s"'
        out.append(f"<line {attrs}/>")
    return out


def svg(segs, animated, extra=""):
    m = 6
    body = "\n".join(lines(segs, animated))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-m} {-m} {SIZE + 2*m} {SIZE + 2*m}"{extra}>\n'
            f"{body}\n</svg>")


def main(folder):
    out = SITE / "assets" / "cp"
    out.mkdir(parents=True, exist_ok=True)
    index = SITE / "index.html"
    page = index.read_text()
    for ori in sorted(Path(folder).glob("*.ori")):
        segs = load(ori)
        standalone = svg(segs, False).replace(">\n", f">\n<style>{STANDALONE_STYLE}</style>\n", 1)
        (out / f"{ori.stem}.svg").write_text(standalone + "\n")
        marker = re.compile(rf"(<!-- cp:{re.escape(ori.stem)} -->).*?(<!-- /cp -->)", re.S)
        inline = svg(segs, True, f' class="cp" role="img" aria-label="Crease pattern of my origami {ori.stem}"')
        page = marker.sub(lambda mt: f"{mt[1]}\n{inline}\n{mt[2]}", page)
        print(f"{ori.stem}: {len(segs)} lines")
    index.write_text(page)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../origami")
