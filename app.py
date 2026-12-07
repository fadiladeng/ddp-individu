import pandas as pd
import streamlit as st
from pathlib import Path

st.title("Dashboard Skor Futsal")

# Membaca CSV dari folder yang sama
BASE_DIR = Path(__file__).resolve().parent
df = pd.read_csv(BASE_DIR / "data_skor_futsal_20.csv")

# Filter berdasarkan tim
tim = st.sidebar.selectbox(
    "Pilih Tim",
    df["tim"].unique()
)

data = df[df["tim"] == tim]

# Statistik
kol1, kol2 = st.columns(2)

kol1.metric("Jumlah Pertandingan", len(data))

total_gol = data["gol"].sum()
kol2.metric("Total Gol", total_gol)

rata = round(data["gol"].mean(), 1)
st.metric("Rata-rata Gol", rata)

# Tabel dan Grafik
tab1, tab2 = st.tabs(["Tabel", "Grafik"])

with tab1:
    st.dataframe(data)

with tab2:
    st.bar_chart(data, x="pertandingan", y="gol")