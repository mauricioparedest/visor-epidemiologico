import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Visor Epidemiológico",
    layout="wide"
)

st.title("VISOR EPIDEMIOLÓGICO")

st.sidebar.title("MENÚ EPIDEMIOLÓGICO")

modulo = st.sidebar.radio(
    "Seleccione un módulo",
    [
        "Panel",
        "Carga de datos",
        "Análisis",
        "Curva epidemiológica",
        "Reportes"
    ]
)

# ==========================
# PANEL PRINCIPAL
# ==========================

if modulo == "Panel":

    st.header("Panel principal epidemiológico")
    st.write("Bienvenido al sistema epidemiológico profesional")

# ==========================
# CARGA DE DATOS
# ==========================

elif modulo == "Carga de datos":

    st.header("Carga de bases epidemiológicas")

    archivo = st.file_uploader(
        "Suba archivo Excel o CSV",
        type=["xlsx", "csv"]
    )

    if archivo is not None:

        try:

            if archivo.name.endswith(".csv"):
                df = pd.read_csv(archivo)

            else:
                df = pd.read_excel(archivo)

            st.success("Archivo cargado correctamente")

            st.write("Dimensiones de la base:")
            st.write(df.shape)

            st.write("Vista previa:")
            st.dataframe(df)

        except Exception as e:

            st.error(f"Error al cargar archivo: {e}")

# ==========================
# ANÁLISIS
# ==========================

elif modulo == "Análisis":

    st.header("Análisis epidemiológico")

    st.info("Próximamente análisis avanzado")

# ==========================
# CURVA
# ==========================

elif modulo == "Curva epidemiológica":

    st.header("Curva epidemiológica")

    st.info("Próximamente")

# ==========================
# REPORTES
# ==========================

elif modulo == "Reportes":

    st.header("Reportes automáticos")

    st.info("Próximamente")