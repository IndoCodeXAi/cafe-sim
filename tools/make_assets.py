#!/usr/bin/env python3
"""Cafe Sim v1 low-poly 64-bit style assets: GLBs + preview sheet.
Stdlib + Pillow. Bright colors, no neon."""
import json, math, struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "models"
OUT.mkdir(parents=True, exist_ok=True)

COLORS = {
    "cream": (0.98, 0.92, 0.78), "roof_red": (0.82, 0.32, 0.24),
    "wood": (0.62, 0.42, 0.26), "wood_dark": (0.45, 0.30, 0.18),
    "white": (0.96, 0.96, 0.94), "gray": (0.62, 0.64, 0.67),
    "dark": (0.25, 0.26, 0.28), "glass": (0.55, 0.80, 0.95),
    "green": (0.35, 0.72, 0.32), "green_dark": (0.24, 0.58, 0.26),
    "skin": (0.98, 0.80, 0.62), "shirt_blue": (0.25, 0.50, 0.88),
    "pants": (0.30, 0.32, 0.55), "hair": (0.30, 0.20, 0.12),
    "coffee": (0.35, 0.20, 0.10), "pink": (0.95, 0.62, 0.72),
    "yellow": (0.98, 0.80, 0.25), "grass": (0.45, 0.80, 0.38),
    "path": (0.85, 0.78, 0.62),
}


def box(cx, cy, cz, sx, sy, sz, color):
    x0, x1, y0, y1, z0, z1 = cx-sx/2, cx+sx/2, cy-sy/2, cy+sy/2, cz-sz/2, cz+sz/2
    v = [(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1),
         (x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)]
    tris = []
    for a,b,c,d in [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]:
        tris += [(v[a],v[b],v[c]), (v[a],v[c],v[d])]
    return (tris, color)


def prism_roof(cx, cy, cz, sx, sy, sz, color):
    # gable roof: ridge along z
    x0, x1, z0, z1 = cx-sx/2, cx+sx/2, cz-sz/2, cz+sz/2
    a,b,c,d = (x0,cy,z0),(x1,cy,z0),(x1,cy,z1),(x0,cy,z1)
    e,f = (cx,cy+sy,z0),(cx,cy+sy,z1)
    tris = [(a,b,e),(d,f,c),(b,c,f),(b,f,e),(d,a,e),(d,e,f)]
    return (tris, color)


def cyl(cx, cy, cz, r, h, color, segs=12):
    tris = []
    for i in range(segs):
        a0, a1 = 2*math.pi*i/segs, 2*math.pi*(i+1)/segs
        b0 = (cx+r*math.cos(a0), cy-h/2, cz+r*math.sin(a0))
        b1 = (cx+r*math.cos(a1), cy-h/2, cz+r*math.sin(a1))
        t0 = (cx+r*math.cos(a0), cy+h/2, cz+r*math.sin(a0))
        t1 = (cx+r*math.cos(a1), cy+h/2, cz+r*math.sin(a1))
        tris += [(b0,b1,t1),(b0,t1,t0),((cx,cy+h/2,cz),t0,t1),((cx,cy-h/2,cz),b1,b0)]
    return (tris, color)


def cone(cx, cy, cz, r, h, color, segs=12):
    tris = []
    for i in range(segs):
        a0, a1 = 2*math.pi*i/segs, 2*math.pi*(i+1)/segs
        b0 = (cx+r*math.cos(a0), cy-h/2, cz+r*math.sin(a0))
        b1 = (cx+r*math.cos(a1), cy-h/2, cz+r*math.sin(a1))
        tris += [(b0,b1,(cx,cy+h/2,cz)), ((cx,cy-h/2,cz),b1,b0)]
    return (tris, color)


