import face_recognition
import os
from config import KNOWN_FACES_DIR

def load_known_faces():
    known_encodings = []
    known_names = []

    for filename in os.listdir(KNOWN_FACES_DIR):
        if filename.endswith((".jpg", ".png")):
            path = f"{KNOWN_FACES_DIR}/{filename}"
            img = face_recognition.load_image_file(path)
            encodings = face_recognition.face_encodings(img)
            if encodings:
                known_encodings.append(encodings[0])
                known_names.append(filename.split(".")[0])

    print(f"✅ Loaded {len(known_names)} people: {known_names}")
    return known_encodings, known_names