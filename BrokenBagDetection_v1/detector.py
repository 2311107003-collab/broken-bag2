from ultralytics import YOLO

class Detector:
    def __init__(self):
        self.model = YOLO("model/best.pt")

    def detect(self, frame):
        results = self.model(frame, conf=0.8, verbose=False)
        print(results)
        print(results[0].boxes)
        print("Jumlah box:", len(results[0].boxes))

        if len(results[0].boxes) == 0:
            print("NO DETECTION")
            return "No Detection", 0

        for box in results[0].boxes:
            print("----------------------")
            print("Class :", int(box.cls[0]))
            print("Conf  :", float(box.conf[0]))
            print("XYXY  :", box.xyxy[0])

        box = results[0].boxes[0]
        cls = int(box.cls[0])
        confidence = float(box.conf[0]) * 100
        if self.model.names[cls] == "Broken bag":
            label = "Broken Bag"
        else:
            label = "Normal Bag"
        return label, round(confidence, 2)
