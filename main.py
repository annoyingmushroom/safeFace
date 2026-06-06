import cv2
import face_recognition
from datetime import datetime

from config import CAMERA_INDEX, RESIZE_SCALE, COOLDOWN
from face_loader import load_known_faces
from recognition import identify_face
from logger import log_event
from stranger import save_stranger
from display import draw_face
from liveness import is_live_face, reset_liveness

# Load known faces
known_encodings, known_names = load_known_faces()

# Start camera
video = cv2.VideoCapture(CAMERA_INDEX)
last_seen = {}

print("\n🚪 Door system running... Press Q to quit\n")

while True:
    ret, frame = video.read()
    if not ret:
        break

    # Resize & convert
    small = cv2.resize(frame, (0, 0), fx=RESIZE_SCALE, fy=RESIZE_SCALE)
    rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

    # Detect
    locations = face_recognition.face_locations(rgb)
    encodings = face_recognition.face_encodings(rgb, locations)

    # Reset liveness each frame cycle so state doesn't bleed between faces
    if not locations:
        reset_liveness()

    for (top, right, bottom, left), encoding in zip(locations, encodings):
        # Scale back up properly
        scale = 1 / RESIZE_SCALE
        location = (
            int(top * scale),
            int(right * scale),
            int(bottom * scale),
            int(left * scale)
        )

        # Liveness check
        if not is_live_face(frame, location):
            frame = draw_face(frame, location, "FAKE", "STRANGER")
            # Apply cooldown to fakes too so it doesn't spam stranger saves
            now = datetime.now()
            last_time = last_seen.get("FAKE")
            if not last_time or (now - last_time).seconds >= COOLDOWN:
                last_seen["FAKE"] = now
                save_stranger(frame, location)
            continue

        # Identify
        name, status = identify_face(encoding, known_encodings, known_names)

        # Cooldown check
        now = datetime.now()
        last_time = last_seen.get(name)
        if not last_time or (now - last_time).seconds >= COOLDOWN:
            last_seen[name] = now
            log_event(name, status)
            if status == "STRANGER":
                save_stranger(frame, location)

        # Draw
        frame = draw_face(frame, location, name, status)

    cv2.imshow("Door Security", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()