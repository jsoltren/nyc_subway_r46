#!/usr/bin/env python3
"""Export the STLs from r46.scad and check them. Needs openscad, numpy and scipy; uses prusa-slicer for a second opinion if it is there.

    python3 tools/build.py                       # all parts and all interference checks
    python3 tools/build.py A_shell chassis       # only these parts
    python3 tools/build.py --checks              # only the checks
    python3 tools/build.py check_coupled         # only this kind of check

Everything runs in parallel, and what is slow to work out is done once. STLs are written as binary, in stl/. After the other train projects' build.py.
"""
import os, re, shutil, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np
from scipy.optimize import brentq
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'stl')
IN = 25.4 / 87.1
L, TRUCKS, PIN, GAP = 896.5 * IN, (124.25 * IN, 772.25 * IN), 9, 4
SHELLS = ('shell', 'shell_filled', 'shell_flat', 'paper_shell', 'paper_shell_flat')
# Parts, and how many solids each should be
PARTS = {f'{c}_{s}{h}': 1 for c in 'AB' for s in SHELLS for h in ('', '_front', '_rear')}
PARTS.update({f'{c}_{p}': n for c in 'AB' for p, n in (('interior', 1), ('interior_front', 1), ('interior_rear', 1), ('seats', 4), ('assembled', 1))})
PARTS.update(A_shell_test=1, chassis=1, chassis_front=1, chassis_rear=1, truck=1, truck_clip=1, wheels=6, wheels_solid=6, wheels_hollow=6, spacers=2, coupler_bar=1, coupler_hook=2)


# Two cars on a curve of radius R, mm, or on an S of two with nothing between them: where the second is, seen from the first. Trucks on the center line of
# the track. at: where the cars meet, mm past the middle of the S
def track(t, R, S):
    k = -1 if S and t > 0 else 1
    return np.array([R * np.sin(abs(t) / R) * np.sign(t), k * R * (1 - np.cos(t / R))])


def pose(R, gap=GAP, S=False, at=0.):
    w = TRUCKS[1] - TRUCKS[0]
    def car(t, way, x):                                      # one truck at t, the other one behind or ahead: origin, direction, and the point x along it
        u = brentq(lambda u: np.linalg.norm(track(u, R, S) - track(t, R, S)) - w, *sorted((t + .5 * way * w, t + 1.5 * way * w)))
        a, b = track(min(t, u), R, S), track(max(t, u), R, S); d = (b - a) / np.linalg.norm(b - a); o = a - d * TRUCKS[0]
        return o, d, o + d * x
    a = car(at - TRUCKS[0], -1, L - PIN)
    b = car(brentq(lambda t: np.linalg.norm(car(t, 1, PIN)[2] - a[2]) - 2 * PIN - gap, at + TRUCKS[0] - 12, at + TRUCKS[0] + 30), 1, PIN)
    M = np.array([a[1], [-a[1][1], a[1][0]]]); p = M @ (b[0] - a[0]); d = M @ b[1]
    return [round(float(v), 4) for v in (*p, np.degrees(np.arctan2(d[1], d[0])))]


