# 🏃 FitTrack — Kalkulator Kalori Harian & Log Olahraga

**FitTrack** adalah aplikasi CLI (Command Line Interface) interaktif berbasis Python yang membantu pengguna menghitung kebutuhan kalori harian secara personal dan mencatat kalori yang terbakar dari aktivitas olahraga. Dibangun sebagai proyek tugas akhir mata kuliah **Struktur Data**, dengan arsitektur kode yang bersih, modular, dan mudah dikembangkan.

> Ditulis dalam satu file Python tunggal (`fittrack.py`), tanpa dependensi eksternal — hanya butuh Python 3.

---

## 📌 Apa itu FitTrack?

FitTrack bukan sekadar penghitung kalori biasa. Alih-alih memakai angka target yang sama untuk semua orang, FitTrack menghitung kebutuhan kalori **berdasarkan data diri masing-masing pengguna** — umur, tinggi badan, berat badan, dan level aktivitas harian. Begitu juga saat mencatat olahraga: kalori yang terbakar dihitung secara personal, bukan angka tetap untuk semua orang.

### Untuk apa FitTrack digunakan?

- 🎯 Menentukan **target kalori harian** yang realistis dan personal
- 🏋️ Mencatat **log olahraga** dan otomatis menghitung kalori yang terbakar
- 📊 Memantau **progres harian** lewat dashboard visual (progress bar berwarna + pesan motivasi)
- ➕ Menambahkan **jenis olahraga baru** sesuai kebutuhan, lengkap dengan tingkat intensitasnya

---

## ✨ Fitur Utama

| Fitur | Deskripsi |
|---|---|
| 🔐 **Login Akun** | Validasi username & password dengan batas maksimal 3 kali percobaan |
| 🧍 **Profil Personal** | Input umur, tinggi badan, berat badan, dan level aktivitas saat pertama login |
| 🔢 **Kalkulasi Kalori Otomatis** | Menghitung Kalori Dasar Tubuh, Kebutuhan Kalori Harian, hingga Target Kalori harian secara otomatis |
| 📋 **Dashboard Status Kalori** | Tampilan ringkas target harian, kalori terbakar, sisa kuota |
| 🌈 **Progress Bar Dinamis** | Bar visual `█` yang berubah warna secara progresif — 🔴 merah → 🟡 kuning → 🟢 hijau sesuai persentase capaian |
| 💬 **Pesan Motivasi** | Pesan semangat yang berubah otomatis tergantung progres harian |
| 🏃 **Log Olahraga Personal** | Kalori terbakar dihitung berdasarkan intensitas olahraga (MET) dikombinasikan dengan kondisi fisik pengguna |
| ➕ **Tambah Varian Olahraga** | Pengguna bisa menambahkan jenis olahraga baru beserta nilai MET-nya |
| 🛡️ **Input Aman** | Semua input angka divalidasi, tidak akan crash jika pengguna salah input |

---

## 🧮 Formula yang Digunakan

FitTrack menghitung kebutuhan kalori memakai pendekatan **Mifflin-St Jeor** (unisex, tanpa perlu input jenis kelamin):

```
BMR  = (10 × berat_badan) + (6.25 × tinggi_badan) − (5 × umur) − 78
TDEE = BMR × faktor_aktivitas
Target Kalori Harian = TDEE × 20%
```

Untuk menghitung kalori yang terbakar saat berolahraga, FitTrack menggabungkan nilai **MET (Metabolic Equivalent of Task)** dari setiap jenis olahraga dengan BMR personal pengguna, sehingga dua orang yang melakukan olahraga yang sama bisa membakar kalori berbeda tergantung kondisi fisiknya:

```
Kalori per Menit = (MET × BMR) / (24 × 60)
Kalori Terbakar  = Kalori per Menit × Durasi (menit)
```

**Level Aktivitas:**

| Level | Deskripsi | Faktor |
|---|---|---|
| 1 | Jarang olahraga (aktivitas ringan sehari-hari) | 1.2 |
| 2 | Ringan (olahraga 1–3 hari/minggu) | 1.375 |
| 3 | Sedang (olahraga 3–5 hari/minggu) | 1.55 |
| 4 | Berat (olahraga 6–7 hari/minggu) | 1.725 |

---

## 📖 Penjelasan Fitur

### 1️⃣ Lihat Status Kalori
Menampilkan dashboard lengkap: Kalori Dasar Tubuh, Kebutuhan Kalori Harian, Target Harian, Kalori Terbakar, Sisa Kuota, progress bar berwarna, serta pesan motivasi yang menyesuaikan progres.

### 2️⃣ Catat Log Olahraga
Pilih jenis olahraga dari daftar, masukkan durasi (menit), dan FitTrack otomatis menghitung serta menambahkan kalori yang terbakar ke total harianmu.

### 3️⃣ Tambah Varian Olahraga
Tidak menemukan olahraga yang kamu lakukan di daftar? Tambahkan sendiri — cukup masukkan nama dan nilai MET (intensitas olahraga).
---

## 🛠️ Teknologi

- **Python 3** — tanpa library eksternal (pure standard library)
- **ANSI Escape Code** — untuk progress bar berwarna di terminal

