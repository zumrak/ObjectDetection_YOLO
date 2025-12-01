import cv2
import os
import numpy as np

# Pfad zu deinem Video
video_path = "data/raw/flur_video.mov"
output_dir = "data/frames"
os.makedirs(output_dir, exist_ok=True)

# Video öffnen
cap = cv2.VideoCapture(video_path)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

# Zielanzahl der zu speichernden Frames
NUM_FRAMES = 100  # ändere auf 50, falls du weniger willst

# Berechne, in welchem Abstand Frames genommen werden
indices = np.linspace(0, total_frames - 1, NUM_FRAMES, dtype=int)

print(f"🎬 Gesamtanzahl Frames im Video: {total_frames}")
print(f"📸 Es werden {NUM_FRAMES} gleichmäßig verteilte Frames gespeichert...")

count = 0
saved = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break
    if count in indices:
        cv2.imwrite(f"{output_dir}/frame_{saved:03d}.jpg", frame)
        saved += 1
    count += 1
    if saved >= NUM_FRAMES:
        break

cap.release()
print(f"✅ Fertig! {saved} Frames gespeichert im Ordner '{output_dir}'.")
