#!/usr/bin/env python3
"""Labelled drawings of the chassis and truck, drawn from the exported STLs.

    python3 docs/chassis_labels.py      # needs numpy and pycairo; writes docs/chassis_labels.pdf

Positions of the labels are prototype inches, as in equipment() and frame2d() in r46.scad.
"""
import os
import cairo
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STL = os.path.join(HERE, '..', 'stl')
MM = 25.4 / 87.1                    # mm per prototype inch
L, Z_FLOOR = 896.5, 46
PW, PH = 792, 612                   # Letter landscape, points

SEEN, LIKELY, UNKNOWN, MODEL = 'seen', 'likely', 'unknown', 'model'
COLOR = {SEEN: (.05, .42, .25), LIKELY: (.72, .40, .0), UNKNOWN: (.35, .35, .40), MODEL: (.15, .30, .62)}
MEANING = {SEEN: 'Identified: clear from the photos', LIKELY: 'Likely: an informed guess',
           UNKNOWN: 'Not identified: a box is there, use unknown', MODEL: 'Model only: not on the real car'}

# id, x0, x1, bottom z, y middle, status, name, evidence
PARTS = [
 ('L1', 300, 320, 23, -34, UNKNOWN, 'Small box', '6062'),
 ('L2', 325, 400, 28, -42, SEEN, 'Air reservoir', '6062, 5710 (B car behind it), Broad Channel. Domed end is clear.'),
 ('L3', 405, 462, 16, -37, SEEN, 'Resistor grids, front bank', '6062, 5684, 6144, 5711, Broad Channel. Open grids with white insulators.'),
 ('L4', 477, 534, 16, -37, SEEN, 'Resistor grids, rear bank', 'As L3'),
 ('L5', 556, 612, 14, -36, UNKNOWN, 'Large gray cabinet', '6062, 6144, 5711, Broad Channel. May be propulsion control.'),
 ('L6', 629, 654, 13, -36, UNKNOWN, 'Black cabinet, warning labels', '6062 only. Clipped cover, looks newer than the rest.'),
 ('L7', 656, 671, 13, -35, UNKNOWN, 'Narrow cabinet', '6062 only'),
 ('L8', 675, 692, 23, -42, LIKELY, 'Small cylinder (air system?)', '6062 only'),
 ('R1', 210, 239, 16, 36, UNKNOWN, 'Cabinet', '5624, W train at 30 Av'),
 ('R2', 263, 288, 15, 36, UNKNOWN, 'Tall cabinet', '5624, 5710, W train; a similar box on 681'),
 ('R3', 297, 322, 24, 39, LIKELY, 'Piping or valve cluster', '5710, 681. Irregular round shapes, simplified here.'),
 ('R4', 340, 357, 25, 34, UNKNOWN, 'Small box', '5624, 5710, W train'),
 ('R5', 369, 392, 16, 36, LIKELY, 'Red box (main switch?)', '5624, 5710, 681, W train, Broad Channel. Red or orange on every car.'),
 ('R6', 403, 460, 16, 37, SEEN, 'Resistor grids, front bank', '5624, 5710, 681, W train, Broad Channel'),
 ('R7', 475, 532, 16, 37, SEEN, 'Resistor grids, rear bank', 'As R6'),
 ('R8', 592, 633, 15, 36, UNKNOWN, 'Gray cabinet', '5624, 5710, W train'),
]
STRUCT = [
 ('S1', 9 / MM, 11 / MM, 'Shell screw, 4 at the ends', 'M2, up into the blocks inside the shell'),
 ('S2', 9 / MM, 0, 'Coupler seat and screw', 'Both ends. Flat pad and M2 pilot for a Kadee-type box'),
 ('S3', 124.25, 0, 'Truck boss and screw', 'Both trucks. M2; the truck swings on it'),
 ('S4', 165.25, 24, 'Wheel wells', '1 mm deep, over each axle'),
 ('S5', 545, -5, 'Center spine', 'Stiffens the floor'),
 ('S7', 575, 11.8 / MM, 'Shell screw, 4 at the doors', 'M2, behind the second and third doors: up into blocks in the doorways'),
 ('S6', 270.6, -13, 'Joint of the two halves', 'chassis_front and chassis_rear only: half-lap, glue or two M2'),
]
TRUCK = [
 (-41, 17, 'Journal box, roller bearing', SEEN, -50, -12), (41, 17, 'Pinpoint bearing is behind it', MODEL, 50, -12),
 (-20, 21, 'Coil spring', SEEN, -20, 42), (20, 21, 'Coil spring', SEEN, 22, 42), (0, 22, 'Bolster end', LIKELY, 0, 42),
 (-9, 11.5, 'Third-rail shoe beam', SEEN, -14, -4), (10, 10, 'Contact shoe and holder', SEEN, 16, -12),
 (-35, 29.5, 'Conduit on the frame', SEEN, -36, 50), (62, 23.5, 'Long horn, toward mid-car', SEEN, 55, 42),
 (-55, 29.5, 'Short horn, toward car end', SEEN, -52, 42),
]


