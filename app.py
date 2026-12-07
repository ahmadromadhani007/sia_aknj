import pandas as pd
import streamlit as st

def rp(x): return "Rp " + f"{x:,.0f}".replace(",", ".")
st.title("SIA Mini: Laporan Keuangan")

f = st.file_uploader("Upload dataset (.xlsx)", type="xlsx")
if f is None:
    st.stop()
xls = pd.ExcelFile(f)
coa = pd.read_excel(xls, sheet_name="COA")
jurnal = pd.read_excel(xls, sheet_name="Jurnal")

jurnal = jurnal.merge(coa, on="Kode", how="left")
ns = jurnal.groupby(["Kode", "Nama Akun", "Kelompok"])[["Debit", "Kredit"]].sum().reset_index()
ns["Saldo"] = ns["Debit"] - ns["Kredit"]
st.subheader("Neraca Saldo")
st.dataframe(ns)

#Laba Rugi
pendapatan = -ns.loc[ns["Kelompok"] == "Pendapatan", "Saldo"].sum()
beban = ns.loc[ns["Kelompok"] == "Beban", "Saldo"].sum()
laba = pendapatan - beban
st.subheader("Laporan Laba Rugi")
st.metric("Laba Bersih", rp(laba))

#Posisi Keuangan
aset =ns.loc[ns["Kelompok"] == "Aset", "Saldo"].sum()
liabilitas = ns.loc[ns["Kelompok"] == "Liabilitas", "Saldo"].sum()
modal = -ns.loc[ns["Kelompok"] == "Ekuitas", "Saldo"].sum()
ekuitas = modal + laba
st.subheader("Laporan Posisi Keuangan")
st.table(pd.DataFrame({
    "Pos": ["Aset", "Liabilitas", "Ekuitas"], 
    "Jumlah": [rp(aset), rp(liabilitas), rp(ekuitas)]}))

#Grafik Laba Rugi
if aset == liabilitas + ekuitas:
    st.success("Seimbang: Aset = Liabilitas + Ekuitas")
else:
    st.error("Tidak Seimbang")
st.bar_chart(pd.Series({"Aset": aset, "Liabilitas": liabilitas, "Ekuitas": ekuitas}))