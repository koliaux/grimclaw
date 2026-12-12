"""Rendus de vérification du gorille (face, trois-quarts...). Variables attendues : OUT_DIR, VIEWS (liste de noms)."""
import bpy, math, os
from mathutils import Vector, Euler

scene = bpy.context.scene
OUT_DIR = globals().get("OUT_DIR", r"C:/Users/leopr/GRIMCLAW/Blender/Characters/Renders")
VIEWS = globals().get("VIEWS", ["front", "threequarter"])
SUFFIX = globals().get("SUFFIX", "")
NAME = globals().get("NAME", "SK_Gorilla_v001")
TARGET_Z = globals().get("TARGET_Z", 0.70)
os.makedirs(OUT_DIR, exist_ok=True)

def ensure(name, kind):
    ob = bpy.data.objects.get(name)
    if ob:
        return ob
    data = bpy.data.cameras.new(name) if kind == 'CAMERA' else bpy.data.lights.new(name, kind)
    ob = bpy.data.objects.new(name, data)
    scene.collection.objects.link(ob)
    return ob

cam = ensure("_RenderCam", 'CAMERA')
cam.data.lens = 50
key = ensure("_Key", 'AREA'); key.data.energy = 300; key.data.size = 2
key.location = (1.5, -2.0, 2.5); key.rotation_euler = Euler((math.radians(50), 0, math.radians(35)))
rim = ensure("_Rim", 'AREA'); rim.data.energy = 200; rim.data.size = 2; rim.data.color = (0.75, 0.6, 1.0)
rim.location = (-1.5, 2.0, 2.0); rim.rotation_euler = Euler((math.radians(-55), 0, math.radians(-145)))
fill = ensure("_Fill", 'AREA'); fill.data.energy = 120; fill.data.size = 3; fill.data.color = (1.0, 0.8, 0.6)
fill.location = (-2.0, -1.5, 1.0); fill.rotation_euler = Euler((math.radians(75), 0, math.radians(-50)))
for o in (cam, key, rim, fill):
    o.hide_select = True

world = scene.world or bpy.data.worlds.new("World")
scene.world = world
if world.node_tree:
    bg = next((n for n in world.node_tree.nodes if n.type == 'BACKGROUND'), None)
    if bg:
        bg.inputs[0].default_value = (0.05, 0.045, 0.06, 1)
        bg.inputs[1].default_value = 1.0
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 900
scene.render.resolution_y = 1100
scene.render.film_transparent = False
scene.render.image_settings.file_format = 'PNG'
scene.camera = cam

TARGET = Vector((0, 0, TARGET_Z))
ANG = {"front": 0, "threequarter": 35, "side": 90, "back": 180}
written = []
for v in VIEWS:
    a = math.radians(ANG[v])
    d = 3.3
    cam.location = TARGET + Vector((math.sin(a) * d, -math.cos(a) * d, 0.35))
    direction = TARGET - cam.location
    cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    path = os.path.join(OUT_DIR, f"{NAME}_{v}{SUFFIX}.png")
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    written.append(path)
RESULT = written