def load(name):
    b = open(os.path.join(STL, name), 'rb').read()
    n = int.from_bytes(b[80:84], 'little')
    a = np.frombuffer(b[84:84 + 50 * n], dtype=np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))
    return a['v'].reshape(-1, 3, 3).astype(float)


def chassis():
    """Undo the print orientation of stl/chassis.stl and return prototype inches."""
    t, c = load('chassis.stl'), np.sqrt(.5)
    x, y, z = (t[..., 0] + t[..., 1]) * c, (t[..., 1] - t[..., 0]) * c, t[..., 2]
    return np.stack([x / MM + L / 2, -y / MM, Z_FLOOR - z / MM], -1)


def view(tris, right, up, box, px):
    """Orthographic shaded view of box (h0, v0, h1, v1) along right and up, px pixels per inch."""
    r, u = np.array(right, float), np.array(up, float)
    d = np.cross(r, u)
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    ln = np.linalg.norm(n, axis=1)
    ok = ln > 1e-9
    n[ok] /= ln[ok][:, None]
    light = d * .7 + u * .5 - r * .35
    shade = .45 + .5 * np.clip(n @ (light / np.linalg.norm(light)), 0, 1)
    W, H = int((box[2] - box[0]) * px), int((box[3] - box[1]) * px)
    X, Y, Z = (tris @ r - box[0]) * px, (box[3] - tris @ u) * px, tris @ d
    zb, im = np.full((H, W), -1e9), np.ones((H, W))
    for i in np.nonzero(ok & (n @ d > 1e-6))[0]:
        x, y, z = X[i], Y[i], Z[i]
        x0, x1 = max(int(x.min()), 0), min(int(x.max()) + 2, W)
        y0, y1 = max(int(y.min()), 0), min(int(y.max()) + 2, H)
        D = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
        if x0 >= x1 or y0 >= y1 or abs(D) < 1e-9:
            continue
        gx, gy = np.arange(x0, x1) + .5, (np.arange(y0, y1) + .5)[:, None]
        a = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / D
        b = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / D
        zz = a * z[0] + b * z[1] + (1 - a - b) * z[2]
        m = (a >= -1e-6) & (b >= -1e-6) & (a + b <= 1 + 1e-6) & (zz > zb[y0:y1, x0:x1])
        zb[y0:y1, x0:x1][m] = zz[m]
        im[y0:y1, x0:x1][m] = shade[i]
    edge = np.zeros((H, W), bool)
    for ax in (0, 1):
        edge |= np.abs(zb - np.roll(zb, 1, ax)) > .7
    im[edge] *= .4
    g = (np.clip(im, 0, 1) * 255).astype('u1')
    return np.dstack([g, g, g, np.where((zb > -1e8) | edge, 255, 0)]).astype('u1').copy()


