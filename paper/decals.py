#!/usr/bin/env python3
"""Printed paper sides and fronts for the plain R46 shells (part="paper_shell*" in r46.scad).

    python3 paper/decals.py [first car of the set, default 6194] [--cut COLOR] [--cut-width POINTS]

COLOR is a name (darkgray, gray, lightgray, black, magenta) or a hex value such as 404040. The
default, dark gray, hardly shows if the knife strays a little; magenta is easier to follow.

Writes paper/R46_decals_<first>.pdf: two US Letter landscape pages, HO 1:87.1, print at 100%.
Needs only pycairo.

Drawing units are prototype inches. On the sides x runs along the car from the No. 1 end as in
r46.scad and z is height above rail. The body is not a box, so everything is unrolled: lengths
are measured along the surface of the shell.
"""
import argparse, bisect, math, os, re, sys
import xml.etree.ElementTree as ET
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
MM = 72 / 25.4
SCALE = 87.1
IN = 72 / SCALE                                  # one prototype inch, in points

# ---- Dimensions come from r46.scad so the decals cannot drift away from the shell ----
def scad(path):
    env = {"lookup": lookup, "true": True, "false": False}
    for line in open(path):
        m = re.match(r"(\w+)\s*=\s*([^;=\[\]?]+);", line)
        if m:
            try: env[m[1]] = eval(m[2], {"__builtins__": {}}, env)
            except Exception: pass                # expressions this script does not need
    return env
def lookup(v, tab):
    i = min(max(bisect.bisect([a for a, _ in tab], v), 1), len(tab) - 1)
    (a, p), (b, q) = tab[i-1], tab[i]
    return p + (q - p) * min(max((v - a) / (b - a), 0), 1)
P = scad(os.path.join(HERE, "..", "r46.scad"))
L, ANTIC, HALF, FLOOR, SILL = P["L"], P["antic"], P["half_w"], P["z_floor"], P["z_sill"]
JOINT, FACE_N, BOW, Z_SH, W_SH = P["x_joint"], P["face_n"], P["bow"], P["z_sh"], P["w_sh"]
DOORS = [P["door1"] + i * P["door_dx"] for i in range(4)]
WINS = [P["door1"] + (i + .5) * P["door_dx"] for i in range(3)]
DW, DH, APRON, DRIP = P["door_w"], P["door_h"], P["z_apron"], P["z_drip"]
# vector values in r46.scad: win_z, z_bar, win_w, belts
WIN_W, WIN_Z, Z_BAR, BELTS = 57.5, (85, 117), 107, (54.7, 74)
RIBS = (45, 48.5, 52, 55.5, 70.5, 74, 77.5, 81)

# ---- Body surface: the measured points behind sidew() and dn() in r46.scad, joined by straight lines.
# r46.scad joins them by smooth curves; along the paper that is only 0.012 mm longer at each end ----
def sidew(z): return lookup(z, [(34, 57), (50, HALF), (78, HALF), (Z_SH, W_SH)])
U = [8, 8.8, 9.8, 11, 13, 16, JOINT - ANTIC]
def dn(u): return HALF - lookup(u, [(8, HALF-FACE_N), (8.8, 49.2), (9.8, 51.4), (11, 53.2), (13, 55), (16, 56.7), (JOINT-ANTIC, HALF)])
SEAM = 11                                        # where front and side papers meet, just round the corner

def profile(z):
    """Half of the body outline seen from above at height z: [(distance along paper, x, y)] from the face centre."""
    f = sidew(z) - FACE_N
    pts = [(ANTIC + (t*f)**2 / BOW, t*f) for t in (0, .2, .4, .6, .8, 1)]
    pts += [(ANTIC + u - 8 + f*f/BOW, sidew(z) - dn(u)) for u in U[1:]]
    out, s = [], 0
    for i, p in enumerate(pts):
        if i: s += math.dist(p, pts[i-1])
        out.append((s, *p))
    return out
def seam_s(z): return profile(z)[5 + U.index(SEAM)][0]
def front_s(y, z):
    """Distance along the paper from the face centre to the point seen at y in a front view."""
    pr = profile(z); a = abs(y)
    for (s0, _, y0), (s1, _, y1) in zip(pr, pr[1:]):
        if a <= y1 + 1e-9: return math.copysign(s0 + (s1-s0)*(a-y0)/(y1-y0), y)
    raise ValueError(f"y={y} is past the corner at z={z}")
