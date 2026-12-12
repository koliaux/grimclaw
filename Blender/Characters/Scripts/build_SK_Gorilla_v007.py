"""GRIMCLAW — Palier B1 : gorille stylisé et rig découpable (v007, dark fantasy : gorille maudit, sans jambes, bras longs collés au torse, tête et épaules plus massives, torse sculpté, 3 doigts + pouce, texture de fourrure 1024 cuite).

Construit dans la scène Blender courante (la vide d'abord) :
  - 3 meshes skinnés fermés : SK_Gorilla_Body, _ArmL, _ArmR (pas de jambes : torse flottant)
  - l'armature RIG_Gorilla (os préfixés B_)
  - 6 points d'attache (Empties) : Head, Face, Back, LeftWrist, RightWrist, ToolGrip
  - 1 matériau M_Gorilla + textures palette T_Gorilla_BC / T_Gorilla_Mask

Lancer depuis Blender (Scripting) ou via le connecteur MCP :
    exec(compile(open(PATH).read(), PATH, 'exec'))
Résultat dans la variable globale REPORT.
Repère : 1 unité = 1 m, Z en haut, le gorille regarde vers -Y (devient +Z dans Unity).
"""
import bpy, bmesh, math, os
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

ROOT = r"C:/Users/leopr/GRIMCLAW/Blender/Characters"
TEX_DIR = os.path.join(ROOT, "Textures")
os.makedirs(TEX_DIR, exist_ok=True)

scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = 1.0
scene.unit_settings.length_unit = 'METERS'

# ---------------------------------------------------------------- reset
if bpy.context.object and bpy.context.object.mode != 'OBJECT':
    bpy.ops.object.mode_set(mode='OBJECT')
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for coll in (bpy.data.meshes, bpy.data.armatures, bpy.data.materials,
             bpy.data.images, bpy.data.cameras, bpy.data.lights):
    for d in list(coll):
        if d.users == 0:
            coll.remove(d)

# ---------------------------------------------------------------- palette
# Grille 4x4 de cases de 64 px dans une texture 256x256.
FUR, SKIN, EYE, PUPIL, FUR_DARK, LIGHT, RUNE, BONE = 0, 1, 2, 3, 4, 5, 6, 7
PALETTE = {
    FUR:      ((0.135, 0.115, 0.155), 1.0),   # (couleur sRGB, masque couleur joueur) fourrure violacée sombre
    SKIN:     ((0.17, 0.13, 0.14), 0.0),
    EYE:      ((0.62, 0.28, 1.00), 0.0),      # yeux maudits, lumineux
    PUPIL:    ((0.02, 0.01, 0.03), 0.0),
    FUR_DARK: ((0.05, 0.045, 0.06), 0.6),
    LIGHT:    ((0.40, 0.37, 0.39), 0.0),      # visage et plastron gris cendre
    RUNE:     ((0.60, 0.22, 1.00), 0.0),      # griffures runiques lumineuses
    BONE:     ((0.62, 0.57, 0.48), 0.0),      # cornes d'os
}
GRID = 4
EMISSIVE = {EYE: 1.0, RUNE: 1.0}

def add_cone(bm, base, direction, r, length, colour, col_layer, rigid_layer=None, rigid=0):
    """Touffe de poils ou corne : cône fermé à 6 côtés posé sur la surface."""
    before = set(bm.faces)
    d = Vector(direction).normalized()
    rot = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    M = Matrix.Translation(Vector(base) + d * length * 0.5) @ rot
    res = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=True, segments=6, radius1=r, radius2=0.0, depth=length, matrix=M)
    bmesh.ops.remove_doubles(bm, verts=res["verts"], dist=1e-5)
    for fc in set(bm.faces) - before:
        if fc.is_valid:
            fc[col_layer] = colour
            if rigid_layer is not None:
                fc[rigid_layer] = rigid
            fc.smooth = False

def swatch_center(idx):
    ix, iy = idx % GRID, idx // GRID
    return ((ix + 0.5) / GRID, 1.0 - (iy + 0.5) / GRID)

