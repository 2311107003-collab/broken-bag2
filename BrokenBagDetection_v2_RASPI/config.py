import os

# Set CAMERA_RTSP_URL locally; do not hard-code camera username/password.
_camera_source = os.environ.get("CAMERA_RTSP_URL", "0")
CAMERA_SOURCE = int(_camera_source) if _camera_source.isdigit() else _camera_source

WINDOW_NAME = "Broken Bag Detection"
MODEL_PATH = "model/best.pt"
CONFIDENCE = 0.80
GREEN = (0, 255, 0)
RED = (0, 0, 255)
WHITE = (255, 255, 255)
