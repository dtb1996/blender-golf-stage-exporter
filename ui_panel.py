import bpy

class GOLFSTAGE_PT_panel(bpy.types.Panel):
    bl_label = "Golf Stage Exporter"
    bl_idname = "GOLFSTAGE_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'Golf Stage'

    def draw(self, context):
        layout = self.layout
        scene = context.scene

        layout.prop(scene, "golf_stage_name")
        layout.prop(scene, "golf_stage_author")
        layout.prop(scene, "golf_stage_difficulty")

        layout.separator()
        layout.operator("golfstage.export", icon="EXPORT")
