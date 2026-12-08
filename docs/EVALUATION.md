# Evaluasi Model

## Metode evaluasi

Notebook memuat evaluasi menggunakan Ultralytics pada **validation split**:

```python
metrics = best_model.val(
    data="/content/data.yaml",
    split="val",
    imgsz=640,
    device=0
)
```

Output menyatakan 33 gambar validation dan 36 instances/bounding box.

## Hasil keseluruhan

| Metrik | Nilai |
|---|---:|
| Precision | 89.98% |
| Recall | 94.44% |
| mAP@50 | 95.82% |
| mAP@50-95 | 80.84% |

## Hasil per kelas

| Kelas | Images | Instances | Precision | Recall | mAP@50 | mAP@50-95 |
|---|---:|---:|---:|---:|---:|---:|
| Broken bag | 9 | 9 | 87.30% | 88.89% | 93.47% | 81.75% |
| Normal bag | 24 | 27 | 92.67% | 100.00% | 98.18% | 79.93% |

## Pengujian pada test split

Notebook juga menjalankan `model.predict` pada 33 gambar test dengan confidence 0.5. Output yang tersimpan berisi daftar prediksi per gambar, bukan ringkasan metrik evaluasi test set.

Karena itu, angka precision, recall, mAP@50, dan mAP@50-95 di atas hanya boleh dilaporkan sebagai **hasil validation set**. Jangan menyebutnya sebagai hasil test set.

## Interpretasi terbatas

Pada validation set yang digunakan, model memperoleh mAP@50 sebesar 95.82% dan mAP@50-95 sebesar 80.84%. Nilai ini menggambarkan performa pada validation split yang relatif kecil (33 gambar); pengujian tambahan pada data independen dan kondisi operasional tetap diperlukan sebelum menyimpulkan performa deployment.

## Artefak evaluasi

Notebook yang diperiksa tidak menyertakan file grafik hasil training atau confusion matrix sebagai lampiran terpisah. Tambahkan artefak tersebut jika tersedia dari sesi Colab asli.
