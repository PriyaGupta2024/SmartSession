
import cv2
import mediapipe as mp
import numpy as np
import math

mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(refine_landmarks=True)

def dist(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)


# --- session memory ---
baseline_samples = []
BASE_READY = False
BASE_BROW = 0
BASE_MOUTH = 0
BASE_TILT = 0

LOOK_AWAY_TIMER = 0


def analyze(frame):
    global BASE_READY, BASE_BROW, BASE_MOUTH, BASE_TILT, LOOK_AWAY_TIMER

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb)

    # proctor check
    if not result.multi_face_landmarks:
        return {"status": "ALERT", "level": 3, "reason": "face not visible"}

    if len(result.multi_face_landmarks) > 1:
        return {"status": "ALERT", "level": 3, "reason": "multiple faces detected"}

    face = result.multi_face_landmarks[0].landmark

    # feature extraction
    brow = (dist(face[70], face[63]) + dist(face[300], face[293])) / 2
    mouth = dist(face[13], face[14])
    tilt = abs(face[33].y - face[263].y)
    eye_center = (face[33].x + face[263].x) / 2

    # baseline learning
    if not BASE_READY:
        baseline_samples.append((brow, mouth, tilt))
        if len(baseline_samples) > 120:
            BASE_BROW = sum(x[0] for x in baseline_samples) / len(baseline_samples)
            BASE_MOUTH = sum(x[1] for x in baseline_samples) / len(baseline_samples)
            BASE_TILT = sum(x[2] for x in baseline_samples) / len(baseline_samples)
            BASE_READY = True
        return {"status": "FOCUSED", "level": 1, "reason": "learning baseline"}

    # gaze / cheating
    if eye_center < 0.35 or eye_center > 0.65:
        LOOK_AWAY_TIMER += 1
        if LOOK_AWAY_TIMER > 100:
            return {"status": "ALERT", "level": 3, "reason": "looking away too long"}
    else:
        LOOK_AWAY_TIMER = 0

    # confusion logic
    brow_low  = brow < BASE_BROW * 0.85   # instead of 0.75
    mouth_flat = mouth < BASE_MOUTH * 0.85 # instead of 0.70
    head_tilted = tilt > BASE_TILT * 1.4   # instead of 1.8


    if brow_low and mouth_flat and head_tilted:
        return {"status": "CONFUSED", "level": 2, "reason": "brow compression + head tilt + flat lips"}

    # happy/focused
    if mouth > BASE_MOUTH * 1.2:
        return {"status": "HAPPY", "level": 1.5, "reason": "smiling / comfortable"}

    return {"status": "FOCUSED", "level": 1, "reason": "normal attentive posture"}
