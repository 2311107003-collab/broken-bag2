# Training Model

## Lingkungan training

Informasi berikut diambil dari output notebook `Deteksi_broken_bag.ipynb` yang diunggah.

| Komponen | Nilai yang tercatat |
|---|---|
| Platform | Google Colab |
| GPU | NVIDIA Tesla T4 |
| PyTorch | 2.11.0+cu128 |
| Ultralytics | 8.4.121 |
| Python | 3.12.13 (tercatat pada output training) |
| Model awal | `yolo11n.pt` |
| Bobot hasil training | `runs/detect/train/weights/best.pt` |

## Konfigurasi training

Notebook menjalankan:

```python
from ultralytics import YOLO

model = YOLO("yolo11n.pt")
model.train(
    data="/content/data.yaml",
    epochs=100,
    imgsz=640,
    batch=16,
    device=0
)
```

| Parameter | Nilai |
|---|---:|
| Epoch maksimum | 100 |
| Image size | 640 |
| Batch size | 16 |
| Device | 0 (GPU) |
| Dataset config | `/content/data.yaml` |

Output training menunjukkan proses Ultralytics berjalan dan menghasilkan path bobot terbaik `/content/runs/detect/train/weights/best.pt`.

## Dataset yang digunakan

- Train: 262 gambar
- Validation: 33 gambar
- Test: 33 gambar
- Kelas: Broken bag dan Normal bag

Rincian dataset dan distribusi anotasi tersedia di [DATASET.md](DATASET.md).

## Catatan

Notebook menyimpan output training dan evaluasi, tetapi file artefak seperti `results.csv`, `results.png`, dan confusion matrix tidak disertakan sebagai file terpisah pada unggahan yang diperiksa. Jangan mengasumsikan file tersebut tersedia di repository sampai benar-benar ditambahkan.

Notebook juga berisi perintah untuk mengunduh `best.pt` dari direktori `train-2/weights`, sedangkan evaluasi dan pencarian bobot sebelumnya merujuk ke direktori `train/weights`. Untuk memastikan file model yang dipakai aplikasi sama dengan file yang dievaluasi, cocokkan bobot final dan catat checksum sebelum rilis.
