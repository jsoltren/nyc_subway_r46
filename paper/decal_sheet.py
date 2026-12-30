#!/usr/bin/env python3
"""Waterslide decals for the detailed R46 shells (part="shell*" in r46.scad): one sheet for a 4-car R train.

    python3 paper/decal_sheet.py [first car of the set, default 6194]

Writes paper/R46_waterslide_<first>.pdf: one US Letter page, HO 1:87.1, print at 100% on WHITE film.
Needs only pycairo. Sizes come from r46.scad by way of decals.py.
"""
import argparse, math, os, sys
import cairo
import decals as D
from decals import IN, MM, Pen, YELLOW, flag, note, plate, roundel

mm_in = D.SCALE / 25.4                           # one real millimetre, in prototype inches
BLACK, AMBER, GUIDE = (0, 0, 0), (1, .875, .19), (.72, .72, .72)

# ---- Front route sign: the recess is face_win_2d(-1) in r46.scad, its floor .6 mm below the body ----
FACE_WIN = [(23, 84), (49, 84), (46.5, 125), (23, 125)]        # y, z; corners rounded by 3"
REC, SIGN_Y, SIGN_Z, SIGN_D = .6 * mm_in, 35, 104, 17.2
def floor_h(y, z):
    """Distance along the floor of the recess, from y=SIGN_Y, for a point seen at y in a front view."""
    pts = [(a[1] + (b[1]-a[1])*k/40, a[2] + (b[2]-a[2])*k/40)
           for a, b in zip(D.profile(z), D.profile(z)[1:]) for k in range(40)]
    out = []                                     # the body outline, moved inward by the depth of the recess
    for i, (px, py) in enumerate(pts):
        a, b = pts[max(0, i-20)], pts[min(len(pts)-1, i+20)]; t = math.dist(a, b)
        out.append((px + REC*(b[1]-a[1])/t, py - REC*(b[0]-a[0])/t))
    s, S = 0, []
    for i, q in enumerate(out):
        if i: s += math.dist(q, out[i-1])
        S.append((q[1], s))
    return D.lookup(y, S) - D.lookup(SIGN_Y, S)
def shrink(poly, g):
    """Convex outline (counterclockwise), every edge moved inward by g."""
    E = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        t = math.dist(a, b); n = (-(b[1]-a[1])/t, (b[0]-a[0])/t); E.append((n, n[0]*a[0] + n[1]*a[1] + g))
    out = []
    for (m, c), (n, d) in zip(E[-1:] + E[:-1], E):
        det = m[0]*n[1] - m[1]*n[0]; out.append(((c*n[1] - d*m[1])/det, (m[0]*d - n[0]*c)/det))
    return out
def rounded(poly, r):
    """The same with round corners; r is one radius, or one per corner."""
    out, n = [], len(poly); r = r if isinstance(r, (list, tuple)) else [r]*n
    for i, q in enumerate(poly):
        if not r[i]: out.append(q); continue
        a, b = poly[i-1], poly[(i+1) % n]; u, v = [tuple((w[j]-q[j])/math.dist(w, q) for j in (0, 1)) for w in (a, b)]
        half = math.acos(u[0]*v[0] + u[1]*v[1])/2; t = r[i]/math.tan(half); h = r[i]/math.sin(half)
        k = math.hypot(u[0]+v[0], u[1]+v[1]); m = tuple(q[j] + (u[j]+v[j])/k*h for j in (0, 1))
        a0 = math.atan2(q[1]+u[1]*t-m[1], q[0]+u[0]*t-m[0]); a1 = math.atan2(q[1]+v[1]*t-m[1], q[0]+v[0]*t-m[0])
        da = (a1-a0+math.pi) % (2*math.pi) - math.pi
        out += [(m[0] + r[i]*math.cos(a0+da*j/8), m[1] + r[i]*math.sin(a0+da*j/8)) for j in range(9)]
    return out
