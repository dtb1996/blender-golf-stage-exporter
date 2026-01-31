bl_info = {
    "name": "Mini Golf Stage Exporter",
    "author": "Rolling Pixels",
    "version": (0, 1, 0),
    "blender": (4, 0, 0),
    "location": "View3D > Sidebar > Golf Stage",
    "description": "Export mini golf stages for UE5",
    "category": "Import-Export",
}

import bpy

from .export_operator import GOLFSTAGE_OT_export
from .ui_panel import GOLFSTAGE_PT_panel

classes = (
    GOLFSTAGE_OT_export,
    GOLFSTAGE_PT_panel,
)

def register():
    bpy.types.Scene.golf_stage_name = bpy.props.StringProperty(
        name="Stage Name",
        default="My Golf Stage"
    )

    bpy.types.Scene.golf_stage_author = bpy.props.StringProperty(
        name="Author",
        default=""
    )

    bpy.types.Scene.golf_stage_difficulty = bpy.props.EnumProperty(
        name="Difficulty",
        items=[
            ("easy", "Easy", ""),
            ("medium", "Medium", ""),
            ("hard", "Hard", ""),
        ],
        default="medium"
    )

    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    del bpy.types.Scene.golf_stage_name
    del bpy.types.Scene.golf_stage_author
    del bpy.types.Scene.golf_stage_difficulty
    
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
    

