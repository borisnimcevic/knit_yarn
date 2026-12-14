#!/usr/bin/env python3
"""Generate kraft-paper packaging cut files (A4, 100 g/m2) for the Knit Blinky Badge.

Layers:  PRINT (black, print first)  |  SCORE (blue dashed, fold lines)  |  CUT (red)
Needs:   pip install segno   (QR code)
Run:     python3 make_packaging.py   -> writes sticker_envelope_A4.svg, pillow_box_A4.svg, tray_box_A4.svg
"""
import math, re, pathlib
import segno

HERE = pathlib.Path(__file__).parent
STICKER = (HERE / "../../stickers/knit_sticker.svg").resolve()
URL = "https://github.com/borisnimcevic/knit_yarn"
A4W, A4H = 210, 297
FONT = "Futura, 'Avenir Next', Helvetica, Arial, sans-serif"
CONTENTS = ["1× knit PCB", "1× CR2032 battery", "1× CR2032 holder", "6× 0805 resistor",
            "4× 0805 LED", "2× blinky LED", "1× brooch pin"]

# ---------------------------------------------------------------- helpers
def sticker_art(x, y, w):
    """Inline the badge sticker artwork, width w mm, top-left at (x, y)."""
    s = STICKER.read_text()
    s = s[s.index("<svg"):]
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    vw, vh = map(float, vb.split()[2:])
    h = w * vh / vw
    head_end = s.index(">") + 1
    return f'<svg x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" viewBox="{vb}">' + s[head_end:]

def qr(x, y, size):
    q = segno.make(URL, error="m")
    n = q.symbol_size(border=0)[0]
    m = size / n
    d = "".join(f"M{x+c*m:.3f},{y+r*m:.3f}h{m:.3f}v{m:.3f}h{-m:.3f}z"
                for r, row in enumerate(q.matrix) for c, v in enumerate(row) if v)
    return f'<path d="{d}" fill="#000"/>'

def text(x, y, s, size, anchor="middle", weight="normal", spacing=0, rot=None):
    t = f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot is not None else ""
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{spacing}" text-anchor="{anchor}" fill="#000"{t}>{s}</text>')

def rot180(cx, cy, inner):
    return f'<g transform="rotate(180 {cx:.2f} {cy:.2f})">{inner}</g>'

def arc_r(chord, sag):
    return (chord * chord / 4 + sag * sag) / (2 * sag)

def document(name, cut, score, prn):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape"
     width="{A4W}mm" height="{A4H}mm" viewBox="0 0 {A4W} {A4H}">
<title>{name}</title>
<g inkscape:groupmode="layer" inkscape:label="PRINT" id="print">{"".join(prn)}</g>
<g inkscape:groupmode="layer" inkscape:label="SCORE" id="score" fill="none" stroke="#0057ff"
   stroke-width="0.3" stroke-dasharray="2 1.2">{"".join(score)}</g>
<g inkscape:groupmode="layer" inkscape:label="CUT" id="cut" fill="none" stroke="#ff0000"
   stroke-width="0.3">{"".join(cut)}</g>