def front_outline(play):
    """Route sign decal in inches, (0, 0) at the middle of the circle; play in mm all round."""
    q = shrink(FACE_WIN, play*mm_in)
    long = [(a[0]+(b[0]-a[0])*k/10, a[1]+(b[1]-a[1])*k/10) for a, b in [(p, r) for p, r in zip(rounded(q, 3 - play*mm_in), rounded(q, 3 - play*mm_in)[1:] + rounded(q, 3 - play*mm_in)[:1])] for k in range(10)]
    return [(floor_h(y, z), z - SIGN_Z) for y, z in long]
def front_sign(c, play, route="R"):
    c.save(); c.scale(IN, IN); p = Pen(c, lambda x, z: (x, z))
    p.poly(front_outline(play)); p.fill(BLACK)
    p.circle(0, 0, SIGN_D/2); p.fill(YELLOW); p.text(0, 0, 10.3, route, BLACK)
    c.restore()

# ---- Side signs: the solid box behind the top of the sign window, z 104.5 to the top of the glass ----
# Layout from a photo of a W train's sign: a tile for the route, then 15 characters of 5 x 7 dots
BOX_Z, TOP_Z, TILE, STRIP = 104.5, D.WIN_Z[1], (-16.6, 3.86, 6.4), (4.65, 37.2, 3.6)   # center, width, height
SIGN_MID = 111.8
FONT = {
    "A": "..#.. .#.#. #...# #...# ##### #...# #...#", "B": "####. #...# #...# ####. #...# #...# ####.",
    "C": ".###. #...# #.... #.... #.... #...# .###.", "D": "####. #...# #...# #...# #...# #...# ####.",
    "E": "##### #.... #.... ####. #.... #.... #####", "F": "##### #.... #.... ####. #.... #.... #....",
    "G": ".###. #...# #.... #.### #...# #...# .###.", "H": "#...# #...# #...# ##### #...# #...# #...#",
    "I": ".###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.", "L": "#.... #.... #.... #.... #.... #.... #####",
    "O": ".###. #...# #...# #...# #...# #...# .###.", "R": "####. #...# #...# ####. #.#.. #..#. #...#",
    "S": ".#### #.... #.... .###. ....# ....# ####.", "T": "##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    "W": "#...# #...# #...# #.#.# #.#.# ##.## #...#", "Y": "#...# #...# .#.#. ..#.. ..#.. ..#.. ..#..", " ": ". . . . . . .",
}
def glyph(p, ch, x, z, px, pz):
    """One character of dots centered at x, z; dot spacing px, pz."""
    for r, row in enumerate(FONT[ch].split()):
        for i, dot in enumerate(row):
            if dot == "#": p.rrect(x + (i-2)*px, z + (3-r)*pz, .9*px, .92*pz, .12*px); p.fill(BLACK)
def side_sign(c, text, play=.2, route="R"):
    """Origin at the middle of the window, lower edge of the sign box."""
    if len(text) > 15: raise ValueError(f"{text}: the sign has room for 15 characters")
    g = play*mm_in; w = D.WIN_W/2 - g; up = lambda z: D.rise(z) - D.rise(BOX_Z)
    c.save(); c.scale(IN, IN); p = Pen(c, lambda x, z: (x, up(z)))
    p.poly(rounded([(-w, BOX_Z + g/2), (w, BOX_Z + g/2), (w, TOP_Z - g), (-w, TOP_Z - g)], [0, 0, 4-g, 4-g])); p.fill(BLACK)
    p.rrect(TILE[0], SIGN_MID, *TILE[1:]); p.fill(AMBER); glyph(p, route, TILE[0], SIGN_MID, .67, .84)
    p.rrect(STRIP[0], SIGN_MID, *STRIP[1:]); p.fill(AMBER)
    cell = STRIP[1]/15; x = STRIP[0] - STRIP[1]/2 + (math.ceil((15-len(text))/2) + .5)*cell
    for i, ch in enumerate(text): glyph(p, ch, x + i*cell, SIGN_MID, .36, .455)
    c.restore()