class Page:
    def __init__(s, c, title, sub):
        s.c = c
        s.text(36, 44, title, 17, bold=True)
        s.text(36, 60, sub, 9.5, color=(.3, .3, .3))

    def text(s, x, y, t, size=8.5, bold=False, color=(.1, .1, .1), align=0):
        s.c.select_font_face('sans-serif', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        s.c.set_font_size(size)
        s.c.set_source_rgb(*color)
        w = s.c.text_extents(t).x_advance
        s.c.move_to(x - w * align, y)
        s.c.show_text(t)
        s.c.new_path()
        return w

    def badge(s, x, y, t, color, r=8):
        s.c.new_path()
        s.c.arc(x, y, r, 0, 2 * np.pi)
        s.c.set_source_rgb(*color)
        s.c.fill()
        s.text(x, y + 2.7, t, 7.5, True, (1, 1, 1), .5)

    def line(s, pts, color):
        s.c.move_to(*pts[0])
        for p in pts[1:]:
            s.c.line_to(*p)
        s.c.set_source_rgb(*color)
        s.c.set_line_width(.8)
        s.c.stroke()

    def image(s, a, x, y, w):
        rgba = a.copy()
        rgba[a[..., 3] == 0] = 0
        surf = cairo.ImageSurface.create_for_data(rgba, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
        s.c.save()
        s.c.translate(x, y)
        s.c.scale(w / a.shape[1], w / a.shape[1])
        s.c.set_source_surface(surf)
        s.c.paint()
        s.c.restore()

    def key(s, y, kinds):
        x = 36
        for k in kinds:
            s.c.new_path()
            s.c.arc(x + 4, y - 3, 4, 0, 2 * np.pi)
            s.c.set_source_rgb(*COLOR[k])
            s.c.fill()
            x += 12 + s.text(x + 12, y, MEANING[k], 8) + 16


def main():
    t = chassis()
    pdf = cairo.PDFSurface(os.path.join(HERE, 'chassis_labels.pdf'), PW, PH)
    pdf.set_metadata(cairo.PDFMetadata.TITLE, 'R46 chassis: what each part is')
    c = cairo.Context(pdf)

    # ---- page 1: underside
    p = Page(c, 'R46 chassis, seen from below', 'stl/chassis.stl, cab (No. 1) end at the left. Up on this page is the left side of the car, facing forward.')
    k, ox, cy = 720 / L, 36, 225                          # points per inch
    p.image(view(t, (1, 0, 0), (0, -1, 0), (0, -62, L, 62), 3), ox, cy - 62 * k, 720)
    X = lambda x: ox + x * k
    for i, (n, x0, x1, zb, y, st, name, ev) in enumerate(PARTS):
        side = -1 if y < 0 else 1
        xm = X((x0 + x1) / 2)
        p.line([(xm, cy + y * k), (xm, cy + side * 72)], COLOR[st])
        p.badge(xm + (3 if n == 'L8' else 0), cy + side * 80, n, COLOR[st], 7.8)
    for n, x, y, name, note in STRUCT:
        px, py = X(x), cy + y * k
        far = {'S1': (px - 4, cy + 80), 'S2': (px - 4, cy - 80), 'S3': (px, cy - 80), 'S4': (px, cy + 80), 'S5': (px, cy - 80), 'S6': (px, cy - 80), 'S7': (px, cy + 80)}[n]
        p.line([(px, py), far], COLOR[MODEL])
        p.badge(*far, n, COLOR[MODEL])
    p.text(396, cy - 104, 'LEFT SIDE OF THE CAR', 8.5, True, align=.5)
    p.text(396, cy + 110, 'RIGHT SIDE OF THE CAR', 8.5, True, align=.5)
    y = 400
    for col, ids, head in ((0, [q for q in PARTS if q[0][0] == 'L'], 'Left side'), (1, [q for q in PARTS if q[0][0] == 'R'], 'Right side')):
        x = 36 + col * 215
        p.text(x, y, head, 10, True)
        for i, q in enumerate(ids):
            p.badge(x + 8, y + 17 + i * 18, q[0], COLOR[q[5]], 7.5)
            p.text(x + 22, y + 20 + i * 18, q[6], 9)
    x = 36 + 430
    p.text(x, y, 'Structure of the model', 10, True)
    for i, (n, _, _, name, note) in enumerate(STRUCT):
        p.badge(x + 8, y + 17 + i * 24, n, COLOR[MODEL], 7.5)
        p.text(x + 22, y + 17 + i * 24, name, 9)
        p.text(x + 22, y + 27 + i * 24, note, 7.5, color=(.35, .35, .35))
    p.key(588, (SEEN, LIKELY, UNKNOWN, MODEL))
    c.show_page()

    # ---- page 2: both sides, enlarged
    p = Page(c, 'Underfloor equipment from each side', 'As it hangs below the floor, without trucks. On the car, everything above the dashed line is hidden by the side skirt.')
    # row below the drawing, and whether the name goes left of the badge
    place = {'L1': (0, 0), 'L2': (0, 0), 'L3': (1, 1), 'L4': (2, 0), 'L5': (0, 1), 'L6': (1, 1), 'L7': (2, 1), 'L8': (3, 1),
             'R1': (0, 1), 'R2': (1, 0), 'R3': (2, 0), 'R4': (0, 0), 'R5': (3, 0), 'R6': (1, 1), 'R7': (0, 1), 'R8': (1, 0)}
    for side, head, base in (('L', 'Left side: cab to the left', 185), ('R', 'Right side: cab to the right', 420)):
        x0, x1 = 195, 705
        k = 720 / (x1 - x0)
        sg = 1 if side == 'L' else -1
        X = (lambda x: 36 + (x - x0) * k) if side == 'L' else (lambda x: 36 + (x1 - x) * k)
        box = (x0, 8, x1, 48) if side == 'L' else (-x1, 8, -x0, 48)
        near = t[(t[..., 2].min(1) > 39) | (t[..., 1].mean(1) * sg < -8)]     # leave out the far side and the spine
        p.image(view(near, (sg, 0, 0), (0, 0, 1), box, 6), 36, base - 40 * k, 720)
        Z = lambda z: base - (z - 8) * k
        c.set_dash([3, 3])
        p.line([(36, Z(34)), (756, Z(34))], (.8, .1, .1))
        c.set_dash([])
        p.text(36, base - 40 * k - 14, head, 11, True)
        for i, (n, a, b, zb, y, st, name, ev) in enumerate([q for q in PARTS if q[0][0] == side]):
            xm, (row, right) = X((a + b) / 2), place[n]
            ly = base + 24 + row * 24
            p.line([(xm, Z(zb + 3)), (xm, ly - 8)], COLOR[st])
            p.badge(xm, ly, n, COLOR[st])
            p.text(xm + (-11 if right else 11), ly + 3, name, 8.5, align=1 if right else 0)
    p.key(588, (SEEN, LIKELY, UNKNOWN))
    c.show_page()

    # ---- page 3: evidence
    p = Page(c, 'How each part was checked', 'Positions were solved from photos, using the known door spacing to find the camera. Expect errors of about 10 in on the real car (3 mm on the model).')
    y = 84
    for x, h in ((36, 'Part'), (232, 'Distance from cab end'), (350, 'Status'), (430, 'Seen on')):
        p.text(x, y, h, 9, True)
    for n, a, b, zb, _, st, name, ev in PARTS:
        y += 18
        p.badge(44, y - 3, n, COLOR[st], 7.5)
        p.text(58, y, name, 9)
        p.text(232, y, f"{a} to {b} in", 9)
        p.text(350, y, {SEEN: 'Identified', LIKELY: 'Likely', UNKNOWN: 'Not identified'}[st], 9, color=COLOR[st])
        p.text(430, y, ev, 8.5)
    y += 26
    p.text(36, y, 'On the NYCT equipment list, but not matched to a box', 10, True)
    for s_ in ('A cars only: battery (Exide, nickel-cadmium, 25 cell) and static converter (GE 17KG326).',
               'B cars only: air compressor (WABCO D4 or NYAB N9412).',
               'Both: propulsion control (GE SCM, 17KG327A1 group) and lighting inverter (GE). The list does not say where any of these are mounted.',
               'So the A and B undersides must differ somewhere. The large items look alike in the photos, so the model uses one chassis for both.'):
        y += 14
        p.text(44, y, s_, 9)
    y += 24
    p.text(36, y, 'Photos', 10, True)
    for s_ in ('6062: 14th Street, Marc A. Hermann / MTA (nycsubway.org 158349).  681: 50th Street, Ed McKernan, Joe Testagrose collection (nycsubway.org 119450).',
               'Wikimedia Commons: 5710 is "F leaving Smith-9th", and 5711 the B car behind it (number not visible).  5624 is "R46 Q at West 8th".',
               '5684 is "February 1 Snow Storm".  6144 is "Rock Park S originating at Broad Channel".  W train is "R46 W train departing 30th Ave August 2025 1".',
               'Broad Channel is "An A train in Broad Channel", with an A car and a B car.',
               'No photo of the underside itself was found. How far each box reaches toward the middle of the car, and anything between the two rows, is a guess.'):
        y += 13
        p.text(44, y, s_, 8.5)
    c.show_page()

    # ---- page 4: truck
    tr = load('truck.stl') / MM * [1, -1, -1] + [0, 0, 32.3]     # the file is turned over for printing
    p = Page(c, 'R46 truck', 'stl/truck.stl. Buckeye cast frame, after photos of frames 20302 (6062, 14th Street) and 19325 ("Minor Derailment in Brooklyn", Wikimedia Commons).')
    k, x0 = 5.0, -72
    base = 310
    p.image(view(tr, (1, 0, 0), (0, 0, 1), (x0, 5, 72, 36), 14), 36, base - 31 * k, 144 * k)
    X, Z = (lambda x: 36 + (x - x0) * k), (lambda z: base - (z - 5) * k)
    for x, z, name, st, lx, lz in TRUCK:
        px, py, tx, ty = X(x), Z(z), X(lx), Z(lz)
        p.line([(px, py), (tx, ty + (4 if lz > z else -10))], COLOR[st])
        c.new_path()
        c.arc(px, py, 2, 0, 2 * np.pi)
        c.set_source_rgb(*COLOR[st])
        c.fill()
        p.text(tx, ty, name, 9.5, color=COLOR[st], align=.5)
    y = 470
    for s_ in ('Fit each truck with the long horn toward the middle of the car.',
               'Both trucks on a car use the same part. On the real car the truck under the cab has a taller leg at its outer end, which is left out.',
               'The frame top is 32 in above the rail (about 33 in on the real one) so it clears the skirt when the truck turns.',
               'The two blocks beside the bolster are traction motors: the real truck has two (GE 1257). Their shape and position are a guess.'):
        p.text(36, y, s_, 9.5)
        y += 15
    p.key(588, (SEEN, LIKELY, MODEL))
    c.show_page()
    pdf.finish()


if __name__ == '__main__':
    main()
