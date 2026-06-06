import cv2
from datetime import datetime
from config import STRANGER_PHOTOS_DIR

def save_stranger(frame, face_location):
    top, right, bottom, left = face_location
    face_img = frame[top:bottom, left:right]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"{STRANGER_PHOTOS_DIR}/stranger_{timestamp}.jpg"
    cv2.imwrite(path, face_img)
    print(f"📸 Stranger saved: {path}")