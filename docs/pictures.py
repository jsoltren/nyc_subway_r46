#!/usr/bin/env python3
"""Draws the README's pictures from the STLs, with the decals and paper sides in place.

    python3 docs/pictures.py [--draft] [--cpu] [picture ...]      # needs pycairo, OpenSCAD and Blender 4.2 or later

Pictures: train, front, paper, exploded, interior, truck, clips, family, decals (default: all). Writes docs/<picture>.jpg.
family also needs the LIRR M3 project, https://github.com/jsoltren/lirr_mnr_m3, in ../lirr_m3 or in the folder $M3.
--cpu: for when something else is using the GPU's memory.
The script runs twice: under Python it draws the textures, then Blender runs it again to render.
"""
import math, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
PICTURES = ("train", "front", "paper", "exploded", "interior", "truck", "clips", "family")
M3 = os.path.abspath(os.environ.get("M3", os.path.join(ROOT, "..", "lirr_m3")))
K = 9                                            # texture pixels per prototype inch
SCALE, L = 87.1, 896.5
def s(v): return v * 25.4 / SCALE
Z0, Z1, HY = 30, 135, 70                         # texture windows: heights, and half the width of a front

# ================= Under Python: textures, and the parts that have no STL of their own =================
def prepare(tmp, args):
    sys.dont_write_bytecode = True
    sys.path.insert(0, os.path.join(ROOT, "paper"))
    import cairo, json
    import decals as D, decal_sheet as W
    def sheet(name, w, h, draw):
        """Transparent image w x h inches; draw(c) works in points, origin at the lower left."""
        im = cairo.ImageSurface(cairo.FORMAT_ARGB32, round(w*K), round(h*K)); c = cairo.Context(im)
        c.scale(K/D.IN, K/D.IN); c.translate(0, h*D.IN); draw(c); im.write_to_png(os.path.join(tmp, name + ".png"))
    def at(c, x, z, fn, *a, **k): c.save(); c.translate(x*D.IN, -(z-Z0)*D.IN); fn(c, *a, **k); c.restore()
    def art(fn, *a, **k):
        def go(c): c.scale(D.IN, D.IN); fn(D.Pen(c, lambda x, z: (x, z)), 0, 0, *a, **k)
        return go
    for num, cab in ((6194, True), (6195, False)):
        for k in (-1, 1):
            def side(c):
                m = lambda x: x if k < 0 else L - x
                at(c, m(D.WINS[0 if k < 0 else 2]), W.BOX_Z, W.side_sign, W.SIDE_TEXT)
                at(c, m(83), 101, art(D.roundel, 20, disc=(1, 1, 1), rim=(.8, .8, .8)))
                for x in (174.5, 835): at(c, m(x), 116.5, art(D.plate, num))
                at(c, m(835), 106.5, art(D.flag, 18))
            sheet(f"side{num}{k:+d}", L, Z1-Z0, side)
            sheet(f"paper{num}{k:+d}", D.SIDE_LEN, D.rise(D.Z_SH), lambda c: D.side(c, num, cab, k))
    def front(c):
        def go(c):
            c.scale(D.IN, D.IN); p = D.Pen(c, lambda y, z: (y, z)); g = .2*W.mm_in
            p.poly(W.rounded(W.shrink(W.FACE_WIN, g), 3-g)); p.fill((0, 0, 0))
            p.circle(35, 104, W.SIGN_D/2); p.fill(D.YELLOW); p.text(35, 104, 10.3, "R", (0, 0, 0))
        at(c, HY, 0, go)
    sheet("front", 2*HY, Z1-Z0, front)
    sheet("paperfront", 2*HY, Z1-Z0, lambda c: at(c, HY, Z0, D.front))
    # where a point of the shell falls on the paper, on a grid: distance along the side and front, and height
    def along(x, z): return L - along(L-x, z) if x > L/2 else x if x > D.profile(z)[-1][1] else D.side_s(x, z)
    grid = {"x": [[(along(min(max(x, D.ANTIC+6), L-D.ANTIC-6), z) - D.SIDE_X0)/D.SIDE_LEN for z in range(34, 130)] for x in range(int(L)+2)],
            "y": [[D.front_s(min(y/2, D.sidew(z)-.01), z) for z in range(34, 130)] for y in range(121)],
            "z": [D.rise(z)/D.rise(D.Z_SH) for z in range(34, 130)]}
    json.dump(grid, open(os.path.join(tmp, "grid.json"), "w"))
    jobs = []
    for name, car, what in (("solid_wheel", "A", "solid_wheel();"), ("solid_axle", "A", "solid_axle();"), ("hollow_wheel", "A", "hollow_wheel();"), ("hollow_axle", "A", "hollow_axle();"), ("wheelset", "A", "wheelset();"), ("corners_A", "A", "for(n=[0,1],k=[-1,1]) corner(n,k);"), ("corners_B", "B", "for(n=[0,1],k=[-1,1]) corner(n,k);")):
        f = os.path.join(tmp, name + ".scad")
        open(f, "w").write(f'include <{ROOT}/r46.scad>\npart="none"; car="{car}"; nozzle=0.2;\n{what}\n')
        jobs.append(subprocess.Popen(["openscad", "-q", "-o", f[:-4] + "stl", f]))
    if "family" in args:                         # the M3's own script draws its paint; it runs apart from this one because both projects have a decals.py
        os.mkdir(os.path.join(tmp, "m3"))
        subprocess.run([sys.executable, "-B", "-c", "import sys; sys.path.insert(0, sys.argv[1]); import pictures; pictures.prepare(sys.argv[2])", os.path.join(M3, "docs"), os.path.join(tmp, "m3")], check=True)
    if any([j.wait() for j in jobs]): sys.exit("OpenSCAD failed")

