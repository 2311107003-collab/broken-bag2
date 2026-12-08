import csv
import os

class Logger:
    def __init__(self):
        os.makedirs("logs", exist_ok=True)
        self.file = "logs/detection_log.csv"
        if not os.path.exists(self.file):
            with open(self.file, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Tanggal", "Detection", "Confidence"])

    def save(self, tanggal, label, conf):
        with open(self.file, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([tanggal, label, conf])