MODELS = {
    "cafe_building": [
        box(0, 1.3, 0, 6, 2.6, 5, "cream"),
        prism_roof(0, 2.6, 0, 6.8, 1.6, 5.8, "roof_red"),
        box(0, 1.0, 2.53, 1.0, 2.0, 0.1, "wood_dark"),          # door
        box(-1.9, 1.7, 2.53, 1.4, 1.1, 0.1, "glass"),          # windows
        box(1.9, 1.7, 2.53, 1.4, 1.1, 0.1, "glass"),
        box(0, 2.35, 2.6, 2.6, 0.5, 0.12, "wood"),            # sign board
        cyl(0, 2.35, 2.7, 0.16, 0.08, "white"),             # sign cup dot
        box(0, 0.08, 3.4, 2.2, 0.16, 1.6, "path"),             # step
    ],
    "coffee_machine": [
        box(0, 0.45, 0, 0.8, 0.9, 0.7, "dark"),
        box(0, 0.95, 0, 0.7, 0.12, 0.6, "gray"),
        box(0, 0.62, 0.37, 0.5, 0.3, 0.06, "gray"),
        cyl(0, 0.42, 0.38, 0.07, 0.16, "dark"),
        box(-0.22, 0.82, 0.37, 0.12, 0.08, 0.05, "roof_red"),
        box(0.22, 0.82, 0.37, 0.12, 0.08, 0.05, "green"),
        box(0, 0.06, 0.3, 0.6, 0.08, 0.4, "gray"),
    ],
    "table_chair": [
        cyl(0, 0.75, 0, 0.55, 0.08, "wood", segs=14),
        cyl(0, 0.37, 0, 0.07, 0.74, "wood_dark"),
        cyl(0, 0.04, 0, 0.32, 0.08, "wood_dark", segs=14),
        box(0.95, 0.45, 0, 0.45, 0.08, 0.45, "wood"),
        box(1.16, 0.85, 0, 0.08, 0.85, 0.45, "wood"),
        box(0.78, 0.22, 0.16, 0.07, 0.45, 0.07, "wood_dark"),
        box(0.78, 0.22, -0.16, 0.07, 0.45, 0.07, "wood_dark"),
        box(1.12, 0.22, 0.16, 0.07, 0.45, 0.07, "wood_dark"),
        box(1.12, 0.22, -0.16, 0.07, 0.45, 0.07, "wood_dark"),
    ],
    "coffee_cup": [
        cyl(0, 0.14, 0, 0.16, 0.28, "white", segs=14),
        cyl(0, 0.27, 0, 0.14, 0.03, "coffee", segs=14),
        box(0.2, 0.14, 0, 0.08, 0.14, 0.05, "white"),
        cyl(0, 0.02, 0, 0.24, 0.04, "pink", segs=14),
    ],
    "customer": [
        box(0, 1.55, 0, 0.42, 0.45, 0.42, "skin"),             # head
        box(0, 1.82, 0, 0.46, 0.14, 0.46, "hair"),             # hair
        box(0, 1.02, 0, 0.55, 0.65, 0.35, "shirt_blue"),       # body
        box(-0.38, 1.0, 0, 0.16, 0.6, 0.2, "shirt_blue"),      # arms
        box(0.38, 1.0, 0, 0.16, 0.6, 0.2, "shirt_blue"),
        box(-0.38, 0.62, 0, 0.15, 0.18, 0.18, "skin"),
        box(0.38, 0.62, 0, 0.15, 0.18, 0.18, "skin"),
        box(-0.15, 0.35, 0, 0.2, 0.7, 0.24, "pants"),          # legs
        box(0.15, 0.35, 0, 0.2, 0.7, 0.24, "pants"),
        box(-0.15, 0.04, 0.05, 0.22, 0.08, 0.34, "dark"),      # shoes
        box(0.15, 0.04, 0.05, 0.22, 0.08, 0.34, "dark"),
    ],
    "tree": [
        cyl(0, 0.6, 0, 0.16, 1.2, "wood_dark", segs=8),
        cone(0, 1.9, 0, 0.95, 1.6, "green", segs=10),
        cone(0, 2.7, 0, 0.7, 1.3, "green_dark", segs=10),
    ],
    "village_house": [
        box(0, 1.1, 0, 3.4, 2.2, 3, "pink"),
        prism_roof(0, 2.2, 0, 4.0, 1.2, 3.6, "wood_dark"),
        box(0, 0.8, 1.53, 0.8, 1.6, 0.1, "wood_dark"),
        box(-1.0, 1.4, 1.53, 0.8, 0.8, 0.1, "glass"),
        box(1.0, 1.4, 1.53, 0.8, 0.8, 0.1, "glass"),
    ],
    "counter_register": [
        box(0, 0.55, 0, 2.4, 1.1, 0.8, "wood"),
        box(0, 1.14, 0, 2.6, 0.1, 0.95, "wood_dark"),
        box(0.7, 1.42, 0, 0.55, 0.45, 0.5, "dark"),
        box(0.7, 1.58, 0.27, 0.4, 0.22, 0.05, "glass"),
        box(0.7, 1.3, 0.27, 0.45, 0.12, 0.05, "gray"),
    ],
}


