# Kerangka aplikasi
import pandas as pd
import streamlit as st

def rp(x): return "Rp " + f"{x:,.0f}".replace(",", ".")
st.title("SIA Mini: Hutang Usaha dan Kartu Stok")

# Upload dataset hutang
f = st.file_uploader("Upload File Hutang", type=["xlsx", "xls"])
if f is None:
    st.stop()
xls = pd.ExcelFile(f)
beli = pd.read_excel(xls, sheet_name="Pembelian")
stok = pd.read_excel(xls, sheet_name="Stok")

# Utang usaha per Pemasok
beli["Sisa"] = beli["Jumlah"] - beli["Dibayar"]
utang = beli.groupby("Pemasok")["Sisa"].sum().sort_values(ascending=False)
st.subheader("Utang Usaha per Pemasok:")
st.table(utang.map(rp))
st.metric("Total Utang Usaha", rp(utang.sum()))

# Kartu stok, Barang masuk dan keluar
qty, nilai, hpp, baris = 0, 0, 0, []
for _, r in stok.iterrows():
    if r ["Transaksi"] == "Masuk":
        qty += r["Qty"]
        nilai += r["Qty"] * r["Harga"]
    else:
        keluar = r["Qty"] * (nilai / qty)
        qty -= r["Qty"]
        nilai -= keluar
        hpp += keluar
    baris.append([r["Tanggal"], r["Transaksi"], r["Qty"], qty, nilai])

# Tampilkan Kartu Stok dan ringkasan
kartu = pd.DataFrame(baris, columns=["Tanggal", "Transaksi", "Qty", "Saldo Qty", "Saldo Nilai"])
st.subheader("Kartu Stok (Rata-rata)")
st.dataframe(kartu)
st.metric("Sisa stok", int(qty))
st.metric("Nilai stok", rp(nilai))
st.metric("Total pokok keluar", rp(hpp))