def side_s(x, z=64):
    """Distance along the side paper, equal to x between the bonnet joints."""
    if x > L/2: return L - side_s(L - x, z)
    if x >= JOINT: return x
    pr = profile(z); end = pr[-1][0]
    for (s0, x0, _), (s1, x1, _) in zip(pr, pr[1:]):
        if x <= x1 + 1e-9: return JOINT - (end - (s0 + (s1-s0)*(x-x0)/(x1-x0)))
def rise(z):
    """Height along the (slightly leaning) side, from the skirt."""
    t = 0
    for a, b in ((34, 50), (50, 78), (78, Z_SH)):
        if z > a: h = min(z, b) - a; t += h * math.hypot(1, (sidew(b)-sidew(a))/(b-a))
    return t if z >= 34 else z - 34
def end_s(z):
    """Where the side paper ends at height z. The body narrows upward, so the seam leans a little."""
    pr = profile(z); return pr[-1][1] - (pr[-1][0] - seam_s(z))
SEAM_Z = (SILL, 50, 78, 90, 102, 114, Z_SH)
SIDE_X0 = min(end_s(z) for z in SEAM_Z)
SIDE_LEN = L - 2*SIDE_X0

# ---- Colours follow the 2021 paper model ----
BODY, GLASS, FRAME = (.842, .827, .833), (.415, .447, .482), (.77, .77, .765)
INK, SHADE, LIGHT = (.07, .07, .08), (.55, .54, .55), (.95, .945, .95)
CUTS = {"darkgray": (.25, .25, .25), "gray": (.5, .5, .5), "lightgray": (.75, .75, .75), "black": (0, 0, 0), "magenta": (.9, 0, .6)}
CUT, CUT_W = CUTS["darkgray"], .2                # cut lines: color, and width in points; set by --cut and --cut-width
def color(txt):
    if txt.lower() in CUTS: return CUTS[txt.lower()]
    if re.fullmatch(r"#?[0-9a-fA-F]{6}", txt): return tuple(int(txt[-6:][i:i+2], 16)/255 for i in (0, 2, 4))
    raise argparse.ArgumentTypeError(f"{txt}: use {', '.join(CUTS)} or six hex digits")
RED, YELLOW, LAMP = (.93, .05, .05), (.99, .8, .04), (1, .92, .72)

class Pen:
    """Cairo with prototype-inch units and an optional point mapping (x, z) -> (h, v on paper, up positive)."""
    def __init__(s, c, f): s.c, s.f = c, f
    def pt(s, x, z): h, v = s.f(x, z); return h, -v
    def poly(s, pts, close=True):
        for i, p in enumerate(pts): (s.c.line_to if i else s.c.move_to)(*s.pt(*p))
        if close: s.c.close_path()
    def rrect(s, x, z, w, h, r=0):
        """Rounded rectangle centred at x, z."""
        pts = []
        for i, (sx, sz) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
            for k in range(9) if r else [0]:
                a = math.radians(90*i + 90*k/8)
                pts.append((x + sx*(w/2-r) + r*math.cos(a), z + sz*(h/2-r) + r*math.sin(a)))
        s.poly(pts)
    def fill(s, col, keep=False): s.c.set_source_rgb(*col); (s.c.fill_preserve if keep else s.c.fill)()
    def stroke(s, col=INK, w=.5): s.c.set_source_rgb(*col); s.c.set_line_width(w); s.c.stroke()
    def both(s, col, w=.5, ink=INK): s.fill(col, True); s.stroke(ink, w)
    def line(s, pts, col=INK, w=.5, n=1):
        q = [(a[0]+(b[0]-a[0])*k/n, a[1]+(b[1]-a[1])*k/n) for a, b in zip(pts, pts[1:]) for k in range(n)] + [pts[-1]]
        s.poly(q, False); s.stroke(col, w)
    def curve(s, a, b, c, d, col=INK, w=.8):
        q = [tuple((1-t)**3*a[i] + 3*t*(1-t)**2*b[i] + 3*t*t*(1-t)*c[i] + t**3*d[i] for i in (0, 1)) for t in [k/24 for k in range(25)]]
        s.poly(q, False); s.stroke(col, w)
    def circle(s, x, z, r): s.poly([(x + r*math.cos(k*math.pi/24), z + r*math.sin(k*math.pi/24)) for k in range(48)])
    def text(s, x, z, h, txt, col, font="Nimbus Sans", bold=True):
        """Centred text with capitals h inches tall."""
        c = s.c; c.save(); c.translate(*s.pt(x, z))
        c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(h / .729); e = c.text_extents(txt)
        c.move_to(-e.width/2 - e.x_bearing, h/2); c.set_source_rgb(*col); c.show_text(txt); c.restore()