# ---------------------------------------------------------------- squelette de base (côté gauche = +X)
J = {
    'pelvis': (0, 0.03, 0.66), 'belly': (0, 0, 0.80), 'chest': (0, -0.02, 0.97),
    'upchest': (0, -0.01, 1.08), 'neck': (0, -0.04, 1.15), 'head': (0, -0.09, 1.26),
    'headtop': (0, -0.05, 1.42),
    'shoulder': (0.235, 0, 1.06), 'elbow': (0.355, -0.03, 0.70), 'fore': (0.385, -0.05, 0.52),
    'wrist': (0.415, -0.06, 0.32), 'palm': (0.435, -0.08, 0.22), 'tip': (0.445, -0.12, 0.10),
    'thumb': (0.44, -0.15, 0.25),
    'hip': (0.12, 0, 0.55), 'knee': (0.15, -0.02, 0.31), 'ankle': (0.16, 0, 0.09),
    'toe': (0.17, -0.11, 0.05),
}

def P(name, side=1):
    x, y, z = J[name]
    return Vector((x * side, y, z))

def skin_mesh(name, verts, edges, radii, decimate=1.0):
    me = bpy.data.meshes.new(name + "_src")
    me.from_pydata([tuple(v) for v in verts], edges, [])
    ob = bpy.data.objects.new(name + "_src", me)
    scene.collection.objects.link(ob)
    ob.modifiers.new("Skin", 'SKIN')
    for i, r in enumerate(radii):
        if not isinstance(r, tuple):
            r = (r, r)
        me.skin_vertices[0].data[i].radius = r
    me.skin_vertices[0].data[0].use_root = True
    ss = ob.modifiers.new("Sub", 'SUBSURF')
    ss.levels = 2
    ss.render_levels = 2
    if decimate < 1.0:
        dm = ob.modifiers.new('Dec', 'DECIMATE')
        dm.ratio = decimate
    dg = bpy.context.evaluated_depsgraph_get()
    res = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    res.name = name
    if decimate < 1.0:
        # la décimation peut ouvrir de petits trous : on les rebouche pour garder des meshes fermés
        bmf = bmesh.new(); bmf.from_mesh(res)
        bmesh.ops.remove_doubles(bmf, verts=bmf.verts, dist=0.0005)
        bmesh.ops.holes_fill(bmf, edges=bmf.edges, sides=0)
        bmesh.ops.triangulate(bmf, faces=[fc for fc in bmf.faces if len(fc.verts) > 4])
        bmf.to_mesh(res); bmf.free()
    bpy.data.objects.remove(ob, do_unlink=True)
    bpy.data.meshes.remove(me)
    return res

def body_src():
    names = ['pelvis', 'belly', 'chest', 'upchest', 'neck', 'head', 'headtop']
    v = [P(n) for n in names] + [P('shoulder', 1), P('shoulder', -1)]
    r = [(0.19, 0.16), (0.25, 0.21), (0.32, 0.245), (0.33, 0.22), (0.15, 0.13),
         (0.195, 0.18), (0.12, 0.115), 0.175, 0.175]
    e = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (3, 7), (3, 8)]
    return skin_mesh("SK_Gorilla_Body", v, e, r)

def fingers(side):
    """3 doigts (base, milieu, bout) + pouce (milieu, bout), main pendante, paume vers le corps."""
    palm, tip = P('palm', side), P('tip', side)
    d = (tip - palm).normalized()
    inward = Vector((-side, 0, 0))
    out = {}
    for i, oy in enumerate((-0.042, 0.0, 0.042), 1):
        base = palm + d * 0.045 + Vector((0, oy, 0))
        mid = base + d * 0.06 + inward * 0.008
        end = mid + d * 0.05 + inward * 0.02
        out[f"F{i}"] = (base, mid, end)
    tb = palm + Vector((-0.02 * side, -0.035, 0.035))
    tm = tb + Vector((-0.02 * side, -0.045, -0.02))
    te = tm + Vector((-0.015 * side, -0.03, -0.04))
    out["T"] = (tb, tm, te)
    return out

