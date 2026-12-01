from pathlib import Path
import pandas as pd
import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Kantin Insight | Dashboard Penjualan",
    page_icon="📊",
    layout="wide"
)

DATA_PATH = Path(__file__).parent / "data" / "data_penjualan.csv"

@st.cache_data
def load_data():
    """Membaca data transaksi dari file CSV."""
    data = pd.read_csv(DATA_PATH)
    data["tanggal"] = pd.to_datetime(data["tanggal"], errors="coerce")
    data["total"] = pd.to_numeric(data["total"], errors="coerce").fillna(0)
    data["jumlah"] = pd.to_numeric(data["jumlah"], errors="coerce").fillna(0)
    return data.dropna(subset=["tanggal"])

def rupiah(nilai):
    """Mengubah angka menjadi format rupiah."""
    return f"Rp {nilai:,.0f}".replace(",", ".")

# Memuat data
try:
    df = load_data()
except FileNotFoundError:
    st.error("File CSV tidak ditemukan. Pastikan data/data_penjualan.csv tersedia.")
    st.stop()

# Header
st.title("📊 Kantin Insight")
st.caption("Dashboard analisis penjualan kantin berdasarkan data transaksi.")
st.divider()

# Sidebar: filter data
st.sidebar.header("🔎 Filter Dashboard")
tanggal_min = df["tanggal"].min().date()
tanggal_max = df["tanggal"].max().date()

rentang_tanggal = st.sidebar.date_input(
    "Pilih rentang tanggal",
    value=(tanggal_min, tanggal_max),
    min_value=tanggal_min,
    max_value=tanggal_max
)

kategori_pilihan = st.sidebar.multiselect(
    "Pilih kategori",
    options=sorted(df["kategori"].dropna().unique()),
    default=sorted(df["kategori"].dropna().unique())
)

produk_pilihan = st.sidebar.multiselect(
    "Pilih produk",
    options=sorted(df["produk"].dropna().unique()),
    default=sorted(df["produk"].dropna().unique())
)

# Menerapkan filter
filtered = df.copy()
if isinstance(rentang_tanggal, tuple) and len(rentang_tanggal) == 2:
    awal, akhir = rentang_tanggal
    filtered = filtered[
        (filtered["tanggal"].dt.date >= awal) &
        (filtered["tanggal"].dt.date <= akhir)
    ]

filtered = filtered[
    filtered["kategori"].isin(kategori_pilihan) &
    filtered["produk"].isin(produk_pilihan)
]

if filtered.empty:
    st.warning("Tidak ada transaksi untuk filter yang dipilih. Silakan ubah filter.")
    st.stop()

# Metric / ringkasan
total_pendapatan = filtered["total"].sum()
total_transaksi = filtered["id_transaksi"].nunique()
total_produk = filtered["jumlah"].sum()

col1, col2, col3 = st.columns(3)
col1.metric("Total Pendapatan", rupiah(total_pendapatan))
col2.metric("Jumlah Transaksi", f"{total_transaksi:,}".replace(",", "."))
col3.metric("Produk Terjual", f"{total_produk:,}".replace(",", "."))

st.divider()

# Grafik penjualan harian
st.subheader("📈 Tren Pendapatan Harian")
penjualan_harian = (
    filtered.groupby(filtered["tanggal"].dt.date)["total"]
    .sum()
    .reset_index()
)
penjualan_harian.columns = ["Tanggal", "Pendapatan"]
st.line_chart(penjualan_harian, x="Tanggal", y="Pendapatan", use_container_width=True)

# Grafik kategori dan tabel
left, right = st.columns(2)

with left:
    st.subheader("Penjualan per Kategori")
    kategori_data = (
        filtered.groupby("kategori")["total"]
        .sum()
        .sort_values(ascending=False)
    )
    st.bar_chart(kategori_data, use_container_width=True)

with right:
    st.subheader("Produk Terlaris")
    produk_data = (
        filtered.groupby("produk")["jumlah"]
        .sum()
        .sort_values(ascending=False)
    )
    st.bar_chart(produk_data, use_container_width=True)

st.divider()
st.subheader("📋 Data Transaksi")
st.dataframe(
    filtered.sort_values("tanggal", ascending=False),
    use_container_width=True,
    hide_index=True
)

# Unduh data hasil filter
csv_hasil = filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Unduh data hasil filter (CSV)",
    data=csv_hasil,
    file_name="data_penjualan_terfilter.csv",
    mime="text/csv"
)

st.caption("Sumber: Dataset latihan penjualan kantin — 48 baris transaksi.")
