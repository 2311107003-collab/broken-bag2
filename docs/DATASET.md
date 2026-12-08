# Dataset

## Sumber

Dataset bernama **Deteksi broken bag**, diekspor dari Roboflow Universe pada 23 Juli 2026. Metadata ekspor menyebut format YOLOv11, Version 1, dan lisensi CC BY 4.0.

- Project: [deteksi-broken-bag — Version 1](https://universe.roboflow.com/manisha-salwa-karina-putri/deteksi-broken-bag/dataset/1)
- Workspace: `manisha-salwa-karina-putri`
- Format anotasi: YOLO
- Resolusi hasil preprocessing: 640 × 640 piksel
- Preprocessing: auto-orientation (EXIF orientation dihapus) dan resize metode Stretch
- Augmentasi pada ekspor dataset: tidak ada

## Kelas

| ID | Nama kelas |
|---:|---|
| 0 | Broken bag |
| 1 | Normal bag |

## Pembagian dataset

Jumlah gambar dihitung dari arsip ZIP yang diunggah dan cocok dengan output pemeriksaan jumlah file pada notebook.

| Split | Gambar | File label | Bounding box |
|---|---:|---:|---:|
| Train | 262 | 262 | 283 |
| Validation | 33 | 33 | 36 |
| Test | 33 | 33 | 34 |
| **Total** | **328** | **328** | **353** |

Tidak ditemukan file label kosong pada arsip yang diperiksa.

## Distribusi bounding box

| Split | Broken bag (ID 0) | Normal bag (ID 1) | Total |
|---|---:|---:|---:|
| Train | 98 | 185 | 283 |
| Validation | 9 | 27 | 36 |
| Test | 8 | 26 | 34 |
| **Total** | **115** | **238** | **353** |

Angka kelas adalah jumlah anotasi/bounding box, bukan jumlah gambar unik per kelas. Satu gambar dapat memiliki lebih dari satu bounding box.

## Struktur arsip

```text
train/
  images/
  labels/
valid/
  images/
  labels/
test/
  images/
  labels/
data.yaml
README.dataset.txt
README.roboflow.txt
```

Isi konfigurasi `data.yaml` pada ekspor:

```yaml
train: ../train/images
val: ../valid/images
test: ../test/images

nc: 2
names: ['Broken bag', 'Normal bag']
```

## Lisensi dan atribusi

Metadata Roboflow menyatakan lisensi **CC BY 4.0**. Atribusi sumber:

> Deteksi broken bag, Roboflow Universe, Version 1, exported 23 July 2026.  
> https://universe.roboflow.com/manisha-salwa-karina-putri/deteksi-broken-bag/dataset/1

Tinjau ketentuan [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) sebelum mendistribusikan ulang dataset.
