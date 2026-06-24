import streamlit as st
import pandas as pd

# ============================================
# CONTOH DASHBOARD SEDERHANA - STREAMLIT
# Topik: Indeks Persepsi Korupsi (IPK) Indonesia
# Sumber data: Transparency International (CPI)
# Skala: 0 (sangat korup) - 100 (sangat bersih)
# ============================================

st.set_page_config(page_title="Dashboard IPK Indonesia", layout="wide")

# ---------- 1. JUDUL DASHBOARD ----------
st.title("📊 Dashboard Indeks Persepsi Korupsi (IPK) Indonesia")
st.write("Skor IPK Indonesia 10 tahun terakhir — Sumber: Transparency International")

# ---------- 2. DATA ASLI (BUKAN DUMMY) ----------
# Catatan: skor dan peringkat ini berdasarkan publikasi resmi Transparency International.
# Jumlah negara yang disurvei berubah tiap tahun, jadi peringkat tidak selalu
# bisa dibandingkan apple-to-apple antar tahun.
data = {
    "Tahun": [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025],
    "Skor_IPK": [37, 37, 38, 40, 37, 38, 34, 34, 37, 34],
}
df = pd.DataFrame(data)

# ---------- 3. SIDEBAR (FILTER INTERAKTIF) ----------
st.sidebar.header("🔍 Filter Data")

tahun_pilihan = st.sidebar.slider(
    "Pilih Rentang Tahun:",
    min_value=int(df["Tahun"].min()),
    max_value=int(df["Tahun"].max()),
    value=(int(df["Tahun"].min()), int(df["Tahun"].max()))
)

df_filtered = df[
    (df["Tahun"] >= tahun_pilihan[0]) & (df["Tahun"] <= tahun_pilihan[1])
]

# ---------- 4. RINGKASAN ANGKA (METRIC CARDS) ----------
col1, col2, col3 = st.columns(3)
col1.metric("Skor Tertinggi", f"{df_filtered['Skor_IPK'].max()}")
col2.metric("Skor Terendah", f"{df_filtered['Skor_IPK'].min()}")
col3.metric("Skor Terbaru", f"{df_filtered['Skor_IPK'].iloc[-1]}")

st.divider()

# ---------- 5. GRAFIK TREN ----------
st.subheader("Tren Skor IPK Indonesia per Tahun")
st.line_chart(df_filtered.set_index("Tahun")["Skor_IPK"])

st.caption(
    "Skala 0–100: makin tinggi skor, makin rendah persepsi korupsi sektor publik. "
    "Skor tertinggi Indonesia dalam 10 tahun terakhir terjadi pada 2019 (40 poin)."
)

# ---------- 6. TABEL DATA ----------
st.subheader("Tabel Data (sesuai filter)")
st.dataframe(df_filtered, use_container_width=True)

# ---------- 7. CATATAN / STORYTELLING ----------
st.info(
    "💡 Insight: Bagian ini bisa diisi penjelasan naratif kalian, misalnya "
    "kenapa skor sempat anjlok ke 34 pada 2022–2023, lalu naik lagi ke 37 "
    "pada 2024 sebelum turun lagi ke 34 pada 2025, dan kaitkan dengan "
    "peristiwa atau kebijakan terkait pemberantasan korupsi di tahun-tahun tersebut."
)

st.caption("Sumber data: Transparency International, Corruption Perceptions Index (CPI/IPK)")