def arm_src(side, nm):
    names = ['shoulder', 'elbow', 'fore', 'wrist', 'palm']
    v = [P(n, side) for n in names]
    r = [0.15, 0.10, 0.13, 0.082, (0.097, 0.072)]
    e = [(0, 1), (1, 2), (2, 3), (3, 4)]
    fg = fingers(side)
    for k in ("F1", "F2", "F3"):
        b, m, t = fg[k]
        i = len(v); v += [b, m, t]; r += [0.03, 0.027, 0.023]
        e += [(4, i), (i, i + 1), (i + 1, i + 2)]
    b, m, t = fg["T"]
    i = len(v); v += [b, m, t]; r += [0.034, 0.03, 0.024]
    e += [(4, i), (i, i + 1), (i + 1, i + 2)]
    me = skin_mesh(nm, v, e, r, decimate=0.5)
    bmt = bmesh.new(); bmt.from_mesh(me)
    cl = bmt.faces.layers.int.get("col") or bmt.faces.layers.int.new("col")
    sh, el, fo = P('shoulder', side), P('elbow', side), P('fore', side)
    for base, d, rr, ln in (
        (sh + Vector((0.08 * side, 0.0, 0.08)), (0.5 * side, 0.15, 0.85), 0.05, 0.12),
        (sh + Vector((0.12 * side, 0.04, 0.0)), (1.0 * side, 0.2, 0.25), 0.045, 0.10),
        (sh + Vector((0.11 * side, -0.05, -0.02)), (0.9 * side, -0.3, 0.2), 0.04, 0.09),
        (el + Vector((0.02 * side, 0.07, 0.0)), (0.25 * side, 1.0, -0.25), 0.04, 0.10),
        (fo + Vector((0.10 * side, 0.0, 0.03)), (1.0 * side, 0.1, -0.45), 0.035, 0.08),
        (fo + Vector((0.09 * side, 0.04, -0.06)), (1.0 * side, 0.4, -0.5), 0.03, 0.07),
    ):
        add_cone(bmt, base, d, rr, ln, FUR_DARK, cl)
    bmt.to_mesh(me); bmt.free()
    return me

def leg_src(side, nm):
    names = ['hip', 'knee', 'ankle', 'toe']
    v = [P(n, side) for n in names]
    r = [0.115, 0.09, 0.07, 0.06]
    e = [(0, 1), (1, 2), (2, 3)]
    return skin_mesh(nm, v, e, r)

meshes = {
    'Body': body_src(),
    'ArmL': arm_src(1, "SK_Gorilla_ArmL"), 'ArmR': arm_src(-1, "SK_Gorilla_ArmR"),
}


# Poser les pieds au sol (z min = 0) : décalage appliqué à tout (meshes + joints).
# Même repère que la v001 : le sol virtuel reste à z = 0 (yeux à ~1,25 m), le torse flotte au-dessus.
_tmp = leg_src(1, "_tmp_leg")
zmin = min(v.co.z for v in _tmp.vertices)
bpy.data.meshes.remove(_tmp)
for me in meshes.values():
    me.transform(Matrix.Translation((0, 0, -zmin)))
for k, (x, y, z) in list(J.items()):
    J[k] = (x, y, z - zmin)

# ---------------------------------------------------------------- détails du visage et du torse (coques fermées fusionnées au corps)
bm = bmesh.new()
bm.from_mesh(meshes['Body'])
col = bm.faces.layers.int.new("col")
rigid = bm.faces.layers.int.new("rigid_head")
for f in bm.faces:
    f[col] = FUR
bvh = BVHTree.FromBMesh(bm)

def surface(x, z, axis='front'):
    if axis == 'front':
        loc, *_ = bvh.ray_cast(Vector((x, -2, z)), Vector((0, 1, 0)))
    else:
        loc, *_ = bvh.ray_cast(Vector((2 * axis, 0, z)), Vector((-axis, 0, 0)))
    return loc

def add_shell(center, scale, colour, head=False, seg=(10, 6), rot=None):
    before = set(bm.faces)
    R = rot.to_4x4() if rot is not None else Matrix.Identity(4)
    M = Matrix.Translation(center) @ R @ Matrix.Diagonal((*scale, 1.0))
    bmesh.ops.create_uvsphere(bm, u_segments=seg[0], v_segments=seg[1], radius=1.0, matrix=M)
    for f in set(bm.faces) - before:
        f[col] = colour
        f[rigid] = 1 if head else 0
        f.smooth = False