def svg_paths(fn):
    """Filled paths of a simple SVG (translate/matrix groups; M C L H V Z) as (matrix, [(op, coords)])."""
    out = []
    def walk(e, m):
        tr = re.match(r"(translate|matrix)\((.*)\)", e.get("transform", ""))
        if tr:
            v = [float(x) for x in re.split(r"[ ,]+", tr[2])]
            m = cairo.Matrix(*(v if tr[1] == "matrix" else [1, 0, 0, 1] + v)) * m
        tag = e.tag.split("}")[-1]
        if tag == "defs": return
        if tag == "path": out.append((m, path_ops(e.get("d"))))
        for ch in e: walk(ch, m)
    walk(ET.parse(fn).getroot(), cairo.Matrix()); return out
def path_ops(d):
    tok = re.findall(r"[A-Za-z]|-?[\d.]+(?:e-?\d+)?", d); i, ops, cmd = 0, [], ""; x = y = sx = sy = 0.0
    while i < len(tok):
        if tok[i].isalpha(): cmd = tok[i]; i += 1
        C, rel = cmd.upper(), cmd.islower()
        if C == "Z": ops.append(("Z", ())); x, y = sx, sy; continue
        n = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6}[C]; v = [float(q) for q in tok[i:i+n]]; i += n
        if C == "H": v = [v[0] + (x if rel else 0), y]
        elif C == "V": v = [x, v[0] + (y if rel else 0)]
        elif rel: v = [q + (y if j % 2 else x) for j, q in enumerate(v)]
        x, y = v[-2:]
        if C == "M": sx, sy = x, y; cmd = "l" if rel else "L"
        ops.append((C if C in "MC" else "L", tuple(v)))
    return ops
ROUNDEL = svg_paths(os.path.join(HERE, "roundel.svg"))
LCD = cairo.ImageSurface.create_from_png(os.path.join(HERE, "lcd_R_broadway_local.png"))

def roundel(p, x, z, d, disc=(.93, .93, .93), rim=INK):
    # disc in roundel.svg: centre (374.83, 476.86), radius 269.17
    c = p.c; c.save(); h, v = p.pt(x, z); k = d / 538.33
    c.arc(h, v, d/2, 0, 7); c.set_source_rgb(*disc); c.fill()
    c.translate(h, v); c.scale(k, k); c.translate(-374.83, -476.86); c.set_source_rgb(0, 0, .6)
    for m, ops in ROUNDEL:
        c.save(); c.transform(m)
        for op, q in ops: {"M": c.move_to, "L": c.line_to, "C": c.curve_to, "Z": c.close_path}[op](*q)
        c.restore(); c.fill()
    c.restore(); c.arc(h, v, d/2, 0, 7); p.stroke(rim, .35)
def flag(p, x, z, w, k=-1):
    """Stars at the viewer's left on both sides of the car, as on the 2021 sheets."""
    h = w/1.9; m = -k; x0, z1 = x - w/2, z + h/2
    for i in range(13):
        p.rrect(x, z1 - (i+.5)*h/13, w, h/13); p.fill((.7, .13, .2) if i % 2 == 0 else (1, 1, 1))
    cw, ch = .4*w, h*7/13
    p.rrect(x + m*(x0 + cw/2 - x), z1 - ch/2, cw, ch); p.fill((.23, .23, .43))
    for r in range(9):
        for j in range(6 - r % 2):
            p.circle(x + m*(x0 + cw*(2*j + 1 + r % 2)/12 - x), z1 - ch*(r+1)/10, .16); p.fill((1, 1, 1))
def plate(p, x, z, num):
    p.rrect(x, z, 17.5, 7.6); p.fill((0, 0, 0)); p.text(x, z, 4.9, str(num), (1, 1, 1))

