bl_info = {
    "name": "Mesh Color Applier",
    "author": "Samudith",
    "version": (1, 2),
    "blender": (3, 0, 0),
    "location": "View3D > Sidebar > Color Tools",
    "description": "Apply one of 5 preset colors to selected meshes",
    "category": "Object",
}

import bpy

# --------------------------------------------------
# Color presets (Dark → Light) — HEX (source of truth)
# --------------------------------------------------
COLOR_PRESETS = {
    "DARK_1": "#283D59",
    "DARK_2": "#6D8BA6",
    "MID":    "#CEE1F2",
    "LIGHT_1":"#E1EFFB",
    "LIGHT_2":"#F6FCFC",
}

# --------------------------------------------------
# Utility functions
# --------------------------------------------------
def srgb_to_linear(c):
    """Convert sRGB float (0-1) to Linear RGB"""
    if c <= 0.04045:
        return c / 12.92
    else:
        return ((c + 0.055) / 1.055) ** 2.4

def hex_to_linear_rgba(hex_color):
    hex_color = hex_color.lstrip("#")
    r = int(hex_color[0:2], 16) / 255.0
    g = int(hex_color[2:4], 16) / 255.0
    b = int(hex_color[4:6], 16) / 255.0

    return (
        srgb_to_linear(r),
        srgb_to_linear(g),
        srgb_to_linear(b),
        1.0
    )

def get_or_create_bsdf(mat):
    """Ensure the material has a Principled BSDF node and return it"""
    nodes = mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")

    if not bsdf:
        bsdf = nodes.new(type="ShaderNodeBsdfPrincipled")
        bsdf.location = (0, 0)

        output = nodes.get("Material Output")
        if not output:
            output = nodes.new(type="ShaderNodeOutputMaterial")
            output.location = (300, 0)

        mat.node_tree.links.new(bsdf.outputs["BSDF"], output.inputs["Surface"])

    return bsdf

def apply_color_material(obj, hex_color, name):
    """Apply the given HEX color to the object, creating or updating the material"""
    mat = bpy.data.materials.get(name)
    if not mat:
        mat = bpy.data.materials.new(name=name)
        mat.use_nodes = True

    bsdf = get_or_create_bsdf(mat)
    bsdf.inputs["Base Color"].default_value = hex_to_linear_rgba(hex_color)
    bsdf.inputs["Roughness"].default_value = 0.45

    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)

# --------------------------------------------------
# Operator
# --------------------------------------------------
class OBJECT_OT_apply_preset_color(bpy.types.Operator):
    bl_idname = "object.apply_preset_color"
    bl_label = "Apply Preset Color"

    color_key: bpy.props.StringProperty()

    def execute(self, context):
        for obj in context.selected_objects:
            if obj.type == 'MESH':
                apply_color_material(
                    obj,
                    COLOR_PRESETS[self.color_key],
                    self.color_key
                )
        return {'FINISHED'}

# --------------------------------------------------
# UI Panel
# --------------------------------------------------
class VIEW3D_PT_color_tools(bpy.types.Panel):
    bl_label = "Color Tools"
    bl_idname = "VIEW3D_PT_color_tools"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Color Tools'

    def draw(self, context):
        layout = self.layout
        col = layout.column(align=True)

        col.label(text="Dark → Light")
        for key, hex_color in COLOR_PRESETS.items():
            op = col.operator(
                "object.apply_preset_color",
                text=f"{key.replace('_',' ')}  {hex_color}"
            )
            op.color_key = key

# --------------------------------------------------
# Register
# --------------------------------------------------
classes = (
    OBJECT_OT_apply_preset_color,
    VIEW3D_PT_color_tools,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

if __name__ == "__main__":
    register()
