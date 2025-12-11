# import streamlit as st
# with st.form("form1"):
#     name = st.text_input("Masukkan Nama")
#     submit = st.form_submit_button("Kirim")


import streamlit as st
import pandas as pd
import numpy as np


# -------------------------------
# CONFIGURASI AWAL
# -------------------------------
st.set_page_config(page_title="Prediksi Harga Laptop", layout="centered")

# State untuk slide
if "slide" not in st.session_state:
    st.session_state.slide = 1

def next_slide():
    st.session_state.slide += 1

def prev_slide():
    st.session_state.slide -= 1

# -------------------------------
# DATA DUMMY & MODEL DUMMY
# -------------------------------
# Model palsu: hanya contoh (RAM, Storage, GPU Score)
def dummy_predict(ram, storage, gpu):
    return 1500000 * np.log1p(ram) + 500000 * np.log1p(storage) + 700000 * gpu


# -------------------------------
# SLIDE 1 — PEMBUKA
# -------------------------------
if st.session_state.slide == 1:
    st.title("📘 Prediksi Harga Laptop")
    st.subheader("Aplikasi Streamlit dengan 4 Slide")

    st.write("""
        Aplikasi ini menunjukkan contoh sederhana prediksi harga laptop 
        berdasarkan beberapa variabel penting seperti RAM, kapasitas penyimpanan, 
        dan skor GPU. Navigasikan slide untuk melihat penjelasan dan melakukan prediksi.
    """)

    st.image("https://i.ibb.co/4fWjgxn/laptop.png", width=400)

    st.button("➡️ Lanjut ke Slide 2", on_click=next_slide)


# -------------------------------
# SLIDE 2 — DATASET CONTOH
# -------------------------------
elif st.session_state.slide == 2:
    st.title("📊 Contoh Dataset Laptop")

    # Dummy dataset
    df = pd.DataFrame({
        "Merk": ["Asus", "Acer", "Lenovo", "HP", "Axioo"],
        "RAM (GB)": [8, 16, 8, 32, 4],
        "Storage (GB)": [512, 1024, 256, 2048, 128],
        "GPU Score": [3, 5, 2, 8, 1],
        "Harga (Rp juta)": [10, 18, 9, 25, 4]
    })

    st.dataframe(df)

    col1, col2 = st.columns(2)
    col1.button("⬅️ Kembali", on_click=prev_slide)
    col2.button("➡️ Lanjut ke Slide 3", on_click=next_slide)


# -------------------------------
# SLIDE 3 — ANALISIS FITUR
# -------------------------------
elif st.session_state.slide == 3:
    st.title("📈 Analisis Fitur Harga Laptop")

    st.write("""
        Secara umum, harga laptop dipengaruhi oleh beberapa faktor utama:
        
        - **RAM**: Semakin besar RAM, semakin mahal.
        - **Storage**: SSD besar meningkatkan harga.
        - **GPU Score**: GPU kuat sangat berdampak pada harga.
        - **Brand**: Faktor non-teknis yang mempengaruhi nilai jual.
    """)

    chart_df = pd.DataFrame({
        "Fitur": ["RAM", "Storage", "GPU"],
        "Pengaruh (%)": [35, 25, 40]
    })

    st.bar_chart(chart_df.set_index("Fitur"))

    col1, col2 = st.columns(2)
    col1.button("⬅️ Kembali", on_click=prev_slide)
    col2.button("➡️ Lanjut ke Slide 4", on_click=next_slide)


# -------------------------------
# SLIDE 4 — FORM PREDIKSI
# -------------------------------
elif st.session_state.slide == 4:
    st.title("💻 Prediksi Harga Laptop")

    st.write("Masukkan spesifikasi laptop untuk menghitung harga perkiraan.")

    ram = st.slider("RAM (GB)", 4, 64, 8)
    storage = st.slider("Storage (GB)", 128, 2048, 512)
    gpu = st.slider("GPU Score (1–10)", 1, 10, 5)

    if st.button("Prediksi Harga"):
        pred = dummy_predict(ram, storage, gpu)
        st.success(f"💰 Perkiraan Harga Laptop: **Rp {pred:,.0f}**")

    st.button("⬅️ Kembali", on_click=prev_slide)