def main():
    a = sys.argv[1:]; draft, cpu = "--draft" in a, "--cpu" in a; names = [x for x in a if x not in ("--draft", "--cpu")] or [*PICTURES, "decals"]
    if set(names) - {*PICTURES, "decals"}: sys.exit(__doc__)
    if "family" in names and not os.path.exists(os.path.join(M3, "docs", "pictures.py")):
        if "family" in a: sys.exit("family needs the LIRR M3 project in ../lirr_m3, or its folder in $M3")
        names.remove("family"); print("Leaving out family: no LIRR M3 project in ../lirr_m3 or $M3")
    if "decals" in names:                        # the printed part of the sheet itself
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(["pdftoppm", "-r", "190", "-x", "60", "-y", "60", "-W", "1420", "-H", "720", "-png", "-singlefile",
                            os.path.join(ROOT, "paper", "R46_waterslide_6194.pdf"), os.path.join(HERE, "decals")], check=True)
    names = [n for n in names if n != "decals"]
    if not names: return
    with tempfile.TemporaryDirectory() as tmp:
        prepare(tmp, names)
        subprocess.run(["blender", "-b", "--factory-startup", "--python-exit-code", "1", "-P", os.path.abspath(__file__), "--",
                        tmp, "draft" if draft else "final", "cpu" if cpu else "gpu", *names], check=True)

