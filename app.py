import streamlit as st
import pandas as pd

# Konfigurasi Halaman
st.set_page_config(page_title="Dashboard Skor Futsal Kelas", layout="wide")

st.title("⚽ Dashboard Skor Tim Futsal Kelas")
st.write("Rekapitulasi hasil pertandingan dan produktivitas gol antar kelas.")

# 1. Load Data CSV
df = pd.read_csv("skor_tim_futsal.csv")

# 2. Filter di Sidebar (Syarat Minimal)
st.sidebar.header("Filter Data")
pilih_tim = st.sidebar.multiselect(
    "Pilih Tim Utama:",
    options=df["Tim_Utama"].unique(),
    default=df["Tim_Utama"].unique()
)

pilih_babak = st.sidebar.multiselect(
    "Pilih Babak Pertandingan:",
    options=df["Babak"].unique(),
    default=df["Babak"].unique()
)

# Terapkan filter
df_filtered = df[(df["Tim_Utama"].isin(pilih_tim)) & (df["Babak"].isin(pilih_babak))]

# 3. 2 Metric Utama (Syarat Minimal)
col1, col2 = st.columns(2)
with col1:
    total_main = len(df_filtered)
    st.metric(label="Total Pertandingan", value=f"{total_main} Laga")

with col2:
    total_gol = df_filtered["Skor_Tim"].sum()
    st.metric(label="Total Gol Dicetak", value=f"{total_gol} Gol")

st.divider()

# 4. 1 Grafik Visualisasi (Syarat Minimal)
st.subheader("📊 Grafik Total Gol per Tim Utama")
gol_per_tim = df_filtered.groupby("Tim_Utama")["Skor_Tim"].sum()
st.bar_chart(gol_per_tim)

# Tampilkan Tabel Data
st.subheader("📋 Data Pertandingan")
st.dataframe(df_filtered, use_container_width=True)
