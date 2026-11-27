#!/usr/bin/env python3
"""meadow.svg: a still from The Wind Rises (Studio Ghibli's free-use stills)
with the name and the one line written into the sky in the pixel font, two
birds crossing slowly in front of the big cloud, and petals drifting off the hill.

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
text, _ = type_layer(CREAM)

# petals: (start x, start y, size, delay s, duration s, colour)
PETALS = ((190, 190, 2, 0, 14, "#f4b6c8"), (255, 200, 1, 3, 11, "#fbf6ea"),
          (300, 175, 2, 6, 16, "#f4b6c8"), (120, 205, 1, 8, 12, "#f9d9a8"),
          (335, 195, 1, 10, 13, "#f4b6c8"), (220, 210, 1, 12, 15, "#fbf6ea"))

def petal(i, x, y, s, delay, dur, c):
    return (f'<rect class="p{i}" x="{x}" y="{y}" width="{s}" height="{s}" fill="{c}"/>',
            f".p{i}{{opacity:0;animation:d{i} {dur * 1.5:g}s steps({dur * 6}) {delay}s infinite}}"
            f"@keyframes d{i}{{0%{{opacity:0;transform:translate(0,0)}}"
            f"10%{{opacity:1}}50%{{transform:translate(60px,-34px)}}"
            f"85%{{opacity:1}}100%{{opacity:0;transform:translate(130px,-52px)}}}}")

petals = [petal(i, *p) for i, p in enumerate(PETALS)]

# birds: two wing frames that swap slowly, the pair gliding left to right over the cloud
UP, DOWN = ["#...#", ".#.#.", "..#.."], [".....", "#####", "..#.."]
BIRDS = ((0, 0), (9, 4))
def frame(rows, cls):
    cv = Canvas(W, H)
    for bx, by in BIRDS: cv.blit(bx, by, rows, {"#": "#4a4458"})
    return f'<g class="{cls}">{_paths(cv)}</g>'
birds = (f'<g class="fly" transform="translate(-20 112)">'
         f'<g class="fly2">{frame(UP, "wu")}{frame(DOWN, "wd")}</g></g>')
css = (".fly2{opacity:0;animation:fly 48s steps(240) 2s infinite}"
       "@keyframes fly{0%{opacity:0;transform:translate(0,0)}8%{opacity:.85}"
       "50%{transform:translate(85px,-8px)}80%{opacity:.85}100%{opacity:0;transform:translate(170px,-4px)}}"
       ".wd{animation:flap 1.6s steps(1) infinite}.wu{animation:flap 1.6s steps(1) -.8s infinite}"
       "@keyframes flap{50%{opacity:0}}"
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
       birds,
       *(p[0] for p in petals),
       "</g>", "</svg>\n"]
with open(os.path.join(HERE, "meadow.svg"), "w") as f:
    f.write("\n".join(out))
print("meadow.svg")