def crop(c, x, y, dx, dy):
    for a, b in ((dx, 0), (0, dy)):
        c.move_to(x + a*1.2*MM, y + b*1.2*MM); c.line_to(x + a*3.4*MM, y + b*3.4*MM)
    c.set_source_rgb(0, 0, 0); c.set_line_width(.25); c.stroke()

def side(c, num, has_cab, k):
    """One side, origin at its lower left corner. k=-1: No. 1 end at the left; k=+1: at the right."""
    c.save(); c.scale(IN, IN)
    def f(x, z):
        h = side_s(x) - SIDE_X0
        return (h if k < 0 else SIDE_LEN - h), rise(z)
    p = Pen(c, f)
    # paper outline: sides follow the corner of the body
    a = profile(64)[5 + U.index(SEAM)][1]                     # x of the seam at the belt
    ends = [(end_s(z) - SIDE_X0, rise(z)) for z in SEAM_Z]
    out = Pen(c, lambda h, v: (h, v)); shape = ends + [(SIDE_LEN - h, v) for h, v in ends[::-1]]
    c.save(); out.poly(shape); p.fill(BODY, True); c.clip()
    # corrugations, broken by the doors
    gaps = [JOINT] + [v for d in DOORS for v in (d-DW/2-1.5, d+DW/2+1.5)] + [L-JOINT]
    for z in RIBS:
        for x0, x1 in zip(gaps[::2], gaps[1::2]):
            p.line([(x0, z), (x1, z)], SHADE, .75); p.line([(x0, z+.6), (x1, z+.6)], LIGHT, .45); p.line([(x0, z-.55), (x1, z-.55)], INK, .3)
    # bonnets: mouldings and joints
    for b0, b1 in ((a-1.5, JOINT), (L-JOINT, L-a+1.5)):
        for z in BELTS: p.line([(b0, z), (b1, z)], INK, .5, 12)
    for x in (JOINT, L-JOINT): p.line([(x, SILL), (x, Z_SH)], INK, .5)
    p.line([(JOINT, DRIP), (L-JOINT, DRIP)], INK, .5)
    # hose brackets on the bonnet corners
    for z in (52, 70.5, 93):
        for x in (a+1.6, L-a-1.6): p.rrect(x, z, 3.6, 5); p.both(FRAME, .4)     # the rest is on the front
    # side doors
    for d in DOORS:
        zc = FLOOR + DH/2
        p.rrect(d, zc, DW+2.4, DH+2.4, 3.6); p.fill(FRAME)
        p.rrect(d, zc, DW, DH, 2.5); p.both(BODY, .6)
        for s in (-1, 1):
            p.rrect(d + s*12.3, 100, 17, 36, 4.2); p.both(FRAME, .55)
            p.rrect(d + s*12.3, 100, 14, 33, 3); p.both(GLASS, .3)
        p.line([(d, FLOOR), (d, FLOOR+DH)], INK, .8)
    # windows; the destination sign is nearest the cab at y<0, farthest from it at y>0
    zc, h = sum(WIN_Z)/2, WIN_Z[1]-WIN_Z[0]
    for i, w in enumerate(WINS):
        p.rrect(w, zc, WIN_W+4.5, h+4.5, 6); p.both(FRAME, .6)
        p.rrect(w, zc, WIN_W, h, 4); p.both(GLASS, .3)
        if i == (0 if k < 0 else 2):
            c.save(); p.rrect(w, zc, WIN_W, h, 4); c.clip()
            p.rrect(w, 111, WIN_W, 13); p.fill((.17, .15, .16)); c.restore()
            sw = 48; sh = sw * LCD.get_height()/LCD.get_width()
            hh, vv = p.pt(w, 111); c.save(); c.translate(hh - sw/2, vv - sh/2); c.scale(sw/LCD.get_width(), sw/LCD.get_width())
            c.set_source_surface(LCD); c.paint(); c.restore()
        else:
            p.line([(w-WIN_W/2, Z_BAR), (w+WIN_W/2, Z_BAR)], INK, 2.1); p.line([(w-WIN_W/2, Z_BAR), (w+WIN_W/2, Z_BAR)], FRAME, 1.5)
    if has_cab: p.rrect(44, 101.5, 25.5, 36.5, 5.5); p.both(INK, .4); p.rrect(44, 101.5, 22, 33, 4); p.both(GLASS, .3)
    # door guide lights
    for x in [w + s*46 for w in WINS for s in (-1, 1)] + [DOORS[0]-61]:
        p.rrect(x, 117, 4, 3.4, .3); p.both((.8, .78, .74), .5)
    roundel(p, 83, 101, 20)
    plate(p, 174.5, 116.5, num); plate(p, 835, 116.5, num); flag(p, 835, 106.5, 18, k)
    c.restore()
    # slots for the door thresholds, with 0.15 mm of play
    m = .15 * SCALE/25.4; t = .8 * SCALE/25.4
    for d in DOORS: p.rrect(d, FLOOR - t/2, DW+5+2*m, t+2*m); p.fill((1, 1, 1), True); p.stroke(CUT, CUT_W)
    out.poly(shape); p.stroke(CUT, CUT_W)
    c.restore()
    for x, y, dx, dy in ((0, 0, -1, 1), (SIDE_LEN*IN, 0, 1, 1), (0, -rise(Z_SH)*IN, -1, -1), (SIDE_LEN*IN, -rise(Z_SH)*IN, 1, -1)): crop(c, x, y, dx, dy)