</svg>
'''

# ---------------------------------------------------------------- 1. wrap envelope (no glue, one sticker)
ENV = dict(W=64, H=58, side=24, top=56, front=54)   # inside ~64 x 58 mm

def envelope_size():
    e = ENV
    return e["W"] + 2 * e["side"], e["top"] + e["H"] + e["front"]

def envelope(ox, oy):
    """Wrap envelope, 112 x 168 mm. Fold order: front panel up, side flaps over it,
    top flap down over everything, one sticker over the bottom edge. All edges are folds."""
    W, H, s, tf, fr = (ENV[k] for k in ("W", "H", "side", "top", "front"))
    xL, xR = ox + s, ox + s + W
    yT, yB = oy + tf, oy + tf + H            # back panel top / bottom fold
    yE = yB + fr
    r = 9
    cut, score, prn = [], [], []
    p = (f"M{xL},{yT} L{xL},{oy+r} A{r},{r} 0 0 1 {xL+r},{oy} L{xR-r},{oy} A{r},{r} 0 0 1 {xR},{oy+r} "
         f"L{xR},{yT} L{xR+s},{yT+7} L{xR+s},{yB-7} L{xR},{yB} "
         f"L{xR-0.8},{yB} L{xR-0.8},{yE-2} L{xR-2.8},{yE} L{xL+2.8},{yE} L{xL+0.8},{yE-2} L{xL+0.8},{yB} "
         f"L{xL},{yB} L{ox},{yB-7} L{ox},{yT+7} Z")
    cut.append(f'<path d="{p}"/>')
    for a, b, c, d in [(xL, yT, xR, yT), (xL, yB, xR, yB), (xL, yT, xL, yB), (xR, yT, xR, yB)]:
        score.append(f'<path d="M{a},{b} L{c},{d}"/>')

    cx = (xL + xR) / 2
    # top flap = the front of the closed envelope (rotated 180° on the sheet)
    fcy = oy + tf / 2
    front = [sticker_art(cx - 14, oy + 13, 28),
             text(cx, oy + 13 + 30 + 4, "KNIT BLINKY BADGE", 4.8, weight="bold", spacing=0.3),
             text(cx, oy + 13 + 30 + 9.5, "a solder-it-yourself kit", 2.8)]
    prn.append(rot180(cx, fcy, "".join(front)))
    # back panel (seen directly from the back)
    bx = xL + 5
    prn.append(text(bx, yT + 9, "INSIDE", 3.2, anchor="start", weight="bold", spacing=0.4))
    prn += [text(bx, yT + 14.5 + k * 4.0, c, 2.6, anchor="start") for k, c in enumerate(CONTENTS)]
    prn.append(qr(xR - 21, yT + 6, 16))
    prn.append(text(xR - 13, yT + 26, "instructions", 2.3))
    prn.append(text(xR - 13, yT + 31, "@borisnotes", 2.3))
    # sticker guide: half circle on the back's bottom edge
    prn.append(f'<path d="M{cx-13},{yB} A13,13 0 0 1 {cx+13},{yB}" fill="none" stroke="#000" stroke-width="0.3" stroke-dasharray="1 1"/>')
    prn.append(text(cx, yB - 4, "sticker", 2.2))
    # inside surprise on the front panel (seen when opened)
    prn.append(rot180(cx, yB + fr / 2, text(cx, yB + fr / 2 + 1, "happy soldering!", 3.6)))
    return cut, score, prn

# ---------------------------------------------------------------- 2. pillow box
def pillow(ox, oy):
    """Classic pillow box. 138 x 128 mm."""
    g, W, H, d = 10, 64, 100, 14                 # glue tab, panel width, body height, curve depth
    R_ = arc_r(W, d)
    x0, top, bot = ox + g, oy + d, oy + d + H
    xs = [x0, x0 + W, x0 + 2 * W]
    cut, score, prn = [], [], []
    p = f"M{xs[0]},{top} "
    p += f"A{R_:.3f},{R_:.3f} 0 0 1 {xs[1]},{top} A{R_:.3f},{R_:.3f} 0 0 1 {xs[2]},{top} "
    p += f"L{xs[2]},{bot} "
    p += f"A{R_:.3f},{R_:.3f} 0 0 1 {xs[1]},{bot} A{R_:.3f},{R_:.3f} 0 0 1 {xs[0]},{bot} "
    p += f"L{ox},{bot-8} L{ox},{top+8} Z"
    cut.append(f'<path d="{p}"/>')
    score.append(f'<path d="M{xs[0]},{top} L{xs[0]},{bot}"/>')
    score.append(f'<path d="M{xs[1]},{top} L{xs[1]},{bot}"/>')
    for a, b_ in ((xs[0], xs[1]), (xs[1], xs[2])):
        score.append(f'<path d="M{a},{top} A{R_:.3f},{R_:.3f} 0 0 0 {b_},{top}"/>')   # bows inward
        score.append(f'<path d="M{a},{bot} A{R_:.3f},{R_:.3f} 0 0 1 {b_},{bot}"/>')

    # PRINT – front panel (right one, so the glue tab ends up behind)
    fx = xs[1] + W / 2
    prn.append(sticker_art(fx - 15, top + 18, 30))
    prn.append(text(fx, top + 61, "KNIT BLINKY BADGE", 4.3, weight="bold", spacing=0.3))
    prn.append(text(fx, top + 67, "a solder-it-yourself kit", 3))
    prn.append(text(fx, top + 76, "@borisnotes", 2.6))
    # back panel
    bx = xs[0] + 8
    prn.append(text(bx, top + 22, "INSIDE", 3.4, anchor="start", weight="bold", spacing=0.4))
    prn += [text(bx, top + 28 + k * 4.4, c, 2.9, anchor="start") for k, c in enumerate(CONTENTS)]
    prn.append(qr(xs[0] + W / 2 - 9, top + 58, 18))
    prn.append(text(xs[0] + W / 2, top + 80, "instructions", 2.5))
    return cut, score, prn

# ---------------------------------------------------------------- 3. tray with tuck lid (no glue)
TRAY = dict(W=58, D=48, h=12, lin=8, tuck=9, side=10)   # inside ~58 x 48 x 12 mm

def tray_size():
    t = TRAY
    return t["W"] + 2 * (t["h"] + t["lin"]), t["tuck"] + 2 * t["D"] + 2 * t["h"]

def tray(ox, oy):
    """Glue-free tray: folded (web) corners locked by wall linings, lid tucks in on 3 sides.
    Close with one sticker over the front edge. 98 x 129 mm."""
    W, D, h, lin, tk, sd = (TRAY[k] for k in ("W", "D", "h", "lin", "tuck", "side"))
    x0 = ox + lin + h; x1 = x0 + W
    yL = oy + tk; yB = yL + D; y0 = yB + h; y1 = y0 + D; yF = y1 + h
    cut, score, prn = [], [], []
    p = (f"M{x0+3},{oy} L{x1-3},{oy} Q{x1},{oy} {x1},{oy+3} L{x1},{yL+1.5} "
         f"L{x1+sd},{yL+5} L{x1+sd},{yB-5} L{x1},{yB-1.5} L{x1},{yB} "
         f"L{x1+h},{yB} L{x1+h},{y0} L{x1+h+lin},{y0+4} L{x1+h+lin},{y1-4} L{x1+h},{y1} "
         f"L{x1+h},{yF} L{x0-h},{yF} L{x0-h},{y1} L{x0-h-lin},{y1-4} L{x0-h-lin},{y0+4} L{x0-h},{y0} "
         f"L{x0-h},{yB} L{x0},{yB} L{x0},{yB-1.5} L{x0-sd},{yB-5} L{x0-sd},{yL+5} L{x0},{yL+1.5} "
         f"L{x0},{oy+3} Q{x0},{oy} {x0+3},{oy} Z")
    cut.append(f'<path d="{p}"/>')
    ln = lambda a, b, c, d: score.append(f'<path d="M{a},{b} L{c},{d}"/>')
    ln(x0, yL, x1, yL); ln(x0, yB, x1, yB)                       # tuck, lid hinge
    ln(x0, yL + 1.5, x0, yB - 1.5); ln(x1, yL + 1.5, x1, yB - 1.5)  # lid side flaps
    ln(x0, yB, x0, yF); ln(x1, yB, x1, yF)                       # base / wall / web edges
    ln(x0 - h, y0, x1 + h, y0); ln(x0 - h, y1, x1 + h, y1)
    ln(x0 - h, y0, x0 - h, y1); ln(x1 + h, y0, x1 + h, y1)       # wall linings
    ln(x0, y0, x0 - h, yB); ln(x1, y0, x1 + h, yB)               # web diagonals
    ln(x0, y1, x0 - h, yF); ln(x1, y1, x1 + h, yF)

    # PRINT – lid (upside down on the sheet, reads right when closed)
    cx, lcy = (x0 + x1) / 2, yL + D / 2
    lid = [sticker_art(cx - 13, yL + 5, 26),
           text(cx, yL + 38, "KNIT BLINKY BADGE", 4.6, weight="bold", spacing=0.3),
           text(cx, yL + 43.5, "a solder-it-yourself kit", 2.8)]
    prn.append(rot180(cx, lcy, "".join(lid)))
    # PRINT – base (outside bottom): contents + QR
    bx = x0 + 5
    prn.append(text(bx, y0 + 8, "INSIDE", 3.2, anchor="start", weight="bold", spacing=0.4))
    prn += [text(bx, y0 + 13.5 + k * 4.0, c, 2.6, anchor="start") for k, c in enumerate(CONTENTS)]
    prn.append(qr(x1 - 21, y0 + 6, 16))
    prn.append(text(x1 - 13, y0 + 26, "instructions", 2.3))
    prn.append(text(x1 - 13, y0 + 42, "@borisnotes", 2.3))
    return cut, score, prn

def merge(*parts):
    out = ([], [], [])
    for p in parts:
        for i in range(3):
            out[i].extend(p[i])
    return out

if __name__ == "__main__":
    # two envelopes on A4: rotated 90°, stacked
    ew, eh = envelope_size()
    gap = 10
    ox, oy = (A4W - eh) / 2, (A4H - 2 * ew - gap) / 2
    parts = []
    for i in range(2):
        c, sc_, pr = envelope(0, 0)
        tf = f'translate({ox + eh:.2f},{oy + i * (ew + gap):.2f}) rotate(90)'
        parts.append(([f'<g transform="{tf}">' + "".join(c) + '</g>'],
                      [f'<g transform="{tf}">' + "".join(sc_) + '</g>'],
                      [f'<g transform="{tf}">' + "".join(pr) + '</g>']))
    (HERE / "sticker_envelope_A4.svg").write_text(document("Sticker envelope", *merge(*parts)))
    # two pillow boxes stacked on A4
    pw, ph = 138, 128
    px, py = (A4W - pw) / 2, (A4H - 2 * ph - 10) / 2
    (HERE / "pillow_box_A4.svg").write_text(
        document("Pillow box", *merge(pillow(px, py), pillow(px, py + ph + 10))))
    # two trays stacked on A4
    tw, th = tray_size()
    tx, ty, tg = (A4W - tw) / 2, (A4H - 2 * th - 10) / 2, 10
    (HERE / "tray_box_A4.svg").write_text(
        document("Tray box", *merge(tray(tx, ty), tray(tx, ty + th + tg))))
    print("written", tw, th)
