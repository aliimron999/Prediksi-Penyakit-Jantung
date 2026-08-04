import streamlit as st
import pickle
import numpy as np

# Load model yang sudah dilatih (pastikan penyakit_jantung_model.sav ada di folder yang sama)
try:
    heart_disease_model = pickle.load(open('penyakit_jantung_model.sav', 'rb'))
except Exception as e:
    st.error(f"Gagal memuat model: {e}")

st.title("Prediksi Penyakit Jantung")

st.write("Silakan masukkan data pasien untuk memprediksi kemungkinan terkena penyakit jantung:")    

# Membuat layout kolom untuk form input
col1, col2, col3 = st.columns(3)

with col1:
    age = st.text_input("Umur (Age)", value="0")
    trestbps = st.text_input("Tekanan Darah Istirahat (trestbps)", value="0")
    restecg = st.text_input("Hasil EKG Istirahat (restecg)", value="0")
    oldpeak = st.text_input("Depresi ST (oldpeak)", value="0.0")
    thal = st.text_input("Thal (0-2)", value="0")

with col2:
    sex = st.text_input("Jenis Kelamin (1=Pria, 0=Wanita)", value="0")
    chol = st.text_input("Kolesterol Serum (chol)", value="0")
    thalach = st.text_input("Detak Jantung Maks (thalach)", value="0")
    slope = st.text_input("Slope (0-2)", value="0")

with col3:
    cp = st.text_input("Jenis Nyeri Dada (cp 0-3)", value="0")
    fbs = st.text_input("Gula Darah Puasa > 120 mg/dl (fbs 1=True, 0=False)", value="0")
    exang = st.text_input("Angina Induksi Olahraga (exang 1=Ya, 0=Tidak)", value="0")
    ca = st.text_input("Jumlah Pembuluh Darah (ca 0-3)", value="0")

# Code untuk prediksi
heart_diagnosis = ''

# Tombol untuk melakukan prediksi
if st.button("Prediksi Penyakit Jantung"):
    try:
        # Konversi input menjadi tipe numerik
        input_data = [[
            float(age), float(sex), float(cp), float(trestbps), 
            float(chol), float(fbs), float(restecg), float(thalach), 
            float(exang), float(oldpeak), float(slope), float(ca), float(thal)
        ]]
        
        # Lakukan prediksi dengan model
        heart_prediction = heart_disease_model.predict(input_data)
        
        if (heart_prediction[0] == 1):
            st.error("Pasien Diprediksi Terkena Penyakit Jantung (Disarankan Konsultasi Medis Lanjutan)")
        else:
            st.success("Pasien Diprediksi Tidak Menderita Penyakit Jantung")
    except ValueError:
        st.warning("Mohon masukkan angka yang valid untuk semua kolom input.")
    except Exception as e:
        st.error(f"Terjadi kesalahan saat melakukan prediksi: {e}")
