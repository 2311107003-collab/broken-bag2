from datetime import datetime
import os

class Logger:
    def __init__(self):
        os.makedirs("logs", exist_ok=True)
        self.filename = datetime.now().strftime("logs/%Y-%m-%d.csv")
        if not os.path.exists(self.filename):
            with open(self.filename, "w") as f:
                f.write("Time,Detection,Confidence\n")
        self.last_label = None

    def save(self, label, confidence):
        if label == self.last_label:
            return
        self.last_label = label
        with open(self.filename, "a") as f:
            f.write(f"{datetime.now().strftime('%H:%M:%S')},{label},{confidence:.2f}\n")