def normal(a, b, c):
    ux, uy, uz = b[0]-a[0], b[1]-a[1], b[2]-a[2]
    vx, vy, vz = c[0]-a[0], c[1]-a[1], c[2]-a[2]
    nx, ny, nz = uy*vz-uz*vy, uz*vx-ux*vz, ux*vy-uy*vx
    l = math.sqrt(nx*nx+ny*ny+nz*nz) or 1.0
    return (nx/l, ny/l, nz/l)


def write_glb(name, parts):
    mats, mat_idx = [], {}
    for _t, color in parts:
        if color not in mat_idx:
            mat_idx[color] = len(mats)
            r, g, b = COLORS[color]
            mats.append({"name": color, "pbrMetallicRoughness": {
                "baseColorFactor": [r, g, b, 1.0], "metallicFactor": 0.0,
                "roughnessFactor": 0.85}, "doubleSided": True})
    meshes, nodes, accessors, views, chunks, offset = [], [], [], [], [], 0
    for i, (tris, color) in enumerate(parts):
        verts, norms = [], []
        for a, b, c in tris:
            n = normal(a, b, c)
            for v in (a, b, c):
                verts.extend(v); norms.extend(n)
        for data, is_pos in ((verts, True), (norms, False)):
            raw = struct.pack("<%df" % len(data), *data)
            views.append({"buffer": 0, "byteOffset": offset,
                          "byteLength": len(raw), "target": 34962})
            offset += len(raw); chunks.append(raw)
            acc = {"bufferView": len(views)-1, "componentType": 5126,
                   "count": len(data)//3, "type": "VEC3"}
            if is_pos:
                acc["min"] = [min(data[0::3]), min(data[1::3]), min(data[2::3])]
                acc["max"] = [max(data[0::3]), max(data[1::3]), max(data[2::3])]
            accessors.append(acc)
        meshes.append({"name": f"{name}_{i}", "primitives": [{
            "attributes": {"POSITION": len(accessors)-2, "NORMAL": len(accessors)-1},
            "material": mat_idx[color]}]})
        nodes.append({"name": f"{name}_{i}", "mesh": len(meshes)-1})
    bin_data = b"".join(chunks)
    gltf = {"asset": {"version": "2.0", "generator": "cafe-sim make_assets.py"},
            "scene": 0, "scenes": [{"name": name, "nodes": list(range(len(nodes)))}],
            "nodes": nodes, "meshes": meshes, "materials": mats,
            "accessors": accessors, "bufferViews": views,
            "buffers": [{"byteLength": len(bin_data)}]}
    jd = json.dumps(gltf, separators=(",", ":")).encode()
    jd += b" " * ((4 - len(jd) % 4) % 4)
    bin_data += b"\x00" * ((4 - len(bin_data) % 4) % 4)
    total = 12 + 8 + len(jd) + 8 + len(bin_data)
    glb = struct.pack("<III", 0x46546C67, 2, total)
    glb += struct.pack("<II", len(jd), 0x4E4F534A) + jd
    glb += struct.pack("<II", len(bin_data), 0x004E4942) + bin_data
    (OUT / f"{name}.glb").write_bytes(glb)
    return sum(len(t) for t, _c in parts)


def render_scene():
    from PIL import Image, ImageDraw
    W, H = 1200, 800
    img = Image.new("RGB", (W, H), (114, 191, 242))
    draw = ImageDraw.Draw(img)
    ay, ax = math.radians(-28), math.radians(18)

    def place(parts, dx, dz, scale=1.0):
        out = []
        for tris, color in parts:
            moved = [tuple((v[0]*scale+dx, v[1]*scale, v[2]*scale+dz) for v in t)
                     for t in tris]
            out.append((moved, color))
        return out

    scene = []
    scene += place([box(0, -0.06, 0, 26, 0.12, 18, "grass")], 0, 0)
    scene += place([box(0, 0.01, 4.5, 26, 0.04, 2.2, "path")], 0, 0)
    scene += place(MODELS["cafe_building"], -2.5, -2.5)
    scene += place(MODELS["village_house"], 6.5, -3.5, 0.9)
    scene += place(MODELS["tree"], -7.5, -1)
    scene += place(MODELS["tree"], 3.2, -4.5, 1.2)
    scene += place(MODELS["tree"], 9.5, 0.5, 0.85)
    scene += place(MODELS["customer"], -1.2, 2.2)
    scene += place(MODELS["table_chair"], 1.8, 1.6)
    scene += place(MODELS["coffee_cup"], 1.8, 1.6)
    # lift cup onto table
    scene[-1] = ([tuple((v[0], v[1]+0.79, v[2]) for v in t) for t in scene[-1][0]],
                 scene[-1][1])

    def project(v):
        x, y, z = v
        x, z = x*math.cos(ay)+z*math.sin(ay), -x*math.sin(ay)+z*math.cos(ay)
        y, z = y*math.cos(ax)-z*math.sin(ax), y*math.sin(ax)+z*math.cos(ax)
        s = 52
        return (W/2 + x*s, H*0.62 - y*s, z)

    light = (0.45, 0.75, 0.55)
    ll = math.sqrt(sum(c*c for c in light)); light = tuple(c/ll for c in light)
    faces = []
    for tris, color in scene:
        base = COLORS[color]
        for a, b, c in tris:
            n = normal(a, b, c)
            nx, ny, nz = n
            nx, nz = nx*math.cos(ay)+nz*math.sin(ay), -nx*math.sin(ay)+nz*math.cos(ay)
            ny, nz = ny*math.cos(ax)-nz*math.sin(ax), ny*math.sin(ax)+nz*math.cos(ax)
            if nz < -0.02:
                continue
            shade = 0.58 + 0.42*max(0.0, nx*light[0]+ny*light[1]+nz*light[2])
            col = tuple(min(255, int(base[i]*255*shade)) for i in range(3))
            pts = [project(v) for v in (a, b, c)]
            faces.append((sum(p[2] for p in pts)/3,
                          [(p[0], p[1]) for p in pts], col))
    # Proper z-buffer rasterizer (painter's algorithm artifacts on roofs)
    import numpy as np
    arr = np.array(img, dtype=np.uint8)
    zbuf = np.full((H, W), -1e9, dtype=np.float64)
    # need per-vertex depth: rebuild faces with depth
    for tris, color in scene:
        base = COLORS[color]
        for a, b, c in tris:
            n = normal(a, b, c)
            nx, ny, nz = n
            nx, nz = nx*math.cos(ay)+nz*math.sin(ay), -nx*math.sin(ay)+nz*math.cos(ay)
            ny, nz = ny*math.cos(ax)-nz*math.sin(ax), ny*math.sin(ax)+nz*math.cos(ax)
            shade = 0.58 + 0.42*max(0.0, abs(nx*light[0]+ny*light[1]+nz*light[2]))
            col = np.array([min(255, int(base[i]*255*shade)) for i in range(3)], dtype=np.uint8)
            pts = [project(v) for v in (a, b, c)]
            xs = [q[0] for q in pts]; ys = [q[1] for q in pts]; zs = [q[2] for q in pts]
            x0, x1 = max(0, int(min(xs))), min(W-1, int(max(xs))+1)
            y0, y1 = max(0, int(min(ys))), min(H-1, int(max(ys))+1)
            if x1 < x0 or y1 < y0:
                continue
            gx, gy = np.meshgrid(np.arange(x0, x1+1), np.arange(y0, y1+1))
            den = (ys[1]-ys[2])*(xs[0]-xs[2]) + (xs[2]-xs[1])*(ys[0]-ys[2])
            if abs(den) < 1e-9:
                continue
            w0 = ((ys[1]-ys[2])*(gx-xs[2]) + (xs[2]-xs[1])*(gy-ys[2])) / den
            w1 = ((ys[2]-ys[0])*(gx-xs[2]) + (xs[0]-xs[2])*(gy-ys[2])) / den
            w2 = 1 - w0 - w1
            inside = (w0 >= -0.001) & (w1 >= -0.001) & (w2 >= -0.001)
            z = w0*zs[0] + w1*zs[1] + w2*zs[2]
            region = zbuf[y0:y1+1, x0:x1+1]
            mask = inside & (z > region)
            region[mask] = z[mask]
            sub = arr[y0:y1+1, x0:x1+1]
            sub[mask] = col
    img = Image.fromarray(arr)
    out = ROOT / "assets" / "preview-mockup.png"
    img.save(out)
    print("wrote", out)


if __name__ == "__main__":
    for name, parts in MODELS.items():
        tris = write_glb(name, parts)
        print(name, tris, "triangles")
    try:
        render_scene()
    except ImportError:
        print('Pillow not available; skipping preview render (CI)')