hz = J['head'][2]
s = surface(0, hz - 0.05); add_shell(s + Vector((0, 0.03, 0)), (0.09, 0.07, 0.065), LIGHT, True, (12, 8))   # museau
s = surface(0, hz + 0.01); add_shell(s + Vector((0, 0.028, 0)), (0.14, 0.06, 0.09), LIGHT, True, (12, 8))   # masque du visage
s = surface(0, hz + 0.045); add_shell(s + Vector((0, 0.02, 0)), (0.15, 0.06, 0.04), FUR_DARK, True, (12, 6))      # arcade
s = surface(0, hz - 0.085); add_shell(s + Vector((0, 0.01, 0)), (0.045, 0.012, 0.006), PUPIL, True, (8, 4))        # bouche
for side in (1, -1):
    s = surface(0.05 * side, hz + 0.005)
    c = s + Vector((0, -0.024, 0))
    add_shell(c, (0.029, 0.029, 0.029), EYE, True, (10, 7))                                            # œil
    add_shell(c + Vector((0, -0.024, 0)), (0.013, 0.008, 0.013), PUPIL, True, (8, 5))                 # pupille
    add_shell(c + Vector((0, 0.006, 0.012)), (0.034, 0.02, 0.016), FUR_DARK, True, (8, 4))             # paupière
    s2 = surface(0.022 * side, hz - 0.045); add_shell(s2 + Vector((0, 0.004, 0)), (0.012, 0.008, 0.008), PUPIL, True, (6, 4))  # narine
    s = surface(0, hz, side); add_shell(s + Vector((-0.01 * side, 0, 0)), (0.02, 0.032, 0.04), SKIN, True, (10, 6))  # oreille
for side in (1, -1):
    s = surface(0.07 * side, J['chest'][2] + 0.03); add_shell(s + Vector((0, 0.035, 0)), (0.135, 0.06, 0.13), LIGHT, False, (10, 7))  # pectoraux
s = surface(0, J['belly'][2] + 0.06); add_shell(s + Vector((0, 0.04, 0)), (0.17, 0.055, 0.15), LIGHT, False, (10, 7))  # ventre
# cornes d'os courbées vers l'arrière
hd = P('head')
for side in (1, -1):
    add_cone(bm, hd + Vector((0.10 * side, 0.02, 0.10)), (0.45 * side, 0.55, 0.7), 0.032, 0.11, BONE, col, rigid, 1)
    add_cone(bm, hd + Vector((0.15 * side, 0.09, 0.15)), (0.3 * side, 0.9, 0.2), 0.018, 0.06, BONE, col, rigid, 1)
# crête de poils sur le dos et les épaules
for i, zz in enumerate((J['upchest'][2] + 0.04, J['upchest'][2] - 0.06, J['chest'][2] - 0.08)):
    add_cone(bm, Vector((0, 0.17 - 0.01 * i, zz)), (0, 1.0, 0.35), 0.06 - 0.008 * i, 0.12 - 0.015 * i, FUR_DARK, col)
for side in (1, -1):
    add_cone(bm, Vector((0.17 * side, 0.08, J['upchest'][2] + 0.08)), (0.5 * side, 0.6, 0.6), 0.05, 0.11, FUR_DARK, col)
# trois griffures runiques lumineuses sur le torse (la griffe de GrimClaw)
bvh_s = BVHTree.FromBMesh(bm)
for i, xx in enumerate((-0.055, 0.0, 0.055)):
    zc = J['chest'][2] + 0.01 + (0.012 if i == 1 else 0.0)
    hit = bvh_s.ray_cast(Vector((xx, -2, zc)), Vector((0, 1, 0)))[0]
    if hit is not None:
        add_shell(hit + Vector((0, 0.002, 0)), (0.008, 0.01, 0.075), RUNE, False, (6, 6),
                  rot=Matrix.Rotation(math.radians(-22), 3, 'Y'))

bm.to_mesh(meshes['Body'])
bm.free()

# ---------------------------------------------------------------- armature
arm_data = bpy.data.armatures.new("RIG_Gorilla")
arm = bpy.data.objects.new("RIG_Gorilla", arm_data)
scene.collection.objects.link(arm)
arm.show_in_front = True
bpy.context.view_layer.objects.active = arm
arm.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
eb = arm_data.edit_bones

def V(n, side=1):
    return P(n, side)

def bone(name, head, tail, parent=None, connect=False):
    b = eb.new(name)
    b.head, b.tail = head, tail
    if parent:
        b.parent = eb[parent]
        b.use_connect = connect
    return b