def front_top(y):
    return 130 - 4.5*max(0, (abs(y)-30)/23)**2                 # just over the visor, where the forehead starts to curve
def front(c, route="R"):
    """Cab front, origin at the car centre line and skirt. Seen from outside: operator at the left."""
    c.save(); c.scale(IN, IN)
    p = Pen(c, lambda y, z: (front_s(y, z), z - SILL))
    def edge(z): return sidew(z) - dn(SEAM)
    zs = [SILL, 38, 44, 50, 57, 64, 71, 78, 90, 102, 114, 126]
    out = [(-edge(z), z) for z in zs] + [(y, front_top(y)) for y in range(-48, 49, 2)] + [(edge(z), z) for z in zs[::-1]]
    out += [(47, SILL), (43.6, APRON), (24.5, APRON), (24.5, FLOOR+.5), (-24.5, FLOOR+.5), (-24.5, APRON), (-43.6, APRON), (-47, SILL)]
    c.save(); p.poly(out); p.fill(BODY, True); c.clip()
    for z in BELTS: p.line([(-edge(z), z), (edge(z), z)], INK, .5, 40)
    # hollow round both windshields, and the windshields
    def pane(k, g):
        pts = [(23-g, 84-g), (49+g, 84-g), (46.5+g, 125+g*.4), (23-g, 125+g*.4)]; r = 3.2 + g; out = []
        for i, q in enumerate(pts):
            a, b = pts[i-1], pts[(i+1) % 4]
            u = [(a[j]-q[j]) / math.dist(a, q) for j in (0, 1)]; v = [(b[j]-q[j]) / math.dist(b, q) for j in (0, 1)]
            s, e = [q[j]+u[j]*r for j in (0, 1)], [q[j]+v[j]*r for j in (0, 1)]
            out += [tuple((1-t)**2*s[j] + 2*t*(1-t)*q[j] + t*t*e[j] for j in (0, 1)) for t in (0, .2, .4, .6, .8, 1)]
        p.poly([(k*y, z) for y, z in out])
    for k in (-1, 1): pane(k, 1.4); p.both(FRAME, .45)
    pane(-1, 0); p.both(GLASS, .45); pane(1, 0); p.both((.02, .02, .02), .45)
    # route sign, at the viewer's right
    p.rrect(35, 104, 21, 23, .5); p.fill((.2, .2, .2)); p.circle(35, 104, 8.6); p.fill(YELLOW)
    p.text(35, 104, 9.6, route, (0, 0, 0))
    # storm door
    p.rrect(0, 87.75, 32, 80.5, 2.5); p.stroke(INK, .7); p.rrect(0, 104, 26, 42.5, 4.2); p.both(FRAME, .5); p.rrect(0, 104, 23.5, 40, 3); p.both(GLASS, .4)
    p.line([(-15, 81), (-8.5, 81)], INK, 1); p.rrect(-14.2, 81, 2.2, 5.5, .3); p.stroke(INK, .35)
    p.line([(-13, 71), (-7.5, 71)], INK, 1); p.rrect(-13, 71, 2.6, 2.8, .3); p.stroke(INK, .35)
    # lamps: red outboard, white inboard
    for k in (-1, 1):
        for y, col in ((29.5, LAMP), (42, RED)):
            p.circle(k*y, 66.3, 4.9); p.both((.47, .48, .48), .3)
            for a in range(0, 360, 60): p.circle(k*y + 4*math.cos(math.radians(a+30)), 66.3 + 4*math.sin(math.radians(a+30)), .35); p.fill(INK)
            p.circle(k*y, 66.3, 3.3); p.both(col, .3)
    # grab rails: over the operator's lamps and beside the door
    for a, b in (((-45.5, 77.5), (-25.5, 77.5)), ((-19.6, 76.5), (-19.6, 98))):
        p.line([a, b], INK, 1.1); p.line([a, b], (.75, .75, .75), .5)
    # brackets for chains and hoses, hinges
    for y, z in ((-19.6, 73), (-19.6, 101), (20, 101), (20, 86), (20, 71.5)): p.rrect(y, z, 3, 3.4, .3); p.both(FRAME, .4)
    # safety chains across the door
    p.curve((-17.5, 101), (-14, 91), (-6, 90), (0, 90)); p.curve((0, 90), (7, 90), (15, 92), (19.5, 100.5))
    p.curve((-17.5, 87), (-12, 78), (-6, 76), (0, 76)); p.curve((0, 76), (7, 76), (16, 79), (19.5, 86)); p.line([(0, 90), (0, 76)], INK, .7)
    # wiper
    p.line([(-33, 127), (-26.5, 102)], INK, .9); p.line([(-26.6, 113), (-27.2, 91)], INK, .7); p.rrect(-33, 127, 5, 1.5, .5); p.fill(INK)
    # jumper hoses to the corner brackets, on the sign side
    for z0, a, b, z1 in ((80, 77.5, 84, 93), (62, 55, 60, 70.5), (61, 46.5, 48, 52)):
        q = ((24, z0), (31, a), (43, b), (52, z1))
        p.curve(*q, INK, 1.7); p.curve(*q, (.33, .33, .34), .7)
    for z in (80, 61.5): p.rrect(23.6, z, 1.8, 4.6, .2); p.both(FRAME, .4)
    for k in (-1, 1):
        for z in (52, 70.5, 93): p.rrect(k*(edge(z)-.8), z, 2.4, 5); p.both(FRAME, .4)
    c.restore()
    p.poly(out); p.stroke(CUT, CUT_W)
    c.restore()

