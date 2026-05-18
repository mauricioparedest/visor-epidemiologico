
import streamlit as st
import pandas as pd

# =====================================================
# CONFIGURACIÓN GENERAL
# =====================================================

st.set_page_config(
    page_title="Vigilancia Epidemiológica",
    layout="wide"
)

# =====================================================
# ESTILOS
# =====================================================

st.markdown("""
<style>

.main {
    background-color: #0b1120;
    color: white;
}

h1, h2, h3 {
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #1e1e2f;
}

section[data-testid="stSidebar"] * {
    color: white;
}

div[data-testid="metric-container"] {
    background-color: #111827;
    border: 1px solid #374151;
    padding: 20px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# TÍTULO
# =====================================================

st.title(
    "Vigilancia de Eventos de Notificación Inmediata"
)

# =====================================================
# PANEL LATERAL
# =====================================================

st.sidebar.title("Panel de filtros")

archivo = st.sidebar.file_uploader(
    "Cargar base de datos",
    type=["xlsx", "csv"]
)

# =====================================================
# SI NO EXISTE ARCHIVO
# =====================================================

if archivo is None:

    st.info(
        "Por favor cargue una base de datos."
    )

# =====================================================
# SI EXISTE ARCHIVO
# =====================================================

else:

    # =================================================
    # LEER BASE
    # =================================================

    if archivo.name.endswith(".csv"):

        df_original = pd.read_csv(archivo)

    else:

        df_original = pd.read_excel(archivo)

    # =================================================
    # LIMPIAR COLUMNAS
    # =================================================

    df_original.columns = (
        df_original.columns
        .str.strip()
    )

    # =================================================
    # VARIABLES
    # =================================================

    columna_evento = None
    columna_evento_inicial = None
    columna_anio = None
    columna_provincia = None
    columna_canton = None
    columna_semana = None
    columna_clasificacion = None
    columna_estado = None
    columna_fecha = None

    # =================================================
    # DETECTAR COLUMNAS
    # =================================================

    for col in df_original.columns:

        nombre = col.lower()

        # =================================================
        # DIAGNÓSTICO FINAL
        # =================================================

        if (
            "diagnostico final" in nombre
            or "diagnóstico final" in nombre
        ):

            columna_evento = col

        # =================================================
        # DIAGNÓSTICO INICIAL
        # =================================================

        if (
            "diagnostico inicial" in nombre
            or "diagnóstico inicial" in nombre
        ):

            columna_evento_inicial = col

        # =================================================
        # FECHA
        # =================================================

        if (
            "fecha" in nombre
            or "fec" in nombre
        ):

            columna_fecha = col

        # =================================================
        # PROVINCIA
        # =================================================

        if "prov" in nombre:

            columna_provincia = col

        # =================================================
        # CANTÓN
        # =================================================

        if "canton" in nombre:

            columna_canton = col

        # =================================================
        # AÑO
        # =================================================

        if (
            "anio" in nombre
            or "año" in nombre
        ):

            columna_anio = col

        # =================================================
        # SEMANA
        # =================================================

        if "semana" in nombre:

            columna_semana = col

        # =================================================
        # CLASIFICACIÓN
        # =================================================

        if (
            "clasificacion" in nombre
            or "clasificación" in nombre
        ):

            columna_clasificacion = col

        # =================================================
        # ESTADO
        # =================================================

        if (
            "estado" in nombre
            or "defuncion" in nombre
            or "condicion" in nombre
        ):

            columna_estado = col

    # =================================================
    # CONVERTIR FECHA
    # =================================================

    if columna_fecha is not None:

        df_original[columna_fecha] = pd.to_datetime(
            df_original[columna_fecha],
            errors="coerce"
        )

    # =================================================
    # CREAR AÑO
    # =================================================

    if (
        columna_anio is None
        and columna_fecha is not None
    ):

        df_original["AÑO"] = (
            df_original[columna_fecha]
            .dt.year
        )

        columna_anio = "AÑO"

    # =================================================
    # CREAR SEMANA
    # =================================================

    if (
        columna_semana is None
        and columna_fecha is not None
    ):

        df_original["SEMANA_EPIDEMIOLOGICA"] = (

            df_original[columna_fecha]
            .dt.isocalendar()
            .week

        )

        columna_semana = "SEMANA_EPIDEMIOLOGICA"

    # =================================================
    # BASE TOTAL 2026
    # SIN FILTROS
    # =================================================

    df_total_2026 = df_original.copy()

    if columna_anio is not None:

        df_total_2026 = df_total_2026[
            df_total_2026[columna_anio] == 2026
        ]

    # =================================================
    # BASE FILTRADA
    # =================================================

    df = df_original.copy()

    # =================================================
    # FILTRO PROVINCIA
    # =================================================

    if columna_provincia is not None:

        provincias = sorted(
            df[columna_provincia]
            .dropna()
            .astype(str)
            .unique()
        )

        provincia = st.sidebar.selectbox(
            "Provincia",
            ["Todas"] + provincias
        )

        if provincia != "Todas":

            df = df[
                df[columna_provincia]
                .astype(str) == provincia
            ]

    # =================================================
    # FILTRO CANTÓN
    # =================================================

    if columna_canton is not None:

        cantones = sorted(
            df[columna_canton]
            .dropna()
            .astype(str)
            .unique()
        )

        canton = st.sidebar.selectbox(
            "Cantón",
            ["Todos"] + cantones
        )

        if canton != "Todos":

            df = df[
                df[columna_canton]
                .astype(str) == canton
            ]

    # =================================================
    # FILTRO AÑO
    # =================================================

    if columna_anio is not None:

        anios = sorted(
            df[columna_anio]
            .dropna()
            .astype(int)
            .unique()
        )

        anio = st.sidebar.selectbox(
            "Año",
            ["Todos"] + [str(x) for x in anios]
        )

        if anio != "Todos":

            df = df[
                df[columna_anio] == int(anio)
            ]

    # =================================================
    # FILTRO SEMANA
    # =================================================

    if columna_semana is not None:

        semanas = sorted(
            df[columna_semana]
            .dropna()
            .astype(int)
            .unique()
        )

        semana = st.sidebar.selectbox(
            "Semana epidemiológica",
            ["Todas"] + [str(x) for x in semanas]
        )

        if semana != "Todas":

            df = df[
                df[columna_semana] == int(semana)
            ]

    # =================================================
    # FILTRO DIAGNÓSTICO FINAL
    # =================================================

    diagnostico = "Todos"

    if columna_evento is not None:

        eventos = sorted(
            df[columna_evento]
            .dropna()
            .astype(str)
            .unique()
        )

        diagnostico = st.sidebar.selectbox(
            "Diagnóstico final",
            ["Todos"] + eventos
        )

        if diagnostico != "Todos":

            df = df[
                df[columna_evento]
                .astype(str) == diagnostico
            ]

    # =================================================
    # BOTÓN INFORME
    # =================================================

    st.sidebar.download_button(
        label="📥 Descargar informe",
        data="Próximamente disponible",
        file_name="informe_epidemiologico.txt"
    )

    # =================================================
    # TABLA COMPARATIVA
    # =================================================

    st.markdown("---")

    st.subheader(
        "Diagnósticos finales comparativos por año"
    )

    if (
        columna_evento is not None
        and columna_anio is not None
    ):

        tabla = pd.crosstab(
            df[columna_evento],
            df[columna_anio]
        )

        tabla["TOTAL"] = tabla.sum(axis=1)

        tabla = tabla.sort_values(
            by="TOTAL",
            ascending=False
        )

        st.dataframe(
            tabla,
            use_container_width=True,
            height=600
        )

    # =================================================
    # INDICADORES GENERALES 2026
    # SIN FILTROS
    # =================================================

    sospechosos = len(df_total_2026)

    # =================================================
    # CONFIRMADOS
    # =================================================

    confirmados = 0

    if columna_clasificacion is not None:

        confirmados = len(

            df_total_2026[
                df_total_2026[columna_clasificacion]
                .astype(str)
                .str.upper()
                .str.contains(
                    "CONFIRM|POSITIVO|RIESGO",
                    na=False
                )
            ]

        )

    # =================================================
    # VIVOS
    # =================================================

    vivos = 0

    if columna_estado is not None:

        vivos = len(

            df_total_2026[
                df_total_2026[columna_estado]
                .astype(str)
                .str.upper()
                .str.contains(
                    "VIVO",
                    na=False
                )
            ]

        )

    # =================================================
    # MUERTOS
    # =================================================

    muertos = 0

    if columna_estado is not None:

        muertos = len(

            df_total_2026[
                df_total_2026[columna_estado]
                .astype(str)
                .str.upper()
                .str.contains(
                    "MUER|FALLE",
                    na=False
                )
            ]

        )

    # =================================================
    # PORCENTAJES
    # =================================================

    if sospechosos > 0:

        porcentaje_confirmados = round(
            (confirmados / sospechosos) * 100,
            1
        )

        porcentaje_vivos = round(
            (vivos / sospechosos) * 100,
            1
        )

        porcentaje_muertos = round(
            (muertos / sospechosos) * 100,
            1
        )

    else:

        porcentaje_confirmados = 0
        porcentaje_vivos = 0
        porcentaje_muertos = 0

    # =================================================
    # EVENTOS EPIDEMIOLÓGICOS
    # =================================================

    st.markdown("---")

    st.subheader(
        "Eventos Epidemiológicos 2026"
    )

    if diagnostico != "Todos":

        col1, col2, col3, col4, col5 = st.columns(
            [1, 1, 1, 1, 1.8]
        )

    else:

        col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Casos sospechosos",
        sospechosos
    )

    col2.metric(
        "Casos confirmados",
        confirmados,
        f"{porcentaje_confirmados}%"
    )

    col3.metric(
        "Casos vivos",
        vivos,
        f"{porcentaje_vivos}%"
    )

    col4.metric(
        "Casos muertos",
        muertos,
        f"{porcentaje_muertos}%"
    )

    # =================================================
    # ÚLTIMO REPORTE
    # =================================================

    ultima_fecha = None

    if columna_fecha is not None:

        ultima_fecha = (
            df_total_2026[columna_fecha]
            .max()
        )

    if diagnostico != "Todos":

        fecha_texto = "No disponible"

        if ultima_fecha is not None:

            fecha_texto = (
                ultima_fecha
                .strftime("%d-%m-%Y")
            )

        col5.metric(
            "Último reporte",
            fecha_texto
        )

    # =================================================
    # TABLA ÚLTIMOS 7 DÍAS
    # =================================================

    st.markdown("---")

    st.subheader(
        "Diagnósticos iniciales reportados últimos 7 días - 2026"
    )

    if (
        columna_evento_inicial is not None
        and columna_fecha is not None
    ):

        try:

            # =========================================
            # ÚLTIMA FECHA
            # =========================================

            ultima_fecha = (
                df_total_2026[columna_fecha]
                .max()
            )

            # =========================================
            # FECHA INICIO
            # =========================================

            fecha_inicio = (
                ultima_fecha
                - pd.Timedelta(days=7)
            )

            # =========================================
            # FILTRAR ÚLTIMOS 7 DÍAS
            # =========================================

            df_ultima_semana = df_total_2026[

                (
                    df_total_2026[columna_fecha]
                    >= fecha_inicio
                )

                &

                (
                    df_total_2026[columna_fecha]
                    <= ultima_fecha
                )

            ]

            # =========================================
            # TABLA
            # =========================================

            tabla_semana = (

                df_ultima_semana[[
                    columna_fecha,
                    columna_evento_inicial
                ]]

                .copy()

            )

            # =========================================
            # FORMATEAR FECHA
            # =========================================

            tabla_semana[columna_fecha] = (

                tabla_semana[columna_fecha]
                .dt.strftime("%d-%m-%Y")

            )

            # =========================================
            # RENOMBRAR COLUMNAS
            # =========================================

            tabla_semana.columns = [
                "Fecha de notificación",
                "Diagnóstico inicial"
            ]

            # =========================================
            # ORDENAR
            # =========================================

            tabla_semana = tabla_semana.sort_values(
                by="Fecha de notificación",
                ascending=False
            )

            # =========================================
            # INFORMACIÓN
            # =========================================

            st.info(
                f"""
Última fecha cargada:
{ultima_fecha.strftime('%d-%m-%Y')}

Periodo analizado:
{fecha_inicio.strftime('%d-%m-%Y')}
al
{ultima_fecha.strftime('%d-%m-%Y')}
"""
            )

            # =========================================
            # MOSTRAR TABLA
            # =========================================

            st.dataframe(
                tabla_semana,
                use_container_width=True,
                height=500
            )

        except:

            st.warning(
                "No se pudo generar la tabla."
            )

    else:

        st.warning(
            "No se detectó diagnóstico inicial o fecha."
        )