import streamlit as st

def mostrar_dashboard():

    st.sidebar.title("MENÚ EPIDEMIOLÓGICO")

    opcion = st.sidebar.radio(
        "Seleccione un módulo",
        [
            "Dashboard",
            "Curva epidemiológica",
            "Dengue",
            "Sarampión",
            "VIH",
            "Reportes"
        ]
    )

    st.title("VISOR EPIDEMIOLÓGICO")

    if opcion == "Dashboard":
        st.subheader("Panel principal epidemiológico")
        st.write("Bienvenido al sistema epidemiológico profesional")

    elif opcion == "Curva epidemiológica":
        st.subheader("Curva epidemiológica")
        st.write("Módulo en construcción")

    elif opcion == "Dengue":
        st.subheader("Vigilancia de Dengue")
        st.write("Módulo en construcción")

    elif opcion == "Sarampión":
        st.subheader("Vigilancia de Sarampión")
        st.write("Módulo en construcción")

    elif opcion == "VIH":
        st.subheader("Vigilancia VIH")
        st.write("Módulo en construcción")

    elif opcion == "Reportes":
        st.subheader("Sistema de reportes")
        st.write("Módulo en construcción")