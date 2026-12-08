import cv2
import os
from datetime import datetime

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
folder = "dataset/videos"
os.makedirs(folder, exist_ok=True)
recording = False
video = None

while True:
    ret, frame = camera.read()
    if not ret:
        print("Webcam tidak terbaca!")
        break
    if recording:
        cv2.putText(frame, "RECORDING", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        video.write(frame)
    cv2.imshow("Webcam Logitech", frame)
    tombol = cv2.waitKey(1) & 0xFF

    if tombol == ord("r") and not recording:
        nama = datetime.now().strftime("video_%Y%m%d_%H%M%S.mp4")
        path = os.path.join(folder, nama)
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        fps = 30
        ukuran = (int(camera.get(cv2.CAP_PROP_FRAME_WIDTH)),
                  int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT)))
        video = cv2.VideoWriter(path, fourcc, fps, ukuran)
        recording = True
        print("Mulai merekam...")
    elif tombol == ord("s") and recording:
        recording = False
        video.release()
        print("Video berhasil disimpan!")
    elif tombol == ord("q"):
        break

camera.release()
if video is not None:
    video.release()
cv2.destroyAllWindows()