z = lambda n: V(n).z
bone("B_Root", Vector((0, 0, 0)), Vector((0, 0, 0.15)))
bone("B_Hips", V('pelvis'), Vector((0, 0, z('belly') - 0.02)), "B_Root")
bone("B_Spine01", Vector((0, 0, z('belly') - 0.02)), Vector((0, 0, z('chest'))), "B_Hips", True)
bone("B_Spine02", Vector((0, 0, z('chest'))), Vector((0, 0, z('upchest') - 0.04)), "B_Spine01", True)
bone("B_Chest", Vector((0, 0, z('upchest') - 0.04)), Vector((0, 0.01, z('neck') - 0.03)), "B_Spine02", True)
bone("B_Neck", Vector((0, 0.01, z('neck') - 0.03)), Vector((0, 0.0, z('head') - 0.06)), "B_Chest", True)
bone("B_Head", Vector((0, 0.0, z('head') - 0.06)), Vector((0, 0, z('headtop') + 0.06)), "B_Neck", True)
for side, sfx in ((1, "L"), (-1, "R")):
    bone(f"B_Shoulder_{sfx}", Vector((0.06 * side, 0.0, z('upchest') + 0.01)), V('shoulder', side), "B_Chest")
    bone(f"B_UpperArm_{sfx}", V('shoulder', side), V('elbow', side), f"B_Shoulder_{sfx}", True)
    bone(f"B_Forearm_{sfx}", V('elbow', side), V('wrist', side), f"B_UpperArm_{sfx}", True)
    bone(f"B_Hand_{sfx}", V('wrist', side), V('palm', side), f"B_Forearm_{sfx}", True)
    fg = fingers(side)
    for k in ("F1", "F2", "F3"):
        b0, m0, t0 = fg[k]
        n = k[1]
        bone(f"B_Finger{n}A_{sfx}", b0, m0, f"B_Hand_{sfx}")
        bone(f"B_Finger{n}B_{sfx}", m0, t0 + (t0 - m0).normalized() * 0.022, f"B_Finger{n}A_{sfx}", True)
    p0, m0, t0 = fg["T"]
    bone(f"B_ThumbA_{sfx}", p0, m0, f"B_Hand_{sfx}")
    bone(f"B_ThumbB_{sfx}", m0, t0 + (t0 - m0).normalized() * 0.022, f"B_ThumbA_{sfx}", True)
for b in eb:
    b.roll = 0.0
bpy.ops.armature.select_all(action='SELECT')
bpy.ops.armature.calculate_roll(type='GLOBAL_POS_Z')
seg = {b.name: (b.head.copy(), b.tail.copy()) for b in eb}
bpy.ops.object.mode_set(mode='OBJECT')

# ---------------------------------------------------------------- poids (distance aux segments d'os)
ALLOWED = {
    'Body': ["B_Hips", "B_Spine01", "B_Spine02", "B_Chest", "B_Neck", "B_Head", "B_Shoulder_L", "B_Shoulder_R"],
}
FINGER_BONES = [f"B_{n}_{x}" for x in ("L", "R") for n in ("Finger1A", "Finger1B", "Finger2A", "Finger2B", "Finger3A", "Finger3B", "ThumbA", "ThumbB")]
for x in ("L", "R"):
    ALLOWED["Arm" + x] = [f"B_Shoulder_{x}", f"B_UpperArm_{x}", f"B_Forearm_{x}", f"B_Hand_{x}"] + [b for b in FINGER_BONES if b.endswith("_" + x)]
SKIN_BONES = {"B_Hand_L", "B_Hand_R", *FINGER_BONES}

