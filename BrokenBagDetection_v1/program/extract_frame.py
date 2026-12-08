import cv2
import os

VIDEO_FOLDER = "dataset/videos"
OUTPUT_FOLDER = "dataset/images"
FRAME_INTERVAL = 10
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

video_list = [f for f in os.listdir(VIDEO_FOLDER)
              if f.endswith(".MOV") or f.endswith(".avi")]
if not video_list:
    print("Tidak ada video!")
    raise SystemExit

image_number = 1
for video_name in video_list:
    print(f"Memproses : {video_name}")
    path = os.path.join(VIDEO_FOLDER, video_name)
    cap = cv2.VideoCapture(path)
    total_frame = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    frame_count = 0
    saved = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if frame_count % FRAME_INTERVAL == 0:
            image_name = f"image_{image_number:06d}.jpg"
            cv2.imwrite(os.path.join(OUTPUT_FOLDER, image_name), frame)
            saved += 1
            image_number += 1
        frame_count += 1
        if frame_count % 100 == 0:
            print(f"Frame {frame_count}/{total_frame}")
    cap.release()
    print(f"Selesai {video_name}; gambar tersimpan: {saved}")
print(f"Total gambar: {image_number-1}")