# ================= Under Blender: scenes =================
def render(tmp, draft, cpu, names):
    import bpy, json
    import numpy as np
    from mathutils import Vector
    U = .1                                       # Blender units per mm
    grid = {k: np.array(v) for k, v in json.load(open(os.path.join(tmp, "grid.json"))).items()}
    def look(g, a, z):
        """Bilinear lookup in a grid of [a][z - 34]."""
        a = np.clip(a, 0, g.shape[0]-1.001); b = np.clip(z-34, 0, g.shape[1]-1.001); i, j = a.astype(int), b.astype(int); p, q = a-i, b-j
        return g[i, j]*(1-p)*(1-q) + g[i+1, j]*p*(1-q) + g[i, j+1]*(1-p)*q + g[i+1, j+1]*p*q

    def material(name, rgb, rough=.45, metal=0.):
        m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
        return m
    def printed(name, rgb, side, front, rough=.42, metal=.25):
        """Plastic with the side art and then the front art over it."""
        m = material(name, rgb, rough, metal); t = m.node_tree; b = t.nodes["Principled BSDF"]; col = None
        shine = None
        for layer, png in (("side", side), ("front", front)):
            if not png: continue
            uv = t.nodes.new("ShaderNodeUVMap"); uv.uv_map = layer
            im = t.nodes.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(os.path.join(tmp, png + ".png")); im.extension = "CLIP"
            t.links.new(uv.outputs[0], im.inputs[0])
            mix = t.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.inputs[6].default_value = (*rgb, 1)
            t.links.new(im.outputs["Alpha"], mix.inputs[0]); t.links.new(im.outputs["Color"], mix.inputs[7])
            if col: t.links.new(col, mix.inputs[6])
            col = mix.outputs[2]
            sh = t.nodes.new("ShaderNodeMix"); sh.inputs[2].default_value = metal; sh.inputs[3].default_value = 0
            t.links.new(im.outputs["Alpha"], sh.inputs[0])
            if shine: t.links.new(shine, sh.inputs[2])
            shine = sh.outputs[0]
        t.links.new(col, b.inputs["Base Color"]); t.links.new(shine, b.inputs["Metallic"]); return m

    def load(path):
        bpy.ops.object.select_all(action="DESELECT"); bpy.ops.wm.stl_import(filepath=path)
        o = bpy.context.selected_objects[0]; n = len(o.data.vertices); v = np.empty(3*n); o.data.vertices.foreach_get("co", v)
        return o, v.reshape(-1, 3)
    def store(o, v):
        o.data.vertices.foreach_set("co", v.ravel()); o.data.update(); o.scale = (U,)*3
    def straight(v):
        """One-piece parts lie at 45 degrees on the bed: turn them back, No. 1 end at x=0."""
        r = math.sqrt(.5); v = np.stack([r*(v[:, 0]+v[:, 1]), r*(v[:, 1]-v[:, 0]), v[:, 2]], 1); v[:, 0] += s(L)/2; return v
    SILVER = (.40, .41, .43)
    GREY, DARK, STEEL, SEAT = material("chassis", (.035, .036, .04), .55), material("truck", (.06, .06, .065), .5), material("wheel", (.45, .43, .41), .35, .8), material("tray", (.78, .30, .06), .5)
    def part(stl, mat, pos=(0, 0, 0), turn=0, fix=None):
        o, v = load(stl); store(o, fix(v) if fix else v); o.data.materials.clear(); o.data.materials.append(mat)
        o.location = [U*p for p in pos]; o.rotation_euler[2] = math.radians(turn); return o
    STL = os.path.join(ROOT, "stl")
    def shell(car, num, x0=0, z0=0, paper=False):
        o, v = load(os.path.join(STL, f"{car}_{'paper_' if paper else ''}shell.stl")); v = straight(v); v[:, 2] += s(34); store(o, v)
        me = o.data; me.materials.clear(); kind = "paper" if paper else "side"; front = ("paperfront" if paper else "front") if car == "A" else None
        for k in (-1, 1): me.materials.append(printed(f"{kind}{num}{k}", SILVER, f"{kind}{num}{k:+d}", front))
        nf = len(me.polygons); idx = np.empty(3*nf, int); me.loops.foreach_get("vertex_index", idx); p = (v[idx]/s(1)).reshape(nf, 3, 3)
        n = np.cross(p[:, 1]-p[:, 0], p[:, 2]-p[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]; m = p.mean(1)
        far = m[:, 1] > 0; me.polygons.foreach_set("material_index", far.astype(np.int32))
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; yy = np.abs(y)
        out = (n[:, 1]*m[:, 1] > 0) & (np.abs(m[:, 1]) > (47 if paper else 52)) & (np.abs(m[:, 1]) < 58.75) & (np.abs(n[:, 2]) < .5)
        if paper: u, w = look(grid["x"], x, z), np.interp(z, np.arange(34, 130), grid["z"]); u = np.where(far[:, None], 1-u, u)
        else: u, w = np.where(far[:, None], L-x, x)/L, (z-Z0)/(Z1-Z0); out &= np.abs(n[:, 1]) > .8
        uv = np.stack([u, w], 2); uv[~out] = -5
        me.uv_layers.new(name="side").data.foreach_set("uv", uv.ravel())
        out = (n[:, 0] < -.3) & (m[:, 0] < 40) & (m[:, 0] > 8.75 + m[:, 1]**2/276 - (1 if paper else -1)) & (np.abs(n[:, 2]) < .6)
        yf = np.sign(y)*look(grid["y"], 2*yy, z) if paper else y
        uv = np.stack([(HY-yf)/(2*HY), (z-Z0)/(Z1-Z0)], 2); uv[~out] = -5
        me.uv_layers.new(name="front").data.foreach_set("uv", uv.ravel())
        o.location = (U*x0, 0, U*z0); return o
    def under(x0=0, z0=0):
        # the chassis file is turned over about X before it is turned on the bed
        def fix(v): v = straight(v); v[:, 1] *= -1; v[:, 2] = s(46) - v[:, 2]; return v
        o = part(os.path.join(STL, "chassis.stl"), GREY, (x0, 0, z0), fix=fix); o.data.flip_normals()
    def trucks(x0=0, z0=0, where=((L-648)/2, (L+648)/2)):
        for i, t in enumerate(where):
            part(os.path.join(STL, "truck.stl"), DARK, (x0+s(t), 0, z0), 180*i, fix=lambda v: v*[1, -1, -1] + [0, 0, s(32.3)])     # the file is turned over for printing
            for k in (-1, 1): part(os.path.join(tmp, "wheelset.stl"), STEEL, (x0+s(t)+k*s(41), 0, z0+4.8))
    def lying(name, mat, x, y, z, turn=0, way=1):
        """A wheel or axle with its axis along Y, from y in the direction way."""
        return part(os.path.join(tmp, name + ".stl"), mat, (x, y, z), turn, fix=lambda v: np.stack([v[:, 0], way*v[:, 2], -way*v[:, 1]], 1))
    def screw(x, y, z, way):
        for d, a, b in ((5, 0, 1.6), (2, 1.6, 7.6)):
            bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=U*d/2, depth=U*(b-a), location=(U*x, U*(y+way*(a+b)/2), U*z), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(STEEL)
    def inside(car, x0=0, z0=0):
        def fix(v): v = straight(v); v[:, 2] += s(46); return v
        part(os.path.join(STL, f"{car}_interior.stl"), SEAT, (x0, 0, z0), fix=fix); part(os.path.join(tmp, f"corners_{car}.stl"), SEAT, (x0, 0, z0))
    def glazing(name, png):
        """Tinted clear sheet, thin enough not to bend the light, with the signs of the picture png on it."""
        m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; new = t.nodes.new; b = t.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .4
        clear = new("ShaderNodeBsdfTransparent"); clear.inputs[0].default_value = (.62, .66, .68, 1); gloss = new("ShaderNodeBsdfGlossy"); gloss.inputs["Roughness"].default_value = .04
        fr = new("ShaderNodeFresnel"); fr.inputs[0].default_value = 1.35; pane, last = new("ShaderNodeMixShader"), new("ShaderNodeMixShader")
        uv = new("ShaderNodeUVMap"); uv.uv_map = "side"; im = new("ShaderNodeTexImage"); im.image = bpy.data.images.load(os.path.join(tmp, png + ".png")); im.extension = "CLIP"
        for q, w in ((uv.outputs[0], im.inputs[0]), (im.outputs["Color"], b.inputs["Base Color"]), (im.outputs["Alpha"], last.inputs[0]), (fr.outputs[0], pane.inputs[0]), (clear.outputs[0], pane.inputs[1]),
                     (gloss.outputs[0], pane.inputs[2]), (pane.outputs[0], last.inputs[1]), (b.outputs[0], last.inputs[2]), (last.outputs[0], t.nodes["Material Output"].inputs["Surface"])): t.links.new(q, w)
        return m
    def m3(num, x0, y0, turned=False, kind="lirr01"):
        """An LIRR M3, after car() in that project's docs/pictures.py. turned: with the cab the other way."""
        LM, T, SM = 1002, os.path.join(tmp, "m3"), os.path.join(M3, "stl"); odd = num % 2; tag = f"{kind}{num}"; RED = material("red tray", (.42, .06, .05), .5)
        shape = json.load(open(os.path.join(T, "shape.json"))); back, out = np.array(shape["plan"]).T; round_ = np.array(shape["plan_s"])
        def halfw(z): return np.interp(z, shape["z"], shape["halfw"])
        def flat(v): r = math.sqrt(.5); return np.stack([r*(v[:, 0]-v[:, 1]) + s(LM)/2, r*(v[:, 0]+v[:, 1]), v[:, 2]], 1)      # these lie the other way on the bed
        def place(o): o.location = (U*x0, U*y0, 0); o.rotation_euler[2] = math.pi*turned; return o
        def add(f, mat, fix): place(part(f, mat, fix=fix))
        def faces(o, v):
            idx = np.empty(3*len(o.data.polygons), int); o.data.loops.foreach_get("vertex_index", idx); p = (v[idx]/s(1)).reshape(-1, 3, 3)
            n = np.cross(p[:, 1]-p[:, 0], p[:, 2]-p[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]; return p, n, p.mean(1)
        def side_uv(p, n, m):
            far = m[:, 1] > 0; uv = np.stack([np.where(far[:, None], LM-p[..., 0], p[..., 0])/LM, (p[..., 2]-30)/130], 2)
            uv[~((n[:, 1]*m[:, 1] > 0) & (np.abs(n[:, 1]) > .5) & (np.abs(m[:, 1]) > halfw(m[:, 2]) - 3.5))] = -5; return uv, far
        o, v = load(os.path.join(SM, "shell.stl")); v = flat(v); v[:, 2] += s(40); store(place(o), v); p, n, m = faces(o, v); me = o.data; me.materials.clear(); cab = m[:, 0] < 20.2
        for k in (-1, 1): me.materials.append(printed(f"m3 {tag}{k}", (.393, .407, .434), f"m3/side_{tag}{k:+d}", None, .38, .45))
        me.materials.append(printed("m3 front" + tag, (.448, .462, .477), None, "m3/front_" + tag, .38, .1))
        uv, far = side_uv(p, n, m); me.polygons.foreach_set("material_index", np.where(cab, 2, far).astype(np.int32)); me.uv_layers.new(name="side").data.foreach_set("uv", uv.ravel())
        w = halfw(p[..., 2])/63; x, y = p[..., 0]/w, np.abs(p[..., 1])/w; face = (np.abs(m[:, 1])/halfw(m[:, 2])*63 < 59)[:, None]      # the front is unrolled round the corners
        way = w*np.where(face, np.interp(y, out, round_), np.interp(x, back, round_) + np.maximum(x - back[-1], 0))
        uv = np.stack([(95 - np.sign(p[..., 1])*way)/190, (p[..., 2]-30)/130], 2); uv[~cab | (n[:, 0]*(m[:, 0]-40) + n[:, 1]*m[:, 1] <= 0) | (np.abs(n[:, 2]) > .8)] = -5
        me.uv_layers.new(name="front").data.foreach_set("uv", uv.ravel())
        o, v = load(os.path.join(T, "glass.stl")); store(place(o), v); uv, far = side_uv(*faces(o, v)); me = o.data; me.materials.clear()
        for k in (-1, 1): me.materials.append(glazing(f"m3 glass{tag}{k}", f"m3/glass_{tag}{k:+d}"))
        me.polygons.foreach_set("material_index", far.astype(np.int32)); me.uv_layers.new(name="side").data.foreach_set("uv", uv.ravel())
        add(os.path.join(SM, f"chassis_{'odd_lav' if odd else 'even'}.stl"), GREY, lambda v: flat(v)*(1, -1, -1) + (0, 0, s(48)))
        for t in (148.7, 862.7):
            add(os.path.join(SM, "truck.stl"), DARK, lambda v: v*(1, -1, -1) + (s(t), 0, 9.6))
            for k in (-1, 1): add(os.path.join(T, "wheelset.stl"), STEEL, lambda v: v + (s(t + k*51), 0, 4.8))
        o, v = load(os.path.join(SM, "interior_front.stl")); half = v[:, 0].max(); bpy.data.objects.remove(o)
        add(os.path.join(SM, "interior_front.stl"), RED, lambda v: v + (0, 0, s(48)))
        add(os.path.join(SM, f"interior_rear_{'odd_lav' if odd else 'even'}.stl"), RED, lambda v: v + (half, 0, s(48)))
    def box(mat, a, b):
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
        o.scale = [U*(q-p) for p, q in zip(a, b)]; o.location = [U*(p+q)/2 for p, q in zip(a, b)]; o.data.materials.append(mat)
    def track(x0, x1, y=0):
        rail, tie = material("rail", (.35, .32, .30), .35, .7), material("tie", (.10, .075, .055), .8)
        for k in (-1, 1): box(rail, (x0, y+k*8.65-.4, -2), (x1, y+k*8.65+.4, 0)); box(rail, (x0, y+k*8.65-.9, -2.2), (x1, y+k*8.65+.9, -1.9))
        for i in range(int((x1-x0)/6.5)): box(tie, (x0+6.5*i+2, y-15, -4), (x0+6.5*i+4.8, y+15, -2.2))
    def floor(z):
        bpy.ops.mesh.primitive_plane_add(size=900, location=(0, 0, U*z)); bpy.context.object.data.materials.append(material("floor", (.86, .87, .88), .7))

    def shoot(name, eye, aim, lens, w, h, sun=(-.45, -.75, .75)):
        sc = bpy.context.scene; cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
        cam.location = [U*v for v in eye]; cam.rotation_euler = (Vector(aim)-Vector(eye)).to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = lens; cam.data.clip_end = 2000
        for d, power, size in ((sun, 1, 14), ((sun[0]*.3, -sun[1], sun[2]*1.5), .35, 25)):       # key and fill
            l = bpy.data.lights.new("key", "AREA"); l.size = size; o = bpy.data.objects.new("key", l); sc.collection.objects.link(o)
            v = Vector(d).normalized()*32; o.location = Vector(aim)*U + v; o.rotation_euler = v.to_track_quat("Z", "Y").to_euler(); l.energy = 11000*power
        wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True; wd.node_tree.nodes["Background"].inputs[0].default_value = (.93, .96, 1, 1); wd.node_tree.nodes["Background"].inputs[1].default_value = .5
        sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences
        for t in () if cpu else ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
            try: pr.compute_device_type = t; pr.get_devices()
            except Exception: continue
            if any(d.type == t for d in pr.devices):
                for d in pr.devices: d.use = d.type == t
                sc.cycles.device = "GPU"; break
        sc.cycles.samples = 48 if draft else 160; sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 24
        sc.view_settings.view_transform = "Standard"; sc.view_settings.exposure = -.45        # keeps the decal colors true
        sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.resolution_percentage = 50 if draft else 100
        sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 90
        sc.render.filepath = os.path.join(tmp if draft else HERE, name + ".jpg")
        bpy.ops.render.render(write_still=True)
        if draft: import shutil; shutil.copy(sc.render.filepath, os.environ.get("DRAFTS", HERE))

    for name in names:
        bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete()
        if name == "train":
            for i, (car, num) in enumerate((("A", 6194), ("B", 6195))):
                x = i*(s(L)+3); shell(car, num, x); under(x); trucks(x); inside(car, x)
            track(-150, 700); floor(-4); shoot(name, (-165, -265, 88), (112, 0, 10), 50, 2000, 860)
        elif name == "family":                   # the LIRR's M3 of about 2001 on the next track
            for i, (car, num) in enumerate((("A", 6194), ("B", 6195))):
                x = i*(s(L)+3); shell(car, num, x); under(x); trucks(x); inside(car, x)
            m3(9821, -48, 52); m3(9822, 2*s(1010.7) - 47, 52, turned=True)
            for y in (0, 52): track(-300, 800, y)
            floor(-4); shoot(name, (-222, -159, 82), (38, 26, 13), 54, 2000, 1000)
        elif name == "front":
            shell("A", 6194); under(); trucks(); inside("A"); track(-150, 400); floor(-4)
            shoot(name, (-122, -60, 58), (8, -1, 17), 70, 1400, 1100)
        elif name == "paper":
            shell("A", 6194, paper=True); under(); trucks(); track(-150, 400); floor(-4)
            shoot(name, (-140, -245, 80), (100, 0, 11), 50, 2000, 860)
        elif name == "exploded":
            trucks(); under(z0=22); inside("A", z0=52); shell("A", 6194, z0=88); floor(-.72)
            shoot(name, (-40, -470, 190), (128, 0, 58), 58, 1800, 1200)
        elif name == "interior":
            inside("A"); floor(s(46)-1.5); shoot(name, (60, -245, 310), (127, 0, 14), 48, 2000, 760)
        elif name == "truck":
            trucks(where=(0,)); floor(-.72); shoot(name, (-60, -100, 62), (0, 0, 4), 85, 1400, 900)
        elif name == "clips":                    # the truck as it is printed, clips up; and what goes into a wheelset
            LIGHT = material("printed wheel", (.62, .60, .56), .5); za = s(32.3) - 4.8; xa = s(41); floor(-.02)
            part(os.path.join(STL, "truck_clip.stl"), DARK)
            for x, z in ((-xa, za), (xa, za+13)):
                lying("hollow_axle", LIGHT, x, -7.2, z)
                for k in (-1, 1): lying("hollow_wheel", LIGHT, x, k*7.2, z, way=k); screw(x, k*(7.2+1.9+1.6), z, -k)
            for x, kind, l, gap in ((34, "solid", 18.6, 7), (54, "hollow", 14.4, 6)):
                lying(f"{kind}_axle", LIGHT, x, -l/2, 5.5)
                for k in (-1, 1):
                    lying(f"{kind}_wheel", LIGHT, x, k*(l/2+gap), 5.5, way=k)
                    if kind == "hollow": screw(x, k*(l/2+gap+11), 5.5, -k)
            shoot(name, (66, -135, 98), (25, -3, 4), 62, 1600, 900)

if __name__ == "__main__":
    if "--" in sys.argv and "bpy" in sys.modules or any("blender" in a for a in sys.argv[:1]):
        a = sys.argv[sys.argv.index("--")+1:]; render(a[0], a[1] == "draft", a[2] == "cpu", a[3:])
    else: main()
