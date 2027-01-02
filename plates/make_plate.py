#!/usr/bin/env python3
"""Writes a Bambu Studio project: one X1C plate per car, everything for a car on its plate.

    python3 plates/make_plate.py [cars [settings [out.3mf]]]

cars: AB, A or B. settings: a project saved by Bambu Studio for the X1C, 0.4 nozzle, "0.12mm Fine" and Bambu PLA Basic,
to take the printer, filament and process settings from; normally the project in this folder. Needs numpy.
RESEARCH.md, "One plate per car", has the reasons for the numbers.
"""
import json, struct, sys, zipfile
from pathlib import Path
import numpy as np

STL = Path(__file__).resolve().parent.parent / 'stl'
BED, FRONT = 256, 13        # the start code draws its purge and calibration lines at y < 12.5

def load(name):
    b = (STL / f'{name}.stl').read_bytes()
    n, = struct.unpack('<I', b[80:84])
    t = np.frombuffer(b[84:], np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]), n)['v'].reshape(-1, 3)
    v, i = np.unique(t, axis=0, return_inverse=True)
    return v.astype(float), i.reshape(-1, 3)

def pieces(v, f):
    """Splits a mesh into its connected pieces."""
    p = np.arange(len(v))
    while True:
        q = p.copy()
        m = p[f].min(1)
        for k in range(3): np.minimum.at(q, f[:, k], m)
        q = q[q]
        if (q == p).all(): break
        p = q
    for r in np.unique(p):
        g = f[p[f[:, 0]] == r]
        u, i = np.unique(g, return_inverse=True)
        yield v[u], i.reshape(-1, 3)

def join(ms):
    v, f, n = [], [], 0
    for a, b in ms: v.append(a); f.append(b + n); n += len(a)
    return np.vstack(v), np.vstack(f)

TURN = -72                  # degrees from the STLs to the bed: the long axis goes from +45 to -27
BRIM = dict(brim_width=5)
OUTER = dict(BRIM, brim_type='outer_only')
STRIDE = BED * 1.2          # Bambu Studio's distance from one plate to the next

# Middles of the shell, chassis and interior on the bed. At 27 degrees, not 45, there are 11.7 mm between them, for full
# 5 mm brims, and 7 to the edges of the bed. The shell stays out of the front left corner, which the X1C cannot print.
LONG = dict(A=[(125.89, 138.72), (123.89, 89.68), (134.88, 183.84)],
            B=[(125.89, 139.12), (123.89, 89.68), (134.88, 183.84)])

def turn(v):
    t = np.radians(TURN)
    return v @ np.array([[np.cos(t), np.sin(t), 0], [-np.sin(t), np.cos(t), 0], [0, 0, 1]])

# The parts of the shell's ceiling, (from, to) along the car: the main one, the lower ones at the ends, and on the A car a gap for
# the cab bulkhead. A strip of support goes along the middle of each and stops SHORT mm from its ends. Under about 1 mm the
# slicer supports the whole width of the end ceilings; over about 2 it leaves full-width bridges at the gaps.
MAIN, LOW = (28.8, 31), (27.5, 28.6)     # heights, around the ceilings at 29.5 and 28.0
CEILING = dict(A=[(-80.3, 90.5, MAIN), (90.5, 124.4, LOW), (-107.5, -80.3, LOW), (-126.7, -109.3, LOW)],
               B=[(-80.3, 90.5, MAIN), (90.5, 124.4, LOW), (-124.4, -80.3, LOW)])
SHORT = 1.2

def middle_support(car, half=3):
    """Support enforcers. The STLs lie along x = y."""
    r = 2 ** -.5
    f = np.array([(0, 2, 1), (1, 2, 3), (4, 5, 6), (5, 7, 6), (0, 1, 4), (1, 5, 4), (2, 6, 3), (3, 6, 7), (0, 4, 2), (2, 4, 6), (1, 3, 5), (3, 7, 5)])
    return join([(np.array([((a - b) * r, (a + b) * r, c) for c in z for b in (-half, half) for a in (u0 + SHORT, u1 - SHORT)]), f)
                 for u0, u1, z in CEILING[car]])

def parts(car):
    wheels = list(pieces(*load('wheels_hollow')))
    tall = [m for m in wheels if np.ptp(m[0][:, 2]) > 8]
    flat = [m for m in wheels if np.ptp(m[0][:, 2]) <= 8]
    assert len(tall) == 2 and len(flat) == 4, (len(tall), len(flat))
    shell = dict(BRIM, brim_type='outer_and_inner', enable_support=1, support_type='tree(auto)',
                 support_critical_regions_only=1, support_on_build_plate_only=1, wall_loops=3)
    none = dict(brim_type='no_brim')
    SOLID = dict(none, sparse_infill_density='100%', sparse_infill_pattern='zig-zag')       # both halves of a detachable coupler, one for each end
    turned_90 = lambda m: (m[0][:, [1, 0, 2]] * (-1, 1, 1), m[1])
    at = LONG[car]
    # name, mesh, settings, places on the bed, a long part?, enforcer
    return [
        ('shell', load(f'{car}_shell'), shell, [at[0]], True, middle_support(car)),
        ('chassis', load('chassis'), OUTER, [at[1]], True, None),
        ('interior', load(f'{car}_interior'), OUTER, [at[2]], True, None),
        ('loose seats', load(f'{car}_seats'), none, [(165, 222)], False, None),
        ('truck', load('truck_clip'), none, [(234, 234), (194, 234)], False, None),
        ('wheels', join(flat), none, [(240, 202), (212, 202)], False, None),
        ('coupler', turned_90(load('coupler_hook')), SOLID, [(236, 180)], False, None),
        ('axle', tall[0], OUTER, [(168, 245), (153, 245), (138, 245), (123, 245)], False, None),
    ]

