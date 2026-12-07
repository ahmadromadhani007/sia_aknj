import pandas as pd
import streamlit as st
from datetime import date

def rp(x): 
    return "Rp " + f"{x:,.0f}".replace(",", ".")

st.title("SIA Mini: Piutang dan Umur Piutang")

# Blok 3: Upload dataset piutang
f = st.file_uploader("Upload dataset piutang (.xlsx)", type="xlsx")

if f is not None:
    df = pd.read_excel(f, sheet_name="Faktur")

    # Blok 4: Sisa Piutang dan Jatuh Tempo
    df["Sisa"] = df["Jumlah"] - df["Dibayar"]
    df["Tanggal"] = pd.to_datetime(df["Tanggal"]) # Pastikan format datetime
    df["Jatuh Tempo"] = df["Tanggal"] + pd.Timedelta(days=30)
    acuan = pd.Timestamp(st.date_input("Tanggal acuan", value=date(2026, 4, 30)))
    st.dataframe(df)

    # Blok 5: Hitung Umur Piutang
    aktif = df[df["Sisa"] > 0].copy()
    aktif["Terlambat"] = (acuan - aktif["Jatuh Tempo"]).dt.days
    aktif["Umur"] = pd.cut(
        aktif["Terlambat"], 
        bins=[-9999, 0, 30, 9999], 
        labels=["Belum jatuh tempo", "1-30 hari", "Lebih dari 30 hari"]
    )
    st.dataframe(aktif[["Faktur", "Pelanggan", "Sisa", "Terlambat", "Umur"]])

    # Blok 6: Rekap per Umur dan per Pelanggan
    rekap = aktif.groupby("Umur", observed=True)["Sisa"].sum()
    st.subheader("Piutang per Umur")
    st.table(rekap.map(rp))
    per_pel = aktif.groupby("Pelanggan")["Sisa"].sum().sort_values(ascending=False)
    st.bar_chart(per_pel)

    # Blok 7: Total dan Peringatan
    total = aktif["Sisa"].sum()
    st.metric("Total piutang", rp(total))
    lama = aktif.loc[aktif["Umur"] == "Lebih dari 30 hari", "Sisa"].sum()
    if lama > 0:
        st.warning("Piutang lebih dari 30 hari: " + rp(lama))
else:
    st.info("Silakan upload file Excel dataset piutang terlebih dahulu.")