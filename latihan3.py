import streamlit as st
import pandas as pd
import numpy as np
chart_data = pd.DataFrame(
    np.random.randn(5,3),
    columns=['Kolom1','Kolom2','Kolom3'])
st.table(chart_data)
st.area_chart(chart_data)