def srgb_to_lin(c):
    # les couleurs de la palette sont des valeurs sRGB (comme dans les v001-v003)
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def seg_dist(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
    return (a + ab * t - p).length

mat = bpy.data.materials.new("M_Gorilla")
objs = {}
REPORT = {"tris": {}}
for key, me in meshes.items():
    ob = bpy.data.objects.new(me.name, me)
    scene.collection.objects.link(ob)
    ob.parent = arm
    mod = ob.modifiers.new("Armature", 'ARMATURE')
    mod.object = arm
    ob["grimclaw_part"] = key
    allowed = ALLOWED[key]
    groups = {b: ob.vertex_groups.new(name=b) for b in allowed}
    head_verts = set()
    if key == 'Body':
        rl = me.attributes.get("rigid_head")
        for poly in me.polygons:
            if rl and rl.data[poly.index].value:
                head_verts.update(poly.vertices)
    for v in me.vertices:
        if v.index in head_verts:
            groups["B_Head"].add([v.index], 1.0, 'REPLACE')
            continue
        d = sorted(((seg_dist(v.co, *seg[b]), b) for b in allowed))[:3]
        w = [(1.0 / max(di, 0.01) ** 4, b) for di, b in d]
        tot = sum(x for x, _ in w)
        for x, b in w:
            if x / tot > 0.02:
                groups[b].add([v.index], x / tot, 'REPLACE')
    # couleur par face (fourrure / peau des mains et pieds / détails)
    cattr = me.attributes.get("col")
    fcol = me.attributes.new("fcol", 'FLOAT_COLOR', 'FACE')
    ffur = me.attributes.new("ffur", 'FLOAT', 'FACE')
    fmask = me.attributes.new("fmask", 'FLOAT', 'FACE')
    femit = me.attributes.new("femit", 'FLOAT', 'FACE')
    FURNESS = {FUR: 1.0, FUR_DARK: 0.85, LIGHT: 0.4, SKIN: 0.3, EYE: 0.0, PUPIL: 0.0, RUNE: 0.0, BONE: 0.2}
    for poly in me.polygons:
        c = cattr.data[poly.index].value if cattr else FUR
        if c == FUR:
            cen = poly.center
            nb = min(allowed, key=lambda b: seg_dist(cen, *seg[b]))
            if nb in SKIN_BONES:
                c = SKIN
        rgb, m = PALETTE[c]
        fcol.data[poly.index].color = (*[srgb_to_lin(x) for x in rgb], 1.0)
        ffur.data[poly.index].value = FURNESS[c]
        fmask.data[poly.index].value = m
        femit.data[poly.index].value = EMISSIVE.get(c, 0.0)
        poly.use_smooth = False
    for a in ("col", "rigid_head"):
        if me.attributes.get(a):
            me.attributes.remove(me.attributes[a])
    me.materials.append(mat)
    objs[key] = ob
    REPORT["tris"][me.name] = sum(len(p.vertices) - 2 for p in me.polygons)
REPORT["tris_total"] = sum(REPORT["tris"].values())

# ---------------------------------------------------------------- UV dépliées + texture de fourrure cuite (1024)
import numpy as np
TEX = 1024
UV_REGIONS = {'Body': (0.0, 0.0, 0.5, 1.0), 'ArmL': (0.5, 0.5, 0.5, 0.5), 'ArmR': (0.5, 0.0, 0.5, 0.5)}
for key, ob in objs.items():
    for o in bpy.data.objects:
        o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    if not ob.data.uv_layers:
        ob.data.uv_layers.new(name="UVMap")
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.01, scale_to_bounds=True)
    bpy.ops.object.mode_set(mode='OBJECT')
    u0, v0, su, sv = UV_REGIONS[key]
    m = 0.01
    for l in ob.data.uv_layers.active.data:
        l.uv = (u0 + m + l.uv[0] * (su - 2 * m), v0 + m + l.uv[1] * (sv - 2 * m))

def new_img(name, non_color=False):
    old = bpy.data.images.get(name)
    if old:
        bpy.data.images.remove(old)
    img = bpy.data.images.new(name, TEX, TEX, alpha=False, float_buffer=False)
    if non_color:
        img.colorspace_settings.name = 'Non-Color'
    return img

if not mat.node_tree:
    mat.use_nodes = True
nt = mat.node_tree
for n in list(nt.nodes):
    nt.nodes.remove(n)
out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (900, 0)
emit = nt.nodes.new("ShaderNodeEmission"); emit.location = (650, 0)
nt.links.new(emit.outputs[0], out.inputs["Surface"])
a_col = nt.nodes.new("ShaderNodeAttribute"); a_col.attribute_name = "fcol"; a_col.location = (-900, 300)
a_fur = nt.nodes.new("ShaderNodeAttribute"); a_fur.attribute_name = "ffur"; a_fur.location = (-900, 0)
a_msk = nt.nodes.new("ShaderNodeAttribute"); a_msk.attribute_name = "fmask"; a_msk.location = (-900, -300)
tc = nt.nodes.new("ShaderNodeTexCoord"); tc.location = (-1300, -100)

