import cv2
from config import CAMERA_SOURCE

class Camera:
    def __init__(self):
        self.cap = cv2.VideoCapture(CAMERA_SOURCE, cv2.CAP_FFMPEG)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        if not self.cap.isOpened():
            raise Exception("Camera tidak bisa dibuka")
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    def read(self):
        ret, frame = self.cap.read()
        self.cap.grab()
        ret, frame = self.cap.read()
        if not ret:
            return None
        return frame

    def release(self):
        self.cap.release()
