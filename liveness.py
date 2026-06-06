import cv2
import numpy as np
from scipy.spatial import distance as dist
import dlib

# ── Setup ──────────────────────────────────────
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")

# ── Constants ──────────────────────────────────
EAR_THRESHOLD       = 0.25
TEXTURE_THRESHOLD   = 100
REQUIRED_BLINKS     = 1
FAIL_FRAME_LIMIT    = 10  # must fail this many consecutive frames to be rejected

# ── State ──────────────────────────────────────
blink_count         = 0
eye_was_closed      = False
consecutive_fails   = 0  # NEW: don't fail on a single bad frame

def eye_aspect_ratio(eye):
    A = dist.euclidean(eye[1], eye[5])
    B = dist.euclidean(eye[2], eye[4])
    C = dist.euclidean(eye[0], eye[3])
    return (A + B) / (2.0 * C)

def check_blink(gray_frame):
    global blink_count, eye_was_closed

    faces = detector(gray_frame)
    for face in faces:
        landmarks = predictor(gray_frame, face)
        coords = [(landmarks.part(i).x, landmarks.part(i).y) for i in range(68)]

        left_eye  = coords[42:48]
        right_eye = coords[36:42]

        avg_ear = (eye_aspect_ratio(left_eye) + eye_aspect_ratio(right_eye)) / 2.0

        if avg_ear < EAR_THRESHOLD:
            eye_was_closed = True
        elif eye_was_closed:
            blink_count += 1
            eye_was_closed = False

    return blink_count

def check_texture(face_region):
    if face_region.size == 0:
        return False
    gray = cv2.cvtColor(face_region, cv2.COLOR_BGR2GRAY)
    variance = cv2.Laplacian(gray, cv2.CV_64F).var()
    return variance > TEXTURE_THRESHOLD

def reset_liveness():
    global blink_count, eye_was_closed, consecutive_fails
    blink_count       = 0
    eye_was_closed    = False
    consecutive_fails = 0

def is_live_face(frame, location):
    global consecutive_fails

    top, right, bottom, left = location
    face_region = frame[top:bottom, left:right]
    if face_region.size == 0:
        return True  # don't penalise a crop error

    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    texture_ok = check_texture(face_region)
    blink_ok   = check_blink(gray_frame) >= REQUIRED_BLINKS

    if texture_ok and blink_ok:
        consecutive_fails = 0  # reset on a good frame
        return True

    consecutive_fails += 1
    return consecutive_fails >= FAIL_FRAME_LIMIT  # only fail after sustained failure