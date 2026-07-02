import streamlit as st

st.set_page_config(
    page_title="Dashboard Analisis Tren Perubahan Iklim",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.switch_page("pages/1_Dashboard.py")