def noise(scale_xyz, sc, detail, dist, loc):
    mp = nt.nodes.new("ShaderNodeMapping"); mp.location = (loc[0] - 200, loc[1])
    mp.inputs["Scale"].default_value = scale_xyz
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.location = loc
    nz.inputs["Scale"].default_value = sc
    nz.inputs["Detail"].default_value = detail
    nz.inputs["Distortion"].default_value = dist
    nt.links.new(mp.outputs[0], nz.inputs["Vector"])
    return nz

# Mèches fines étirées verticalement + touffes plus larges
fine = noise((70, 70, 9), 1.0, 6.0, 0.6, (-700, -600))
clump = noise((12, 12, 3), 1.0, 3.0, 0.3, (-700, -900))
mix_n = nt.nodes.new("ShaderNodeMix"); mix_n.data_type = 'FLOAT'; mix_n.location = (-450, -700)
mix_n.inputs["Factor"].default_value = 0.35
nt.links.new(fine.outputs["Fac"], mix_n.inputs["A"]); nt.links.new(clump.outputs["Fac"], mix_n.inputs["B"])
ramp = nt.nodes.new("ShaderNodeMapRange"); ramp.location = (-250, -700)
ramp.inputs["From Min"].default_value = 0.3; ramp.inputs["From Max"].default_value = 0.7
ramp.inputs["To Min"].default_value = 0.3; ramp.inputs["To Max"].default_value = 1.8
nt.links.new(mix_n.outputs["Result"], ramp.inputs["Value"])
# intensité = lerp(1, ramp, furness)
lerp = nt.nodes.new("ShaderNodeMix"); lerp.data_type = 'FLOAT'; lerp.location = (-50, -500)
lerp.inputs["A"].default_value = 1.0
nt.links.new(a_fur.outputs["Fac"], lerp.inputs["Factor"]); nt.links.new(ramp.outputs["Result"], lerp.inputs["B"])
mul = nt.nodes.new("ShaderNodeMix"); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.location = (200, 200)
mul.inputs["Factor"].default_value = 1.0
nt.links.new(a_col.outputs["Color"], mul.inputs["A"])
comb = nt.nodes.new("ShaderNodeCombineColor"); comb.location = (100, -300)
for i in range(3):
    nt.links.new(lerp.outputs["Result"], comb.inputs[i])
nt.links.new(comb.outputs[0], mul.inputs["B"])
bake_node = nt.nodes.new("ShaderNodeTexImage"); bake_node.location = (650, -300)
nt.nodes.active = bake_node

scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = 8
bk = scene.render.bake
bk.margin = 8
bk.use_clear = True
bk.target = 'IMAGE_TEXTURES'

def bake(kind, img, link_from=None, samples=8):
    bake_node.image = img
    nt.nodes.active = bake_node
    if link_from is not None:
        nt.links.new(link_from, emit.inputs["Color"])
    scene.cycles.samples = samples
    for o in bpy.data.objects:
        o.select_set(False)
    for ob in objs.values():
        ob.select_set(True)
    bpy.context.view_layer.objects.active = objs['Body']
    bpy.ops.object.bake(type=kind)

img_col = new_img("_bake_color")
bake('EMIT', img_col, mul.outputs["Result"])
img_ao = new_img("_bake_ao", True)
scene.world.light_settings.distance = 0.25 if scene.world else 0.25
bake('AO', img_ao, None, 48)
img_m = new_img("T_Gorilla_v007_Mask", True)
bake('EMIT', img_m, a_msk.outputs["Fac"])
a_em = nt.nodes.new("ShaderNodeAttribute"); a_em.attribute_name = "femit"; a_em.location = (-900, -500)
mul_e = nt.nodes.new("ShaderNodeMix"); mul_e.data_type = 'RGBA'; mul_e.blend_type = 'MULTIPLY'; mul_e.location = (200, -100)
mul_e.inputs["Factor"].default_value = 1.0
nt.links.new(a_col.outputs["Color"], mul_e.inputs["A"]); nt.links.new(a_em.outputs["Fac"], mul_e.inputs["B"])
img_e = new_img("T_Gorilla_v007_E")
bake('EMIT', img_e, mul_e.outputs["Result"])

