import cv2

def draw_face(frame, location, name, status):
    top, right, bottom, left = location
    color = (0, 255, 0) if status == "KNOWN" else (0, 0, 255)
    label = f"hello {name}!" if status == "KNOWN" else "⚠ STRANGER"

    # Box around face
    cv2.rectangle(frame, (left, top), (right, bottom), color, 2)

    # Label bar
    cv2.rectangle(frame, (left, bottom - 35), (right, bottom), color, cv2.FILLED)

    # Text
    cv2.putText(frame, label, (left + 6, bottom - 6),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    return frame