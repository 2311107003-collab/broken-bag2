import cv2
import os

# Set RTSP_URL in the environment; never commit camera credentials.
RTSP_URL = os.environ.get("CAMERA_RTSP_URL")
if not RTSP_URL:
    raise RuntimeError("Set CAMERA_RTSP_URL before running this camera test.")

cap = cv2.VideoCapture(RTSP_URL)
if not cap.isOpened():
    print("Gagal membuka RTSP")
    raise SystemExit

while True:
    ret, frame = cap.read()
    if not ret:
        print("Frame gagal dibaca")
        break
    cv2.imshow("Hikvision", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
