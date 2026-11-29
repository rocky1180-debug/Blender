"""Generate an editable desk lamp in a fresh Blender background session."""
from pathlib import Path

import bpy
from mathutils import Vector

SHADE_RADIUS = 0.48
SHADE_HEIGHT = 0.40
OUTPUT = Path(__file__).resolve().parent / "desk_lamp.blend"


def material(name, color, metallic):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = mat.diffuse_color
    shader.inputs["Metallic"].default_value = metallic
    return mat


def finish(name, mat, bevel):
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(mat)
    edge = obj.modifiers.new("Rounded edges", "BEVEL")
    edge.width = bevel
    edge.segments = 3
    obj.modifiers.new("Surface normals", "WEIGHTED_NORMAL")
    return obj


def rod(name, start, end, radius, mat):
    a, b = Vector(start), Vector(end)
    axis = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius,
                                        depth=axis.length, location=(a + b) / 2)
    obj = finish(name, mat, 0.015)
    obj.rotation_euler = axis.to_track_quat("Z", "Y").to_euler()


if not bpy.app.background:
    raise RuntimeError("Use the background command in README.md.")
if OUTPUT.exists():
    raise FileExistsError(f"Move or rename {OUTPUT.name} before rebuilding.")
bpy.ops.wm.read_factory_settings(use_empty=True)
green = material("Forest enamel", (0.035, 0.21, 0.14), 0.35)
brass = material("Satin brass", (0.55, 0.32, 0.10), 0.75)
rod("Weighted base", (0, 0, 0), (0, 0, 0.12), 0.46, green)
rod("Upright", (0, 0, 0.10), (0, 0, 1.50), 0.045, brass)
rod("Cantilever", (0, 0, 1.49), (0.65, 0, 1.72), 0.04, brass)
bpy.ops.mesh.primitive_cone_add(vertices=96, radius1=SHADE_RADIUS, radius2=0.09,
                                depth=SHADE_HEIGHT, end_fill_type="NOTHING",
                                location=(0.65, 0, 1.72 - SHADE_HEIGHT / 2))
shell = bpy.context.object.modifiers.new("Enamel shell", "SOLIDIFY")
shell.thickness = 0.012
finish("Open shade", green, 0.005)
bpy.ops.object.light_add(type="POINT", location=(0.65, 0, 1.72 - SHADE_HEIGHT * 0.7))
bulb = bpy.context.object
bulb.name = "Warm bulb"
bulb.data.energy = 45
bulb.data.color = (1.0, 0.82, 0.60)
bulb.data.shadow_soft_size = 0.06
bpy.ops.wm.save_as_mainfile(filepath=str(OUTPUT))
