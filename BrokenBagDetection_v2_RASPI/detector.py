from ultralytics import YOLO
from config import MODEL_PATH, CONFIDENCE

class Detector:
    def __init__(self):
        self.model = YOLO(MODEL_PATH)

    def detect(self, frame):
        results = self.model(frame, imgsz=256, conf=CONFIDENCE, verbose=False)
        if len(results[0].boxes) == 0:
            return "No Detection", 0.0, frame
        best_box = max(results[0].boxes, key=lambda box: float(box.conf))
        cls = int(best_box.cls)
        conf = float(best_box.conf)
        label = self.model.names[cls]
        annotated_frame = results[0].plot()
        return label, conf, annotated_frame