# name, options, whether it should come out empty. The last ones are controls: they must NOT be empty
LOWER = [[.5, 5, 13], [1, 7, 16], [2, 9, 19], [3, 11, 22], [4, 25, 28]]
CHECKS = [(k, {'car': c}, True) for c in 'AB' for k in ('check_chassis', 'check_insert', 'check_joint', 'check_screws', 'check_interior', 'check_coupler')]
CHECKS += [('check_lower', {'car': c, 'lower': z}, True) for c in 'AB' for z in LOWER]
CHECKS += [('check_swing', {'car': c, 'gear': g}, True) for c in 'AB' for g in ('metal', 'solid', 'hollow')]
CHECKS += [('check_coupler', {'car': 'B', 'gear': 'hollow'}, True), ('check_lap', {}, True), ('check_glue', {}, True)]
CHECKS += [(k, {'gear': g}, True) for g in ('solid', 'hollow') for k in ('check_clip', 'check_clip_in')]
CHECKS += [('check_coupled', {'car': 'B', 'pose': pose(18 * 25.4)}, True)]
CHECKS += [('check_coupled', {'car': 'B', 'pose': pose(34 * 25.4, S=True, at=a)}, True) for a in (-120, -60, 0, 60, 120)]
LOOSE = {'ridge': False}                                     # without the ridge of the catch, which gives way
CHECKS += [('check_hook', {**LOOSE, 'move': m, 'tilt': t}, True) for m, t in (([0, 0, 0], [0, 0, 0]), ([0, 0, 5], [0, 0, 0]), ([.13, 0, 0], [0, 0, 0]), ([0, .13, 0], [0, 0, 0]), ([0, 0, 0], [7, 0, 0]), ([0, 0, 0], [0, 7, 0]))]
CHECKS += [('check_chassis', {'clr': -.1}, False), ('check_screws', {'head_d': 8}, False), ('check_glue', {'push': .1}, False), ('check_coupler', {'turns': [90]}, False),
           ('check_coupled', {'car': 'B', 'pose': pose(18 * 25.4, S=True)}, False), ('check_hook', {**LOOSE, 'move': [.2, 0, 0]}, False), ('check_hook', {'move': [0, 0, .8]}, False)]

