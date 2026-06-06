import face_recognition
import numpy as np
from config import TOLERANCE

def identify_face(encoding, known_encodings, known_names):
    if not known_encodings:
        return "Stranger", "STRANGER"

    matches = face_recognition.compare_faces(
        known_encodings, encoding, tolerance=TOLERANCE
    )
    distances = face_recognition.face_distance(known_encodings, encoding)
    best = np.argmin(distances)

    if matches[best]:
        return known_names[best], "KNOWN"

    return "Stranger", "STRANGER"