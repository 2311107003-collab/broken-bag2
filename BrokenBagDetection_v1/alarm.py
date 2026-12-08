class Alarm:
    def __init__(self):
        self.status = "OFF"

    def update(self, label):
        if label == "Broken Bag":
            self.status = "ON"
        else:
            self.status = "OFF"
        return self.status
