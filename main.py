from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ============================================================
# PROJECT-R : CHARACTER CANON (LOCKED VISUAL BIBLE)
# ============================================================

def get_character_canon(text):
    t = text.lower()
    out = []

    if ("ramana" in t) or ("రమణ" in text):
        out.append(
            "CHARACTER-LOCK-RAMANA: Indian male, full beard and moustache, red tilak on forehead, "
            "intense eyes, clean calm presence (no villain framing), dark shirt, "
            "real skin texture, cinematic rim light"
        )

    if ("shivathmika" in t) or ("శివాత్మిక" in text):
        out.append(
            "CHARACTER-LOCK-SHIVATHMIKA: Indian female, expressive calm intelligent eyes, "
            "traditional attire in orange/earth tones, small bindi only between eyebrows, "
            "minimal small stud earrings, no heavy makeup, soft dust-lit lighting"
        )

    if ("raghu" in t) or ("raghuram" in t) or ("రఘు" in text):
        out.append(
            "CHARACTER-LOCK-RAGHU: Indian male, clean shave with sharp moustache, "
            "corporate field-leader look, focused eyes, neutral heroic lighting"
        )

    if ("vishwa" in t) or ("విశ్వ" in text):
        out.append(
            "CHARACTER-LOCK-VISHWA: Indian male, youthful professional look, light moustache/goatee, "
            "white shirt with tie, geo-spatial tablet in hand, soft screen light"
        )

    return out


# ============================================================
# ADVANCED LENS ENGINE (Rajamouli scale)
# ============================================================

def get_rajamouli_lens_profile(shot_type):

    lenses = {
        "epic_wide": {
            "camera": "ARRI Alexa 65 / IMAX MSM 9802",
            "lens": "Hasselblad Prime 28mm",
            "effect": "no distortion, full background coverage, deep focus falloff, hero larger-than-life"
        },
        "heroic_closeup": {
            "camera": "ARRI Alexa LF",
            "lens": "Panavision C-Series Anamorphic 50mm",
            "effect": "oval bokeh highlights, horizontal flares, shallow depth of field, soft ear falloff"
        },
        "intense_action": {
            "camera": "RED Komodo handheld",
            "lens": "Canon K-35 Vintage Zoom",
            "effect": "organic shake feel, flare streaks, motion blur (180° shutter), vintage contrast"
        }
    }

    s = shot_type.lower()

    if "epic" in s or "wide" in s:
        return lenses["epic_wide"]
    elif "action" in s:
        return lenses["intense_action"]
    else:
        return lenses["heroic_closeup"]


# ============================================================
# 360° FACE-LOCK MESH (Ramana only)
# ============================================================

def generate_face_consistency_token(character_name, camera_angle):

    if character_name.lower() != "ramana":
        return ""

    base = (
        "face_anchor(jaw_width_ratio_locked, nose_bridge_curve_locked, "
        "eye_spacing_locked, brow_slope_locked, beard_geometry_locked)"
    )

    angle_rules = {
    "front": "symmetry_lock, direct_eye_axis, neutral_projection",

    "side": "jaw_edge_definition, nose_profile_lock, ear_alignment_lock, strict_profile_projection, camera_parallel_to_face_plane",

    "low_angle": "dominant_chin_projection, nostril_shadow_physics, power_face_geometry",

    "top_angle": "forehead_plane_lock, brow_shadow_geometry, socket_depth_lock"
    }

    selected = "front"

    for k in angle_rules:
        if k in camera_angle:
            selected = k

    return (
        f"FACE-LOCK-MESH(Ramana): {base}, "
        f"ANGLE_PHYSICS({selected}): {angle_rules[selected]}"
    )


# ============================================================
# CAVE + GLOBAL ILLUMINATION
# ============================================================

def calculate_cave_atmosphere(is_wet=True, has_light_source=True):

    tokens = []

    if is_wet:
        tokens.append("wet basalt rock, high specular response, water streaks on walls")

    if has_light_source:
        tokens.extend([
            "ray-traced global illumination",
            "volumetric fog with visible light shafts",
            "dust and moisture particles inside light cones",
            "caustic reflections from water dancing on cave ceiling",
            "indirect bounce lighting only (no flat fill)"
        ])

    return ", ".join(tokens)


# ============================================================
# ENVIRONMENT DETECTOR
# ============================================================

def detect_environment(scene):

    t = scene.lower()
    env = []

    if any(x in t for x in ["water", "underwater", "sea", "ocean", "నీరు", "సముద్ర"]):
        env.extend([
            "underwater refraction physics",
            "floating plankton and micro debris",
            "distance based contrast loss (blue-green dominance)",
            "soft backscatter haze"
        ])

    if any(x in t for x in ["cave", "గుహ", "rock", "bridge", "wall"]):
        env.extend([
            "irregular cave geometry",
            "wet stone surfaces with moss in crevices",
            "deep negative space pockets"
        ])

    if any(x in t for x in ["ravana", "lanka", "project-r"]):
        env.append(
            "ravana-era straight mechanical stone bridge, mossy and fully wet surface, rotating stone wheel supports"
        )

    return env


# ============================================================
# MASTER COMPILER
# ============================================================

@app.route("/compile_master_shot", methods=["POST"])
def compile_master_shot():

    data = request.get_json(force=True)

    scene = data.get("scene", "")
    shot_type = data.get("shot_type", "heroic_closeup")

    lens_data = get_rajamouli_lens_profile(shot_type)
    character_tokens = get_character_canon(scene)

    face_lock = ""

    s = scene.lower()

    if "ramana" in s or "రమణ" in scene:

        angle = "front"

        if "side" in s:
            angle = "side"
        elif "low" in s:
            angle = "low_angle"
        elif "top" in s:
            angle = "top_angle"

        face_lock = generate_face_consistency_token("ramana", angle)

    cave_atmosphere = calculate_cave_atmosphere(True, True)
    env_tokens = detect_environment(scene)

    final_prompt_parts = [
        f"SCENE: {scene}",
        f"SHOT GLASS: {lens_data['camera']} with {lens_data['lens']}",
        f"OPTICAL PHYSICS: {lens_data['effect']}"
    ]

    if character_tokens:
        final_prompt_parts.append("CHARACTERS: " + ", ".join(character_tokens))

    if face_lock:
        final_prompt_parts.append(face_lock)

    if env_tokens:
        final_prompt_parts.append("ENVIRONMENT: " + ", ".join(env_tokens))

    final_prompt_parts.append("CAVE LIGHTING: " + cave_atmosphere)

    final_prompt_parts.append(
        "COLOR SCIENCE: cinematic teal-orange separation, HDR highlight protection, "
        "filmic contrast curve, shadow detail preserved, aspect ratio 2.39:1"
    )

    negative_prompt = (
        "cartoon, anime, 3d render look, plastic skin, instagram filter, "
        "beautified face, low quality, blur, distortion"
    )

    return jsonify({
        "status": "success",
        "lens_profile": lens_data,
        "face_lock": face_lock,
        "final_prompt": ", ".join(final_prompt_parts),
        "negative_prompt": negative_prompt
    })


@app.route("/", methods=["GET"])
def home():
    return "CineGrammar AI – Project-R Cinematic Brain running."


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)