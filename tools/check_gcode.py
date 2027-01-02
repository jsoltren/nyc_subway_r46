#!/usr/bin/env python3
"""What a sliced plate prints in mid-air, and what its supports cost.

    python3 tools/check_gcode.py sliced.3mf [plate [first_layer.png]]

sliced.3mf: a project with its G-code inside, from Bambu Studio's "Export plate sliced file" or from its command line:
flatpak run --filesystem=home com.bambulab.BambuStudio --slice 0 --debug 2 --outputdir OUT --export-3mf sliced.3mf plates/R46_A_B.3mf
For each layer with lines that run more than LONG mm with nothing under them it prints how many there are, how long the
longest is and where on the bed. Those are bridges: up to 10 mm is what we allow. Lines over sparse infill do not count, as they rest on it every few mm.
"walls in midair" are wall lines that run more than HANG mm with their middle past the layer below: the undersides of raised ribs, for one. On the first Amfleet
such ribs came off. Tops of windows are in the list too; compare with a print that came out well.
It does not know Bambu Studio's own warnings, such as "floating regions": those are only in its window, or in its output with --debug 2.
The picture shows the first layer: parts blue, brims green, supports orange. Written for the X1C with the 0.12 mm profile. Needs numpy and Pillow.
"""
import re, sys, zipfile
from concurrent.futures import ProcessPoolExecutor
from math import atan2, cos, hypot, pi, sin
import numpy as np
from PIL import Image, ImageDraw

LONG = 10
HANG = 12
K = 5; N = 256 * K + 20             # pixels per mm; picture size with a small margin
DY = 2                              # the X1C's G-code has y 2 mm lower than the place on the bed

def read(path, plate):
    """[(z, [(feature, width, points)])] for each layer, in bed coordinates"""
    layers, now, feature, width, x, y = [], None, '', .42, 0., 0.
    for l in zipfile.ZipFile(path).read(f'Metadata/plate_{plate}.gcode').decode().splitlines():
        if l.startswith(';'):
            if l.startswith('; FEATURE:'): feature = l[10:].strip()
            elif l.startswith('; LINE_WIDTH:'): width = float(l.split(':')[1])
            elif l.startswith('; CHANGE_LAYER'): now = []; layers.append([0, now])
            elif l.startswith('; Z_HEIGHT:'): layers[-1][0] = float(l.split(':')[1])
            elif 'filament end gcode' in l: now = None
            continue
        if l[:3] not in ('G0 ', 'G1 ', 'G2 ', 'G3 '): continue
        d = {a[0]: float(a[1:]) for a in l.split(';')[0].split()[1:] if len(a) > 1 and a[0] in 'XYEIJ'}
        nx, ny = d.get('X', x), d.get('Y', y)
        if now is not None and d.get('E', 0) > 0 and (nx, ny) != (x, y):
            p = [(x, y), (nx, ny)]
            if l[1] in '23':                                  # an arc
                cx, cy = x + d.get('I', 0), y + d.get('J', 0)
                r, a, b = hypot(x - cx, y - cy), atan2(y - cy, x - cx), atan2(ny - cy, nx - cx)
                if l[1] == '3' and b <= a: b += 2 * pi
                if l[1] == '2' and b >= a: b -= 2 * pi
                n = max(2, int(abs(b - a) * r / .3) + 1)
                p = [(cx + r * cos(a + (b - a) * i / n), cy + r * sin(a + (b - a) * i / n)) for i in range(n + 1)]
            now.append((feature, width, [(u, v + DY) for u, v in p]))
        x, y = nx, ny
    return [(z, c) for z, c in layers if c]

def draw(lines, wider=2):
    im = Image.new('1', (N, N)); d = ImageDraw.Draw(im)
    for _, w, p in lines: d.line([(a * K + 10, b * K + 10) for a, b in p], fill=1, width=max(1, round(w * K)))
    m = np.array(im)
    for _ in range(wider):                                        # .4 mm wider: a line may lean out that far
        q = m.copy(); q[1:] |= m[:-1]; q[:-1] |= m[1:]; q[:, 1:] |= m[:, :-1]; q[:, :-1] |= m[:, 1:]; m = q
    return m