SIDE_TEXT = "BROADWAY LOCAL"                     # up to 15 characters, from the letters in FONT
PLAYS = ((.1, "large"), (.2, "medium, try first"), (.35, "small"))

def main():
    ap = argparse.ArgumentParser(description="Waterslide decals for the detailed R46 shells: one sheet for a 4-car R train.")
    ap.add_argument("first", nargs="?", type=int, default=6194, help="first car of the set (default 6194)")
    first = ap.parse_args().first
    if first % 4 != 2 or not 5482 <= first <= 6202: sys.exit("4-car sets start at 5482, 5486, ... 6202")
    cars = (first, first+1, first+3, first+2)                    # A-B-B-A
    out = os.path.join(D.HERE, f"R46_waterslide_{first}.pdf")
    surf = cairo.PDFSurface(out, 8.5*72, 11*72); surf.set_metadata(cairo.PDFMetadata.TITLE, f"R46 waterslide decals, cars {'-'.join(map(str, cars))}, HO 1:87.1")
    c = cairo.Context(surf); x0, y = 15*MM, 14*MM
    def at(fn, x, y, *a): c.save(); c.translate(x, y); fn(c, *a); c.restore()
    def pen(fn, *a, **k): c.save(); c.scale(IN, IN); fn(Pen(c, lambda x, z: (x, z)), 0, 0, *a, **k); c.restore()
    note(c, x0, y, f"NYC Subway R46, HO 1:87.1    R train {'-'.join(map(str, cars))} (A-B-B-A)    print at 100% on white decal film", 7.5, True)
    y += 7*MM; note(c, x0, y, "Front route signs: 2 needed, one per A car. Same sign, three sizes", 6)
    for i, (play, name) in enumerate(PLAYS):
        for j in range(2): at(front_sign, x0 + (5 + 12*j + 32*i)*MM, y + 8.5*MM, play)
        note(c, x0 + 32*i*MM, y + 18.5*MM, name, 5.5)
    rx = x0 + 104*MM                             # ruler
    for i in range(51):
        c.move_to(rx + i*MM, y + 8*MM); c.rel_line_to(0, -(3 if i % 10 == 0 else 2 if i % 5 == 0 else 1.2)*MM)
    c.move_to(rx, y + 8*MM); c.rel_line_to(50*MM, 0); c.set_source_rgb(0, 0, 0); c.set_line_width(.3); c.stroke()
    note(c, rx, y + 11*MM, "50 mm: check this on plain paper first", 5.5)
    y += 26*MM; note(c, x0, y, "Side signs: 8 needed, two per car", 6)
    for j in range(16): at(side_sign, x0 + (8.5 + 21*(j % 4) + 92*(j//4 % 2))*MM, y + (6 + 6.5*(j//8))*MM, SIDE_TEXT)
    y += 20*MM; note(c, x0, y, "MTA logos: 8 needed, two per car", 6); note(c, x0 + 92*MM, y, "Flags: 8 needed, two per car", 6)
    for j in range(12):
        c.save(); c.translate(x0 + (3 + 9*(j % 6))*MM, y + (5 + 8.5*(j//6))*MM); pen(roundel, 20, disc=(1, 1, 1), rim=GUIDE); c.restore()
        c.save(); c.translate(x0 + (95 + 9*(j % 6))*MM, y + (4 + 6*(j//6))*MM); pen(flag, 18); c.restore()
    y += 22*MM; note(c, x0, y, "Car numbers: 4 needed per car, two on each side", 6)
    for i, n in enumerate(cars):
        for j in range(8):
            c.save(); c.translate(x0 + (3 + 9*j + 92*(i % 2))*MM, y + (3.5 + 6*(i//2))*MM); pen(plate, n); c.restore()
    c.show_page(); surf.finish(); print(out)
    for play, name in PLAYS:
        q = front_outline(play); print(f"front, {name}: {(max(a for a, _ in q)-min(a for a, _ in q))/mm_in:.2f} x {(max(b for _, b in q)-min(b for _, b in q))/mm_in:.2f} mm")
if __name__ == "__main__": main()