# Blind-end door: rdoor_2d() and storm_win_2d() in r46.scad. The paper is 0.15 mm smaller all round.
RD_W, RD_Z, RD_PLAY = 32, (47.7, 129.7), .15 * SCALE/25.4
def end_door(c):
    """Recessed door at a blind end, origin at the middle of its lower edge."""
    c.save(); c.scale(IN, IN)
    p = Pen(c, lambda y, z: (front_s(y, z), z - RD_Z[0] - RD_PLAY))
    def outline(): p.rrect(0, sum(RD_Z)/2, RD_W - 2*RD_PLAY, RD_Z[1]-RD_Z[0] - 2*RD_PLAY, 2.5)
    outline(); p.fill(BODY)
    p.rrect(0, 105, 26, 40.5, 4.2); p.both(FRAME, .5); p.rrect(0, 105, 23.5, 38, 3); p.both(GLASS, .4)
    # upright pull handle on two feet, near the left edge
    for z in (76, 82): p.rrect(-12.5, z, 2.6, 1.8, .3); p.both(FRAME, .35)
    p.line([(-12.5, 76), (-12.5, 82)], INK, 1.3); p.line([(-12.5, 76), (-12.5, 82)], (.85, .85, .85), .6)
    outline(); p.stroke(CUT, CUT_W)
    c.restore()

