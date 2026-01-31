import bpy

class ValidationError(Exception):
    pass

def require_object(name):
    if name not in bpy.data.objects:
        raise ValidationError(f"Missing required object: {name}")

def validate_scene():
    require_object("Stage_Start")
    require_object("Stage_Goal")
