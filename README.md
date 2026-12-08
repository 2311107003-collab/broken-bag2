# Broken Bag Detection

Salinan kerja proyek deteksi kantong semen rusak berbasis YOLO11n. Source code aplikasi berasal dari repository [neuizzi/Broken-Bag-Detection](https://github.com/neuizzi/Broken-Bag-Detection) dan disiapkan untuk dipindahkan ke repository [2311107003-collab/broken-bag](https://github.com/2311107003-collab/broken-bag).

> Attribution: Original application source authored/published in the source repository above. This package preserves the original module structure where practical. RTSP credentials were removed from the Raspberry Pi configuration and must be supplied locally.

## Project variants

- `BrokenBagDetection_v1/`: Windows/webcam prototype with alarm, overlay and CSV logging.
- `BrokenBagDetection_v2/`: Windows development version.
- `BrokenBagDetection_v2_RASPI/`: Raspberry Pi variant using FFmpeg capture and smaller inference image size.
- `docs/`: dataset, training and evaluation records based on the uploaded Roboflow export and Colab notebook.

## Model

The uploaded `best.pt` is copied into each application's expected `model/best.pt` path. Verify that this is the exact checkpoint used for validation before reporting it as the deployed model.

## Install

Use the matching requirements file in each variant:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Raspberry Pi: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

For Raspberry Pi, set `CAMERA_RTSP_URL` before running:

```bash
export CAMERA_RTSP_URL='rtsp://username:password@CAMERA_IP:554/Streaming/Channels/102'
python app.py
```

On Windows PowerShell:

```powershell
$env:CAMERA_RTSP_URL = 'rtsp://username:password@CAMERA_IP:554/Streaming/Channels/102'
python app.py
```

Press `q` to exit the display window.

## Important review notes

- The source `v2` camera uses `cv2.CAP_DSHOW`, a Windows capture backend. The Raspberry Pi variant uses `cv2.CAP_FFMPEG`.
- `BrokenBagDetection_v1` uses a confidence threshold hard-coded as `0.8` in `detector.py`, while `config.py` declares `0.5`. The detector code is preserved as received; review before changing.
- `v2` and Raspberry Pi `alarm.py` files in the source repository were empty and are not needed by those `app.py` files.
- The original RTSP sample contained embedded credentials. Those have been removed from this package. If those credentials were real and previously exposed in a public repository, rotate them.
- This package has not been runtime-tested on Windows or Raspberry Pi. Validate camera, model path, package compatibility, FPS and logging on target hardware.
- The uploaded Colab notebook reports validation metrics. These are not test-set metrics.

## Dataset and evaluation

See `docs/DATASET.md`, `docs/TRAINING.md`, and `docs/EVALUATION.md`.