def note(c, x, y, txt, size=6.5, bold=False):
    c.select_font_face("Nimbus Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); c.set_source_rgb(0, 0, 0); c.move_to(x, y); c.show_text(txt)

def main():
    global CUT, CUT_W
    ap = argparse.ArgumentParser(description="Printed paper sides, fronts and end doors for the plain R46 shells.")
    ap.add_argument("first", nargs="?", type=int, default=6194, help="first car of the set (default 6194)")
    ap.add_argument("--cut", type=color, default=CUT, metavar="COLOR", help=f"cut line color: {', '.join(CUTS)} or hex (default darkgray)")
    ap.add_argument("--cut-width", type=float, default=CUT_W, metavar="POINTS", help=f"cut line width in points (default {CUT_W})")
    a = ap.parse_args(); first, CUT, CUT_W = a.first, a.cut, a.cut_width
    # Overhauled cars: 4-car sets A-B-B-A, even numbers have cabs, lowest number divisible by 2 but not 4
    if first % 4 != 2 or not 5482 <= first <= 6202: sys.exit("4-car sets start at 5482, 5486, ... 6202")
    cars = [(first, True), (first+1, False), (first+3, False), (first+2, True)]
    W, H = 11*72, 8.5*72
    out = os.path.join(HERE, f"R46_decals_{first}.pdf")
    surf = cairo.PDFSurface(out, W, H); surf.set_metadata(cairo.PDFMetadata.TITLE, f"R46 decals, cars {'-'.join(str(n) for n, _ in cars)}, HO 1:87.1")
    c = cairo.Context(surf)
    x0 = (W - SIDE_LEN*IN)/2; pitch = rise(Z_SH)*IN + 6.2*MM
    for page, pair in enumerate((cars[:2], cars[2:])):
        y = 14*MM
        note(c, x0, y - 4.5*MM, f"NYC Subway R46, HO 1:87.1    set {'-'.join(str(n) for n, _ in cars)} (A-B-B-A)    sheet {page+1} of 2    print at 100%", 7.5, True)
        for num, cab in pair:
            for k, where in ((-1, "No. 1 end at left"), (1, "No. 1 end at right")):
                y += rise(Z_SH)*IN
                side(c_at(c, x0, y), num, cab, k); c.restore()
                note(c, x0 + 4*MM, y + 3*MM, f"{num}  {'A' if cab else 'B'} car, {where}", 5.5)
                y += 6.2*MM
        cabcar = next(n for n, cab in pair if cab)
        fy = y + 28*MM
        for i in range(2):                                      # a spare front costs nothing
            front(c_at(c, x0 + (17 + 37*i)*MM, fy)); c.restore()
            note(c, x0 + (3 + 37*i)*MM, fy + 4*MM, f"{cabcar} front" + ("" if i == 0 else " (spare)"), 5.5)
        for i in range(4):                                      # one for the A car, two for the B car, one spare
            end_door(c_at(c, x0 + (197 + 14*i)*MM, fy)); c.restore()
        note(c, x0 + 192.5*MM, fy + 4*MM, "end doors: 1 for the A car, 2 for the B car, 1 spare", 5.5)
        tx, ty = x0 + 80*MM, y + 6*MM
        for i, t in enumerate((
            "Check the ruler first: 100 mm must measure 100 mm. Print with scaling off.",
            "Cut along the thin outlines. Sides: also cut out the four slots for the door thresholds. The ends lean slightly.",
            "Glue sides first, skirt edge level with the bottom of the shell; slots set the position along the car.",
            "Roll the ends round the bonnet corners. Front: fit the notch over the platform.",
            "The front overlaps nothing: its side edges meet the side papers just behind the corners.",
            "End doors go in the recesses at the blind ends, handle at the left. They are cut a little small on purpose.",
            "The roof and the rest of the blind ends stay bare. Color the cut paper edges with a gray marker before gluing.")): note(c, tx, ty + i*3.4*MM, t, 6.2)
        ry = ty + 25*MM
        for i in range(101):
            h = 3 if i % 10 == 0 else 2 if i % 5 == 0 else 1.2
            c.move_to(tx + i*MM, ry); c.line_to(tx + i*MM, ry - h*MM)
        c.move_to(tx, ry); c.line_to(tx + 100*MM, ry); c.set_source_rgb(0, 0, 0); c.set_line_width(.3); c.stroke()
        for i in range(0, 101, 50): note(c, tx + i*MM - 2, ry + 3*MM, f"{i}" + (" mm" if i == 100 else ""), 5.5)
        c.show_page()
    surf.finish()
    print(out); print(f"side paper {SIDE_LEN*25.4/SCALE:.2f} x {rise(Z_SH)*25.4/SCALE:.2f} mm, ends lean {(max(map(end_s, SEAM_Z))-SIDE_X0)*25.4/SCALE:.2f} mm")
def c_at(c, x, y): c.save(); c.translate(x, y); return c
if __name__ == "__main__": main()
