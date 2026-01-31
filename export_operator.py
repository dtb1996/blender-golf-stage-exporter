import bpy
import os
import json

from .validation import validate_scene, ValidationError
from .metadata_builder import build_metadata

class GOLFSTAGE_OT_export(bpy.types.Operator):
    bl_idname = "golfstage.export"
    bl_label = "Export Golf Stage"

    filepath: bpy.props.StringProperty(
        subtype="DIR_PATH"
    )

    def invoke(self, context, event):
        context.window_manager.fileselect_add(self)
        return {'RUNNING_MODAL'}

    def execute(self, context):
        try:
            validate_scene()
        except ValidationError as e:
            self.report({'ERROR'}, str(e))
            return {'CANCELLED'}

        export_dir = bpy.path.abspath(self.filepath)

        if not export_dir:
            self.report({'ERROR'}, "No export directory selected")
            return {'CANCELLED'}

        os.makedirs(export_dir, exist_ok=True)

        glb_path = os.path.join(export_dir, "stage_mesh.glb")
        json_path = os.path.join(export_dir, "stage_metadata.json")

        bpy.ops.export_scene.gltf(
            filepath=glb_path,
            export_format='GLB',
            use_selection=False,
            export_apply=True,
            export_yup=False
        )

        metadata = build_metadata(context.scene)

        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=2)

        self.report({'INFO'}, "Stage exported successfully")
        return {'FINISHED'}