col = np.empty(TEX * TEX * 4, dtype=np.float32); img_col.pixels.foreach_get(col)
ao = np.empty(TEX * TEX * 4, dtype=np.float32); img_ao.pixels.foreach_get(ao)
col = col.reshape(-1, 4); ao = ao.reshape(-1, 4)[:, :1]
col[:, :3] *= (0.5 + 0.5 * ao)
img_bc = new_img("T_Gorilla_v007_BC")
img_bc.pixels.foreach_set(col.ravel())
for img, nm in ((img_bc, "T_Gorilla_v007_BC"), (img_m, "T_Gorilla_v007_Mask"), (img_e, "T_Gorilla_v007_E")):
    path = os.path.join(TEX_DIR, nm + ".png")
    assert not os.path.exists(path), "ne jamais écraser : " + path
    img.filepath_raw = path
    img.file_format = 'PNG'
    img.save()
bpy.data.images.remove(img_col); bpy.data.images.remove(img_ao)

# matériau final (ce qui part dans le FBX)
for n in list(nt.nodes):
    nt.nodes.remove(n)
out = nt.nodes.new("ShaderNodeOutputMaterial"); out.location = (300, 0)
bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.location = (0, 0)
nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img_bc; tex.location = (-400, 200)
nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
bsdf.inputs["Roughness"].default_value = 0.8
texm = nt.nodes.new("ShaderNodeTexImage"); texm.image = img_m; texm.location = (-400, -150)
texm.label = "Masque couleur joueur (Unity)"
texe = nt.nodes.new("ShaderNodeTexImage"); texe.image = img_e; texe.location = (-400, -450)
nt.links.new(texe.outputs["Color"], bsdf.inputs["Emission Color"])
bsdf.inputs["Emission Strength"].default_value = 1.6
scene.render.engine = 'BLENDER_EEVEE'
for ob in objs.values():
    for a in ("fcol", "ffur", "fmask", "femit"):
        if ob.data.attributes.get(a):
            ob.data.attributes.remove(ob.data.attributes[a])

# ---------------------------------------------------------------- points d'attache
def attach(name, bone_name, loc, size=0.06):
    e = bpy.data.objects.new(name, None)
    e.empty_display_type = 'ARROWS'
    e.empty_display_size = size
    scene.collection.objects.link(e)
    e.parent = arm
    e.parent_type = 'BONE'
    e.parent_bone = bone_name
    bpy.context.view_layer.update()
    e.matrix_world = Matrix.Translation(loc)
    return e

hz = J['head'][2]
bm2 = bmesh.new(); bm2.from_mesh(objs['Body'].data); bvh2 = BVHTree.FromBMesh(bm2)
top = bvh2.ray_cast(Vector((0, J['head'][1], 3)), Vector((0, 0, -1)))[0]
front = bvh2.ray_cast(Vector((0, -2, hz + 0.005)), Vector((0, 1, 0)))[0]
# rayon décalé pour éviter la crête de poils, puis recentré : le sac se pose sur le dos, pas sur une pointe
back = bvh2.ray_cast(Vector((0.1, 2, J['upchest'][2] - 0.04)), Vector((0, -1, 0)))[0]
back = Vector((0.0, back.y, back.z))
bm2.free()
attach("Head", "B_Head", top)
attach("Face", "B_Head", front)
attach("Back", "B_Chest", back)
attach("LeftWrist", "B_Hand_L", P('wrist', 1))
attach("RightWrist", "B_Hand_R", P('wrist', -1))
attach("ToolGrip", "B_Hand_R", (P('palm', -1) + Vector((0, 0, -0.045))))

# ---------------------------------------------------------------- mesures
bpy.context.view_layer.update()
allv = [ob.matrix_world @ v.co for ob in objs.values() for v in ob.data.vertices]
REPORT["height"] = round(max(v.z for v in allv), 3)
REPORT["zmin"] = round(min(v.z for v in allv), 3)
REPORT["width_apose"] = round(max(v.x for v in allv) - min(v.x for v in allv), 3)
L = lambda a, b: (P(a) - P(b)).length
arm_len = L('shoulder', 'elbow') + L('elbow', 'wrist') + L('wrist', 'palm') + (fingers(1)["F2"][2] - P('palm')).length + 0.023
REPORT["span_tpose_est"] = round(2 * (J['shoulder'][0] + arm_len), 3)
REPORT["bones"] = len(arm_data.bones)
REPORT["attach"] = {e.name: [round(c, 3) for c in e.matrix_world.translation] for e in bpy.data.objects if e.type == 'EMPTY'}
