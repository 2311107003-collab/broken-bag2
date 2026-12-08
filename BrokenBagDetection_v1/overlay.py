import cv2

class Overlay:
    def draw(self, frame, label, confidence, alarm, fps):
        cv2.putText(frame, f"Detection : {label}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        cv2.putText(frame, f"Confidence : {confidence}%", (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        warna = (0, 255, 0)
        if alarm == "ON":
            warna = (0, 0, 255)
            cv2.rectangle(frame, (5, 5),
                          (frame.shape[1]-5, frame.shape[0]-5), warna, 5)
        cv2.putText(frame, f"Alarm : {alarm}", (20, 120),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, warna, 2)
        cv2.putText(frame, f"FPS : {int(fps)}", (20, 160),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
        return frame
