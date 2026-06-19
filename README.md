# Clustering Tingkat Penyebaran COVID-19 di Indonesia Berdasarkan Data Time Series Menggunakan Algoritma K-Means

## Deskripsi Project

Project ini merupakan implementasi Machine Learning menggunakan metode **K-Means Clustering** untuk mengelompokkan tingkat penyebaran COVID-19 di Indonesia berdasarkan data time series.

Penelitian ini menggunakan pendekatan **Unsupervised Learning**, dimana model akan mengelompokkan data secara otomatis berdasarkan kemiripan karakteristik data tanpa menggunakan label.

Hasil clustering digunakan untuk mengidentifikasi pola penyebaran COVID-19 berdasarkan data harian kasus positif, sembuh, meninggal, dan dirawat.

---

## Tujuan Penelitian

1. Mengolah data time series COVID-19 Indonesia.
2. Menerapkan algoritma K-Means Clustering.
3. Menentukan jumlah cluster optimal menggunakan Elbow Method.
4. Mengidentifikasi pola penyebaran COVID-19 berdasarkan hasil clustering.
5. Menampilkan hasil clustering dalam bentuk visualisasi dan dashboard web.

---

## Dataset

Dataset yang digunakan merupakan dataset COVID-19 Indonesia yang berisi informasi harian:

- date
- jumlah_meninggal
- jumlah_sembuh
- jumlah_positif
- jumlah_dirawat
- jumlah_positif_kum
- jumlah_sembuh_kum
- jumlah_meninggal_kum
- jumlah_dirawat_kum

Jumlah data:

- 486 baris
- 9 kolom

---

## Metode yang Digunakan

### Data Preprocessing

Tahapan preprocessing meliputi:

- Pengecekan missing value
- Penghapusan data kosong
- Feature Selection
- Normalisasi data menggunakan StandardScaler

### K-Means Clustering

Algoritma K-Means digunakan untuk mengelompokkan data berdasarkan kemiripan karakteristik.

### Elbow Method

Elbow Method digunakan untuk menentukan jumlah cluster optimal.

Hasil penelitian menunjukkan bahwa jumlah cluster optimal adalah:

**K = 3**

### Evaluasi Model

Evaluasi dilakukan menggunakan:

- Silhouette Score

### Visualisasi

Visualisasi dilakukan menggunakan:

- Elbow Method
- PCA (Principal Component Analysis)
- Scatter Plot Cluster
- Bar Chart Cluster

---

## Struktur Project

```text
MachinelearningUAS/
│
├── app.py
├── Covid19InIndonesia.csv
├── Covid19InIndonesia_clustered.csv
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── cluster_chart.png
│
└── README.md
```

---

## Library yang Digunakan

- pandas
- numpy
- matplotlib
- scikit-learn
- flask

---

## Instalasi

### 1. Clone Repository

```bash
git clone <repository-url>
```

### 2. Masuk ke Folder Project

```bash
cd MachinelearningUAS
```

### 3. Buat Virtual Environment

```bash
python -m venv .venv
```

### 4. Aktivasi Virtual Environment

Windows:

```bash
.\.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install pandas numpy matplotlib scikit-learn flask
```

---

## Menjalankan Program Clustering

```bash
python clustering.py
```

Program akan:

- Membaca dataset
- Membersihkan data
- Melakukan normalisasi
- Menentukan nilai K menggunakan Elbow Method
- Melakukan clustering menggunakan K-Means
- Menampilkan visualisasi
- Menyimpan hasil clustering

Output:

```text
Covid19InIndonesia_clustered.csv
```

---

## Menjalankan Dashboard Web

```bash
python app.py
```

Buka browser:

```text
http://127.0.0.1:5000
```

---

## Fitur Dashboard

### Dashboard Statistik

Menampilkan:

- Total Kasus Positif
- Total Sembuh
- Total Meninggal
- Total Dirawat

### Visualisasi Cluster

Menampilkan:

- Jumlah data setiap cluster
- Grafik clustering

### Analisis Hasil

Menampilkan ringkasan hasil clustering berdasarkan tingkat penyebaran COVID-19.

---

## Hasil Clustering

Cluster yang terbentuk terdiri dari:

| Cluster | Keterangan |
|----------|------------|
| Cluster 0 | Tingkat Penyebaran Rendah |
| Cluster 1 | Tingkat Penyebaran Sedang |
| Cluster 2 | Tingkat Penyebaran Tinggi |

Interpretasi cluster dilakukan berdasarkan rata-rata nilai fitur pada masing-masing cluster.

---

## Teknologi yang Digunakan

### Backend

- Python
- Flask

### Machine Learning

- K-Means Clustering
- StandardScaler
- PCA
- Silhouette Score

### Frontend

- HTML
- CSS
- Bootstrap (Opsional)

---

## Pengembangan Selanjutnya

Project dapat dikembangkan lebih lanjut dengan fitur:

- Upload Dataset CSV
- Input Jumlah Cluster (K)
- Filter Rentang Tanggal
- Visualisasi PCA Interaktif
- Deployment ke Cloud
- Dashboard Real-Time

---

## Penulis

Nicole