def mesh(i, v, f):
    return (f'<object id="{i}" p:UUID="{i:08x}{U}" type="model"><mesh><vertices>' +
            ''.join('<vertex x="%.7g" y="%.7g" z="%.7g"/>' % tuple(p) for p in v) + '</vertices><triangles>' +
            ''.join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(t) for t in f) + '</triangles></mesh></object>\n')

U = '-61cb-4c03-9d28-80fed5dfa1dc'
MATRIX = '      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n    </part>\n'

PROJECT = Path(__file__).resolve().parent / 'R46_A_B.3mf'

def main(cars='AB', settings=PROJECT, out=PROJECT):
    objs, build, conf, plates = [], [], [], []
    new = iter(range(1, 1000)).__next__
    ident = 100
    for k, car in enumerate(cars):
        inst = []
        for name, (v, f), cfg, where, long, enf in parts(car):
            name = f'{car} {name}'
            if long: v = turn(v)
            lo, hi = v.min(0), v.max(0)
            mid = (lo + hi) / 2                              # centered, as Bambu Studio keeps them
            ids = [new()]
            xml = mesh(ids[0], v - mid, f)
            if enf:
                ids.append(new())
                xml += mesh(ids[1], turn(enf[0]) - mid, enf[1])
            obj = new()
            objs.append((ids, obj, name, xml))
            conf.append(f'  <object id="{obj}">\n    <metadata key="name" value="{name}"/>\n    <metadata key="extruder" value="1"/>\n' +
                ''.join(f'    <metadata key="{a}" value="{b}"/>\n' for a, b in cfg.items()) +
                ''.join(f'    <part id="{i}" subtype="{t}">\n      <metadata key="name" value="{n}"/>\n' + MATRIX
                        for i, t, n in zip(ids, ('normal_part', 'support_enforcer'), (name, 'middle support'))) + '  </object>\n')
            brim = cfg.get('brim_width', 0) if cfg['brim_type'] != 'no_brim' else 0
            for n, (x, y) in enumerate(where):
                c = np.array([x, y, 0.]) + (mid if long else 0)
                c[2] = (hi[2] - lo[2]) / 2
                a, b = c - (hi - lo) / 2 - brim, c + (hi - lo) / 2 + brim
                assert a[0] >= 1 and b[0] <= BED - 1 and a[1] >= FRONT and b[1] <= BED - 1, (name, a, b)
                ident += 1
                build.append(f'  <item objectid="{obj}" p:UUID="{ident:08x}-b1ec-4553-aec9-835e5b724bb4" '
                             f'transform="1 0 0 0 1 0 0 0 1 {c[0] + k * STRIDE:.7g} {c[1]:.7g} {c[2]:.7g}" printable="1"/>\n')
                inst.append(f'    <model_instance>\n      <metadata key="object_id" value="{obj}"/>\n'
                            f'      <metadata key="instance_id" value="{n}"/>\n      <metadata key="identify_id" value="{ident}"/>\n    </model_instance>\n')
        plates.append(f'  <plate>\n    <metadata key="plater_id" value="{k + 1}"/>\n    <metadata key="plater_name" value="R46 {car} car"/>\n'
                      '    <metadata key="locked" value="false"/>\n' + ''.join(inst) + '  </plate>\n')

    ns = ('unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
          'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
          'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p"')
    head = '<?xml version="1.0" encoding="UTF-8"?>\n'
    s = json.loads(zipfile.ZipFile(settings).read('Metadata/project_settings.config'))
    s.update(wall_generator='arachne', enable_support='0', support_critical_regions_only='0',
             support_on_build_plate_only='0', curr_bed_type='High Temp Plate',      # as we set up the Garolite plate
             hot_plate_temp=['65'], hot_plate_temp_initial_layer=['65'],
             different_settings_to_system=['wall_generator', 'hot_plate_temp;hot_plate_temp_initial_layer', ''])
    app = s['version']

    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', head + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
            ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
            ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n</Types>')
        z.writestr('_rels/.rels', head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
            ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n</Relationships>')
        z.writestr('3D/_rels/3dmodel.model.rels', head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n' +
            ''.join(f' <Relationship Target="/3D/Objects/object_{o}.model" Id="rel-{o}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
                    for _, o, _, _ in objs) + '</Relationships>')
        for ids, obj, name, x in objs:
            z.writestr(f'3D/Objects/object_{obj}.model', f'{head}<model {ns}>\n <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
                       f' <resources>\n{x} </resources>\n <build/>\n</model>')
        z.writestr('3D/3dmodel.model', f'{head}<model {ns}>\n <metadata name="Application">BambuStudio-{app}</metadata>\n'
            f' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <metadata name="Title">R46, HO scale</metadata>\n <resources>\n' +
            ''.join(f'  <object id="{o}" p:UUID="{o:08x}{U}" type="model">\n   <components>\n' +
                    ''.join(f'    <component p:path="/3D/Objects/object_{o}.model" objectid="{p}" '
                            f'p:UUID="{p:08x}-b206-40ff-9872-83e8017abed1" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n' for p in ids) +
                    '   </components>\n  </object>\n' for ids, o, _, _ in objs) +
            ' </resources>\n <build p:UUID="2c7c17d8-22b5-4d84-8835-1976022ea369">\n' + ''.join(build) + ' </build>\n</model>')
        z.writestr('Metadata/project_settings.config', json.dumps(s, indent=4))
        z.writestr('Metadata/model_settings.config', head + '<config>\n' + ''.join(conf) +
            ''.join(plates) + '</config>\n')
    print(out, Path(out).stat().st_size)

main(*sys.argv[1:])
