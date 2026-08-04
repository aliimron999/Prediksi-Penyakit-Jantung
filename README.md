# Aplikasi Web Prediksi Penyakit Jantung

Aplikasi berbasis web sederhana menggunakan **Streamlit** untuk memprediksi kemungkinan seseorang terkena penyakit jantung berdasarkan 13 parameter kesehatan (seperti umur, tekanan darah, hasil EKG, dll). Model Machine Learning yang digunakan (`penyakit_jantung_model.sav`) telah dilatih dan disiapkan sebelumnya menggunakan dataset terkait.

## Persyaratan Sistem
Pastikan komputer Anda sudah memiliki:
- **Python** (disarankan versi 3.8 ke atas)
- **pip** (Python package installer)

## Panduan Instalasi dan Penggunaan

Ikuti langkah-langkah di bawah ini untuk mengatur dan menjalankan aplikasi:

### 1. Buka Terminal / Command Prompt
Arahkan direktori terminal ke folder tempat file `main.py` berada.
```bash
cd "/Volumes/DATA1/TESIS/Data Mining/Chronic KIdney Disease dataset"
```

### 2. Aktifkan Virtual Environment (Disarankan)
Sangat disarankan menggunakan *virtual environment* agar paket yang diinstal tidak mengganggu project lain.
- **Untuk pengguna Mac/Linux**:
  ```bash
  source ".venv/bin/activate"
  ```
- **Untuk pengguna Windows**:
  ```cmd
  .venv\Scripts\activate
  ```

### 3. Instal Dependensi (Library)
Instal semua library Python yang dibutuhkan dengan menjalankan file `requirements.txt`:
```bash
pip install -r requirements.txt
```
*(Ini akan otomatis menginstal `streamlit`, `scikit-learn`, dan `numpy`)*

### 4. Menjalankan Aplikasi
Setelah proses instalasi selesai, jalankan aplikasi web menggunakan perintah berikut:
```bash
streamlit run main.py
```

Browser bawaan Anda akan otomatis terbuka dan menampilkan antarmuka aplikasi di alamat `http://localhost:8501`.

---
*Catatan: Model prediksi ini dikembangkan untuk kebutuhan penelitian / studi data science dan tidak ditujukan sebagai pengganti diagnosis medis profesional.*