def bridges(lines, under):
    """(length, x, y) of the longest free stretch of each line"""
    for f, w, p in lines:
        if 'upport' in f: continue
        for (ax, ay), (bx, by) in zip(p, p[1:]):
            l = hypot(bx - ax, by - ay)
            if l <= LONG: continue
            t = np.linspace(0, 1, int(l / .1) + 1); x, y = ax + (bx - ax) * t, ay + (by - ay) * t
            free = ~under[(y * K + 10).astype(int), (x * K + 10).astype(int)]
            edge = np.flatnonzero(np.diff(np.r_[0, free.astype(int), 0]))
            if len(edge):
                k = (edge[1::2] - edge[::2]).argmax(); a, b = edge[2 * k], edge[2 * k + 1]
                if (b - a) * .1 > LONG: yield (b - a) * l / len(t), x[(a + b) // 2], y[(a + b) // 2]

def hanging(lines, under):
    """(length, x, y) of each stretch of a wall that lies past the layer below, around corners too"""
    for f, w, p in lines:
        if 'wall' not in f.lower(): continue
        p = np.array(p); l = np.hypot(*np.diff(p, axis=0).T); d = np.r_[0, np.cumsum(l)]
        if d[-1] <= HANG: continue
        t = np.arange(0, d[-1], .1); x, y = np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])
        edge = np.flatnonzero(np.diff(np.r_[0, (~under[(y * K + 10).astype(int), (x * K + 10).astype(int)]).astype(int), 0]))
        for a, b in zip(edge[::2], edge[1::2]):
            if (b - a) * .1 > HANG: yield (b - a) * .1, x[(a + b) // 2], y[(a + b) // 2]

def layer(job):
    (z, lines), before = job                                  # supports end up to two layers lower
    near = [b for pz, b in before if pz >= z - .33] or [before[0][1]]
    return z, sorted(bridges(lines, np.any([draw(b) for b in near], axis=0)), reverse=True), sorted(hanging(lines, draw(before[0][1], 1)), reverse=True)

def main(path, plate='1', png=None):
    info = next(p for p in zipfile.ZipFile(path).read('Metadata/slice_info.config').decode().split('<plate>')[1:] if f'key="index" value="{plate}"' in p)       # not all plates need to be sliced
    get = lambda k: float(re.search(rf'key="{k}" value="([^"]*)"', info).group(1))
    layers = read(path, plate); grams = last = total = 0.
    with ProcessPoolExecutor(8) as ex:
        for z, b, h in ex.map(layer, [(layers[i], layers[max(0, i - 3):i][::-1]) for i in range(1, len(layers))], chunksize=6):
            if b: print(f'z {z:6.2f}: {len(b):4d} lines, longest {b[0][0]:.1f} mm, at x {b[0][1]:.0f} y {b[0][2]:.0f}')
            if h: print(f'z {z:6.2f}: {len(h):4d} walls in midair, {sum(r[0] for r in h):.0f} mm, longest {h[0][0]:.1f}, at x {h[0][1]:.0f} y {h[0][2]:.0f}'); total += sum(r[0] for r in h)
    for z, lines in layers:
        grams += sum(w * max(z - last, .08) * 1.26e-3 * hypot(q[0] - p[0], q[1] - p[1]) for f, w, ps in lines if 'upport' in f for p, q in zip(ps, ps[1:]))
        last = z
    print(f"plate {plate}: {get('prediction') / 3600:.1f} h, {get('weight'):.0f} g, of it supports about {grams:.0f} g; walls in midair {total:.0f} mm")
    if png:
        im = Image.new('RGB', (N, N), 'white'); d = ImageDraw.Draw(im); d.rectangle([10, 10, N - 10, N - 10], outline='black')
        for f, w, p in layers[0][1]:
            d.line([(a * K + 10, b * K + 10) for a, b in p], fill=(120, 190, 120) if f == 'Brim' else (220, 120, 40) if 'upport' in f else (70, 95, 200), width=round(w * K))
        im.transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(png)

if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(*sys.argv[1:4])
