import cv2
import time
from camera import Camera
from detector import Detector
from logger import Logger
from config import WINDOW_NAME, GREEN, RED, WHITE

camera = Camera()
detector = Detector()
logger = Logger()
prev_time = time.time()

while True:
    frame = camera.read()
    if frame is None:
        break
    label, confidence, frame = detector.detect(frame)
    logger.save(label, confidence)
    current_time = time.time()
    fps = 1 / (current_time - prev_time)
    prev_time = current_time

    if label.lower() == "broken bag":
        color = RED
    elif label.lower() == "normal bag":
        color = GREEN
    else:
        color = WHITE

    cv2.putText(frame, f"FPS : {int(fps)}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, WHITE, 2)
    text_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 1.2, 3)[0]
    x = (frame.shape[1] - text_size[0]) // 2
    cv2.putText(frame, label, (x, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)
    cv2.imshow(WINDOW_NAME, frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
