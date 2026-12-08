import cv2
import time
from datetime import datetime

from camera import Camera
from detector import Detector
from alarm import Alarm
from overlay import Overlay
from logger import Logger
from config import WINDOW_NAME

camera = Camera()
detector = Detector()
alarm = Alarm()
overlay = Overlay()
logger = Logger()

prev_time = time.time()
last_logged = ""

while True:
    ret, frame = camera.read()
    if not ret:
        break

    label, conf = detector.detect(frame)
    status_alarm = alarm.update(label)

    if label == "Broken Bag":
        waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if waktu != last_logged:
            logger.save(waktu, label, conf)
            last_logged = waktu

    fps = 1 / (time.time() - prev_time)
    prev_time = time.time()
    frame = overlay.draw(frame, label, conf, status_alarm, fps)
    cv2.imshow(WINDOW_NAME, frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
