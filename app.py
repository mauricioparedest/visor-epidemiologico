import streamlit as st

from modulos.interfaz.dashboard import mostrar_dashboard

st.set_page_config(
    page_title="Visor Epidemiológico",
    layout="wide"
)

mostrar_dashboard()