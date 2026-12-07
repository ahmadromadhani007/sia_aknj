import streamlit as st
import pandas as pd

st.title('SELAMAT BELAJAR STREAMLIT')
st.write(1234)
st.write(pd.DataFrame({
    'kolom pertama': [1,2,3,4],
    'kolom kedua': [10,20,30,40]
}))