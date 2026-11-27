#!/usr/bin/env python3
"""meadow.svg: a still from The Wind Rises (Studio Ghibli's free-use stills)
with the name and the one line written into the sky in the pixel font, and a
few petals drifting off the hill.

Source image: assets/src/meadow.jpg (1600x900), embedded as base64.
No dependencies.  python3 assets/gen/meadow.py
"""
import base64, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from px import Canvas, text_width, _paths
from ui import big, LINE

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
W, H = 400, 225                           # pixel grid over the 1600x900 image (4px each)
CREAM, INK, ORANGE = "#fbf6ea", "#2b1d2e", "#f2a65a"
NAME = "Hüseyn Teymurzade"
X, Y = 18, 16

def type_layer(c, dx=0, dy=0):
    cv = Canvas(W, H)
    big(cv, X + dx, Y + dy, NAME, c, accent=ORANGE if c == CREAM else None)
    end = cv.text(X + dx + 1, Y + dy + 22, LINE, c)
    return cv, end

shadow, _ = type_layer(INK, 1, 1)
text, end = type_layer(CREAM)
cur = Canvas(W, H)
cur.rect(end + 1, Y + 22, 3, 5, ORANGE)

# petals: (start x, start y, size, delay s, duration s, colour)
PETALS = ((190, 190, 2, 0, 14, "#f4b6c8"), (255, 200, 1, 3, 11, "#fbf6ea"),
          (300, 175, 2, 6, 16, "#f4b6c8"), (120, 205, 1, 8, 12, "#f9d9a8"),
          (335, 195, 1, 10, 13, "#f4b6c8"))

def petal(i, x, y, s, delay, dur, c):
    return (f'<rect class="p{i}" x="{x}" y="{y}" width="{s}" height="{s}" fill="{c}"/>',
            f".p{i}{{opacity:0;animation:d{i} {dur}s steps({dur * 4}) {delay}s infinite}}"
            f"@keyframes d{i}{{0%{{opacity:0;transform:translate(0,0)}}"
            f"10%{{opacity:1}}50%{{transform:translate(60px,-34px)}}"
            f"85%{{opacity:1}}100%{{opacity:0;transform:translate(130px,-52px)}}}}")

petals = [petal(i, *p) for i, p in enumerate(PETALS)]
css = (".c{animation:b 1.1s steps(1) infinite}@keyframes b{50%{opacity:0}}"
       + "".join(p[1] for p in petals))

with open(os.path.join(HERE, "src", "meadow.jpg"), "rb") as f:
    jpg = base64.b64encode(f.read()).decode()

label = f"{NAME} — {LINE}"
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="1600" height="900" '
       f'role="img" aria-label="{label}">',
       f"<style>{css}</style>",
       f'<image width="{W}" height="{H}" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{jpg}"/>',
       '<g shape-rendering="crispEdges">',
       _paths(shadow), _paths(text),
       f'<g class="c">{_paths(cur)}</g>',
       *(p[0] for p in petals),
       "</g>", "</svg>\n"]
with open(os.path.join(HERE, "meadow.svg"), "w") as f:
    f.write("\n".join(out))
print("meadow.svg")
