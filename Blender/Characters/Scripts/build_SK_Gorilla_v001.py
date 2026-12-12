"""GRIMCLAW — Palier B1 : gorille stylisé et rig découpable (v001).

Construit dans la scène Blender courante (la vide d'abord) :
  - 5 meshes skinnés fermés : SK_Gorilla_Body, _ArmL, _ArmR, _LegL, _LegR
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
FUR, SKIN, EYE, PUPIL, FUR_DARK = 0, 1, 2, 3, 4
PALETTE = {
    FUR:      ((0.13, 0.125, 0.14), 1.0),   # (couleur, masque couleur joueur)
    SKIN:     ((0.20, 0.155, 0.135), 0.0),
    EYE:      ((0.95, 0.72, 0.22), 0.0),
    PUPIL:    ((0.015, 0.012, 0.012), 0.0),
    FUR_DARK: ((0.06, 0.058, 0.065), 0.6),
}
GRID = 4

def swatch_center(idx):
    ix, iy = idx % GRID, idx // GRID
    return ((ix + 0.5) / GRID, 1.0 - (iy + 0.5) / GRID)

# ---------------------------------------------------------------- squelette de base (côté gauche = +X)
J = {
    'pelvis': (0, 0, 0.60), 'belly': (0, 0, 0.76), 'chest': (0, 0, 0.93),
    'upchest': (0, 0.01, 1.04), 'neck': (0, 0.02, 1.13), 'head': (0, -0.01, 1.27),
    'headtop': (0, 0.025, 1.435),
    'shoulder': (0.27, 0, 1.04), 'elbow': (0.53, 0.01, 0.89), 'fore': (0.645, 0, 0.825),
    'wrist': (0.764, 0, 0.755), 'palm': (0.82, -0.01, 0.72), 'tip': (0.885, -0.02, 0.675),
    'thumb': (0.80, -0.085, 0.73),
    'hip': (0.12, 0, 0.55), 'knee': (0.15, -0.02, 0.31), 'ankle': (0.16, 0, 0.09),
    'toe': (0.17, -0.11, 0.05),
}

def P(name, side=1):
    x, y, z = J[name]
    return Vector((x * side, y, z))

def skin_mesh(name, verts, edges, radii):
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
    dg = bpy.context.evaluated_depsgraph_get()
    res = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    res.name = name
    bpy.data.objects.remove(ob, do_unlink=True)
    bpy.data.meshes.remove(me)
    return res

def body_src():
    names = ['pelvis', 'belly', 'chest', 'upchest', 'neck', 'head', 'headtop']
    v = [P(n) for n in names] + [P('shoulder', 1), P('shoulder', -1), P('hip', 1), P('hip', -1)]
    r = [(0.19, 0.16), (0.24, 0.20), (0.29, 0.23), (0.25, 0.20), (0.13, 0.12),
         (0.17, 0.16), (0.10, 0.10), 0.13, 0.13, 0.12, 0.12]
    e = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (3, 7), (3, 8), (0, 9), (0, 10)]
    return skin_mesh("SK_Gorilla_Body", v, e, r)

def arm_src(side, nm):
    names = ['shoulder', 'elbow', 'fore', 'wrist', 'palm', 'tip', 'thumb']
    v = [P(n, side) for n in names]
    r = [0.11, 0.085, 0.12, 0.075, (0.095, 0.065), 0.065, 0.036]
    e = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (4, 6)]
    return skin_mesh(nm, v, e, r)

def leg_src(side, nm):
    names = ['hip', 'knee', 'ankle', 'toe']
    v = [P(n, side) for n in names]
    r = [0.115, 0.09, 0.07, 0.06]
    e = [(0, 1), (1, 2), (2, 3)]
    return skin_mesh(nm, v, e, r)

meshes = {
    'Body': body_src(),
    'ArmL': arm_src(1, "SK_Gorilla_ArmL"), 'ArmR': arm_src(-1, "SK_Gorilla_ArmR"),
    'LegL': leg_src(1, "SK_Gorilla_LegL"), 'LegR': leg_src(-1, "SK_Gorilla_LegR"),
}

# Poser les pieds au sol (z min = 0) : décalage appliqué à tout (meshes + joints).
zmin = min(v.co.z for me in meshes.values() for v in me.vertices)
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

def add_shell(center, scale, colour, head=False, seg=(10, 6)):
    before = set(bm.faces)
    M = Matrix.Translation(center) @ Matrix.Diagonal((*scale, 1.0))
    bmesh.ops.create_uvsphere(bm, u_segments=seg[0], v_segments=seg[1], radius=1.0, matrix=M)
    for f in set(bm.faces) - before:
        f[col] = colour
        f[rigid] = 1 if head else 0
        f.smooth = True

hz = J['head'][2]
s = surface(0, hz - 0.05); add_shell(s + Vector((0, 0.03, 0)), (0.085, 0.065, 0.06), SKIN, True, (12, 7))   # museau
s = surface(0, hz + 0.045); add_shell(s + Vector((0, 0.02, 0)), (0.12, 0.045, 0.03), FUR_DARK, True)      # arcade
for side in (1, -1):
    s = surface(0.05 * side, hz + 0.005)
    c = s + Vector((0, 0.009, 0))
    add_shell(c, (0.024, 0.024, 0.024), EYE, True, (8, 6))                                            # œil
    add_shell(c + Vector((0, -0.019, 0)), (0.011, 0.007, 0.011), PUPIL, True, (6, 4))                 # pupille
    s = surface(0, hz, side); add_shell(s + Vector((-0.01 * side, 0, 0)), (0.02, 0.032, 0.04), SKIN, True, (8, 5))  # oreille
s = surface(0, J['chest'][2] - 0.01); add_shell(s + Vector((0, 0.035, 0)), (0.19, 0.05, 0.16), SKIN, False, (12, 7))  # plastron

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
    bone(f"B_Fingers_{sfx}", V('palm', side), V('tip', side) + (V('tip', side) - V('palm', side)) * 0.6, f"B_Hand_{sfx}", True)
    bone(f"B_Thumb_{sfx}", V('palm', side), V('thumb', side) + (V('thumb', side) - V('palm', side)) * 0.4, f"B_Hand_{sfx}")
    bone(f"B_Thigh_{sfx}", V('hip', side), V('knee', side), "B_Hips")
    bone(f"B_Shin_{sfx}", V('knee', side), V('ankle', side), f"B_Thigh_{sfx}", True)
    bone(f"B_Foot_{sfx}", V('ankle', side), V('toe', side) + Vector((0, -0.04, 0)), f"B_Shin_{sfx}", True)
for b in eb:
    b.roll = 0.0
bpy.ops.armature.select_all(action='SELECT')
bpy.ops.armature.calculate_roll(type='GLOBAL_POS_Z')
seg = {b.name: (b.head.copy(), b.tail.copy()) for b in eb}
bpy.ops.object.mode_set(mode='OBJECT')

# ---------------------------------------------------------------- poids (distance aux segments d'os)
ALLOWED = {
    'Body': ["B_Hips", "B_Spine01", "B_Spine02", "B_Chest", "B_Neck", "B_Head", "B_Shoulder_L", "B_Shoulder_R"],
    'ArmL': ["B_Shoulder_L", "B_UpperArm_L", "B_Forearm_L", "B_Hand_L", "B_Fingers_L", "B_Thumb_L"],
    'ArmR': ["B_Shoulder_R", "B_UpperArm_R", "B_Forearm_R", "B_Hand_R", "B_Fingers_R", "B_Thumb_R"],
    'LegL': ["B_Hips", "B_Thigh_L", "B_Shin_L", "B_Foot_L"],
    'LegR': ["B_Hips", "B_Thigh_R", "B_Shin_R", "B_Foot_R"],
}
SKIN_BONES = {"B_Hand_L", "B_Fingers_L", "B_Thumb_L", "B_Hand_R", "B_Fingers_R", "B_Thumb_R", "B_Foot_L", "B_Foot_R"}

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
    uv = me.uv_layers.new(name="UVMap")
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    dsp = 0.02 / GRID
    for poly in me.polygons:
        c = cattr.data[poly.index].value if cattr else FUR
        if c == FUR:
            cen = poly.center
            nb = min(allowed, key=lambda b: seg_dist(cen, *seg[b]))
            if nb in SKIN_BONES:
                c = SKIN
        cu, cv = swatch_center(c)
        for k, li in enumerate(poly.loop_indices):
            dx, dy = corners[k % 4]
            uv.data[li].uv = (cu + dx * dsp, cv + dy * dsp)
        poly.use_smooth = True
    for a in ("col", "rigid_head"):
        if me.attributes.get(a):
            me.attributes.remove(me.attributes[a])
    me.materials.append(mat)
    objs[key] = ob
    REPORT["tris"][me.name] = sum(len(p.vertices) - 2 for p in me.polygons)
REPORT["tris_total"] = sum(REPORT["tris"].values())

# ---------------------------------------------------------------- textures palette + matériau
def make_image(name, fn):
    img = bpy.data.images.new(name, 256, 256, alpha=False)
    px = [0.0] * (256 * 256 * 4)
    for y in range(256):
        for x in range(256):
            idx = (3 - y // 64) * GRID + x // 64
            r, g, b = fn(idx)
            o = (y * 256 + x) * 4
            px[o:o + 4] = (r, g, b, 1.0)
    img.pixels = px
    path = os.path.join(TEX_DIR, name + ".png")
    img.filepath_raw = path
    img.file_format = 'PNG'
    img.save()
    return img

def bc(idx):
    return PALETTE.get(idx, ((0.5, 0.5, 0.5), 0))[0]

def mask(idx):
    m = PALETTE.get(idx, ((0, 0, 0), 0.0))[1]
    return (m, m, m)

img_bc = make_image("T_Gorilla_BC", bc)
img_mask = make_image("T_Gorilla_Mask", mask)
img_mask.colorspace_settings.name = 'Non-Color'
if not mat.node_tree:
    mat.use_nodes = True
nt = mat.node_tree
bsdf = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
if bsdf is None:
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    out = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'), None) or nt.nodes.new("ShaderNodeOutputMaterial")
    out.location = (300, 0)
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
tex = nt.nodes.new("ShaderNodeTexImage")
tex.image = img_bc
tex.interpolation = 'Closest'
tex.location = (-400, 200)
nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
bsdf.inputs["Roughness"].default_value = 0.85
texm = nt.nodes.new("ShaderNodeTexImage")
texm.image = img_mask
texm.location = (-400, -100)
texm.label = "Masque couleur joueur (Unity)"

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
top = bvh2.ray_cast(Vector((0, 0, 3)), Vector((0, 0, -1)))[0]
front = bvh2.ray_cast(Vector((0, -2, hz + 0.005)), Vector((0, 1, 0)))[0]
back = bvh2.ray_cast(Vector((0, 2, J['upchest'][2] - 0.04)), Vector((0, -1, 0)))[0]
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
arm_len = L('shoulder', 'elbow') + L('elbow', 'wrist') + L('wrist', 'palm') + L('palm', 'tip') + 0.055
REPORT["span_tpose_est"] = round(2 * (J['shoulder'][0] + arm_len), 3)
REPORT["bones"] = len(arm_data.bones)
REPORT["attach"] = {e.name: [round(c, 3) for c in e.matrix_world.translation] for e in bpy.data.objects if e.type == 'EMPTY'}
