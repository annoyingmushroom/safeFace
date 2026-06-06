# 🔐 safeFace

A real-time face recognition security system built with Python. safeFace detects and identifies known faces from a live camera feed, flags strangers, performs liveness detection to prevent spoofing, and logs all door activity.

---

## ✨ Features

- 🧠 **Face Recognition** — Identifies known individuals in real time
- 👁️ **Liveness Detection** — Prevents spoofing via photos or videos
- 🚨 **Stranger Detection** — Flags and captures unrecognized faces
- 📋 **Activity Logging** — Records all door events to a CSV log
- 🖥️ **Live Display** — Real-time annotated camera feed

---

## 📁 Project Structure

```
safeFace/
├── main.py                   # Entry point — runs the full pipeline
├── recognition.py            # Face recognition logic
├── liveness.py               # Liveness detection (anti-spoofing)
├── face_loader.py            # Loads known face encodings
├── display.py                # Renders live annotated video feed
├── logger.py                 # Logs door events to CSV
├── stranger.py               # Handles stranger detection & capture
├── config.py                 # Configuration settings
├── door_log.csv              # Auto-generated activity log
├── known_faces/              # Folder of known person images (gitignored)
├── stranger_photos/          # Captured stranger snapshots (gitignored)
└── shape_predictor_68_...dat # Dlib facial landmark model (gitignored)
```

---

## ⚙️ Requirements

- Python 3.8+
- A webcam or IP camera

### Install dependencies

```bash
pip install -r requirements.txt
```

Key libraries used:
- [`face_recognition`](https://github.com/ageitgey/face_recognition)
- [`dlib`](http://dlib.net/)
- [`opencv-python`](https://pypi.org/project/opencv-python/)
- `numpy`

---

## 🚀 Getting Started

### 1. Add known faces

Place images of known individuals in the `known_faces/` folder. Name each file after the person:

```
known_faces/
├── john_doe.jpg
├── jane_smith.png
```

### 2. Download the landmark model

Download `shape_predictor_68_face_landmarks.dat` from [dlib's model zoo](http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2) and place it in the project root.

### 3. Configure settings

Edit `config.py` to set your preferences (camera index, thresholds, etc.).

### 4. Run

```bash
python main.py
OR
python3 main.py
```

---

## 📊 Activity Log

All door events are recorded in `door_log.csv` with timestamps:

| Timestamp | Name | Status |
|-----------|------|--------|
| 2026-06-06 22:00:01 | John Doe | Recognized |
| 2026-06-06 22:05:33 | Unknown | Stranger |

---

## ⚠️ Privacy Notice

This system processes biometric face data. Use responsibly and in compliance with applicable privacy laws. Do **not** commit face images or personal data to version control.

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.