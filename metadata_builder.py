import bpy
import json
import uuid
import math
from datetime import datetime

def vec3(v):
    return [float(v.x), float(v.y), float(v.z)]

def blender_to_unreal_vec(v):
    return [
        v.x * 100.0,
        v.y * 100.0,
        v.z * 100.0
    ]

def euler_deg_unreal(e):
    # Unreal: Pitch (X), Yaw (Z), Roll (Y)
    return [
        math.degrees(e.x),  # Pitch
        math.degrees(e.z),  # Yaw
        math.degrees(e.y),  # Roll
    ]

def extract_transform(obj):
    mw = obj.matrix_world
    return {
        "position": blender_to_unreal_vec(mw.translation),
        "rotation": euler_deg_unreal(mw.to_euler())
    }

def build_metadata(scene):
    start = bpy.data.objects["Stage_Start"]
    goal = bpy.data.objects["Stage_Goal"]

    return {
        "schema_version": 1,
        "stage": {
            "id": str(uuid.uuid4()),
            "name": scene.golf_stage_name,
            "author": scene.golf_stage_author,
            "difficulty": scene.golf_stage_difficulty,
            "tags": []
        },
        "geometry": {
            "format": "gltf",
            "file": "stage_mesh.glb",
            "scale": 1.0,
            "up_axis": "Z"
        },
        "start": extract_transform(start),
        "goal": {
            **extract_transform(goal),
            "radius": 30.0
        },
        "versioning": {
            "created_with": bpy.app.version_string,
            "exporter_version": "0.1.0",
            "created_at": datetime.utcnow().isoformat() + "Z"
        }
    }