SLOTS = threading.Semaphore(max(2, (os.cpu_count() or 4) * 2 // 3))


def needs(name, defs):
    """The slow things that a part or check uses, each once for a car."""
    car = defs.get('car', 'A')
    if name in PARTS:
        car, _, p = name.partition('_') if name[:2] in ('A_', 'B_') else ('A', '', '')
        kind = {'assembled': ['shell'], 'shell_test': ['shell']}.get(p) or [s for s in SHELLS if p in (s, s + '_front', s + '_rear')]
    else:
        kind = {'check_interior': ['shell', 'interior'], 'check_screws': ['shell', 'interior'], 'check_lower': ['shell']}.get(
            name, ['shell'] if name in ('check_chassis', 'check_insert', 'check_joint', 'check_swing', 'check_coupler', 'check_coupled') else [])
    return [f'{k}_{car}' for k in kind]


def scad(out, defs):
    args = [a for k, v in defs.items() for a in ('-D', f'{k}="{v}"' if isinstance(v, str) else f'{k}={str(v).lower()}')]
    with SLOTS:
        t = time.time()
        r = subprocess.run(['openscad', '-o', out, *args, os.path.join(ROOT, 'r46.scad')], capture_output=True, text=True)
        return r.stderr, time.time() - t


def read_ascii(path):
    return np.array(re.findall(r'vertex (\S+) (\S+) (\S+)', open(path).read()), float).reshape(-1, 3, 3)


def write_binary(path, tri):
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-20)
    rec = np.zeros(len(tri), dtype=[('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]); rec['n'], rec['v'] = n, tri
    with open(path, 'wb') as f: f.write(b'R46 HO'.ljust(80)); f.write(np.uint32(len(tri)).tobytes()); f.write(rec.tobytes())
    return rec['v'].astype(float)


def inspect(tri):
    """Edges that are open or shared by more than two faces, solids, volume, size"""
    pts, ix = np.unique(np.round(tri.reshape(-1, 3), 5), axis=0, return_inverse=True); f = ix.reshape(-1, 3)
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 2] != f[:, 0])]
    ed = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
    _, one = np.unique(ed[:, 0].astype(np.int64) * len(pts) + ed[:, 1], return_counts=True); u = np.sort(ed, axis=1)
    _, two = np.unique(u[:, 0].astype(np.int64) * len(pts) + u[:, 1], return_counts=True)
    n, _ = connected_components(coo_matrix((np.ones(len(ed)), (ed[:, 0], ed[:, 1])), shape=(len(pts),) * 2), directed=False)
    p = pts[f]
    return int((two != 2).sum() + (one != 1).sum()), n, np.einsum('ij,ij->i', p[:, 0], np.cross(p[:, 1], p[:, 2])).sum() / 6, np.ptp(pts, axis=0)


def build(name, tmp):
    car, _, p = name.partition('_') if name[:2] in ('A_', 'B_') else ('A', '', name)
    path = os.path.join(tmp, name + '.stl')
    log, t = scad(path, {'part': 'display' if p == 'assembled' else p, 'car': car, 'pre': tmp})
    if not os.path.exists(path) or 'WARNING' in log or 'ERROR' in log:
        return f'{name:26} FAILED ' + ' '.join(l for l in log.splitlines() if 'WARN' in l or 'ERR' in l)[:600], False
    out = os.path.join(OUT, name + '.stl')
    bad, n, vol, size = inspect(write_binary(out, read_ascii(path)))
    good = bad == 0 and n == PARTS[name] and vol > 0 and (size.max() < 256 or p == 'assembled'); note = ''
    if shutil.which('prusa-slicer'):
        ok = 'manifold = yes' in subprocess.run(['prusa-slicer', '--info', out], capture_output=True, text=True).stdout
        good &= ok; note = ', slicer: manifold' if ok else ', slicer: NOT MANIFOLD'
    return f'{name:26} {"ok " if good else "BAD"} {bad} bad edges, {n} solid(s), {vol / 1000:.1f} cm3, {" x ".join("%.1f" % v for v in size)} mm{note}, {t:.0f} s', good


def check(c, tmp, i):
    name, defs, want = c; path = os.path.join(tmp, f'c{i}.stl')
    log, t = scad(path, {'part': name, 'pre': tmp, **defs})
    empty = 'top level object is empty' in log
    good = empty == want and (empty or os.path.exists(path)) and not re.search("WARNING|ERROR|Can't", log if want else log.replace('WARNING: Object may not be a valid 2-manifold', ''))
    what = 'empty' if empty else 'touching'
    if not empty and os.path.exists(path): q = read_ascii(path); p = q.reshape(-1, 3); what += f' {p.min(0).round(1).tolist()} to {p.max(0).round(1).tolist()}, {inspect(q)[2]:.2f} mm3'
    elif not empty: what += ' ' + log[-300:]
    return f'{name:16} {str(defs):46} {"ok " if good else "BAD"} {what}{"" if want else "  (control: should touch)"}, {t:.0f} s', good


def main():
    names = [a for a in sys.argv[1:] if not a.startswith('-')]
    wrong = [n for n in names if n not in PARTS and n not in {c[0] for c in CHECKS}]
    if wrong: sys.exit(f'no such part or check: {wrong}')
    parts = [] if '--checks' in sys.argv else [n for n in names if n in PARTS] if names else list(PARTS)
    checks = [c for c in CHECKS if not names or c[0] in names]
    os.makedirs(OUT, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:               # a second, to find mistakes in the model before starting everything
        log, _ = scad(os.path.join(tmp, 'x.stl'), {'part': 'spacers'})
        if re.search("WARNING|ERROR|Can't", log): sys.exit(log)
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(256) as ex:                  # most of them wait; scad() limits how many run at once
        todo = [(build, n, n, {}) for n in parts] + [(check, c, c[0], c[1], i) for i, c in enumerate(checks)]
        big = {b for _, _, n, d, *_ in todo for b in needs(n, d)}
        saved = {b: ex.submit(scad, os.path.join(tmp, b + '.nef3'), {'part': 'save_' + b[:-2], 'car': b[-1]}) for b in big}

        def run(f, what, name, defs, *a):
            for b in needs(name, defs): saved[b].result()
            return f(what, tmp, *a)
        ok = True
        for j in as_completed([ex.submit(run, *t) for t in todo]):
            msg, good = j.result(); print(msg, flush=True); ok &= good
    print('ALL OK' if ok else 'SOMETHING IS WRONG')
    sys.exit(not ok)


main()
