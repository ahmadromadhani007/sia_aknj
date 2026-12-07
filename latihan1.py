import pandas as pd
import streamlit as st

st.write("Hello World!")

uploaded_file = st.file_uploader("Upload File Excel SIA", type=["xlsx"])

if uploaded_file is not None:
    xls = pd.ExcelFile(uploaded_file)
    coa = pd.read_excel(xls, sheet_name="coa")
    jurnal = pd.read_excel(xls, sheet_name="jurnal")
    
    # Baris merge WAJIB menjorok ke dalam (di dalam blok if)
    jurnal = jurnal.merge(coa, on="Kode", how="left")
    st.dataframe(jurnal)

if uploaded_file is not None:
    xls = pd.ExcelFile(uploaded_file)
    
    # Petakan nama sheet ke huruf kecil & hapus spasi berlebih
    sheet_map = {name.strip().lower(): name for name in xls.sheet_names}
    
    if "coa" in sheet_map and "jurnal" in sheet_map:
        coa = pd.read_excel(xls, sheet_name=sheet_map["coa"])
        jurnal = pd.read_excel(xls, sheet_name=sheet_map["jurnal"])
        jurnal = jurnal.merge(coa, on="Kode", how="left")
        st.dataframe(jurnal)
    else:
        st.error(f"Nama sheet di Excel salah! Sheet yang terbaca: {xls.sheet_names}. Harus ada 'coa' dan 'jurnal'.")