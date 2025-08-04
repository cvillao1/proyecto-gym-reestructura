
import streamlit as st
import pandas as pd
from config import get_connection

def mostrar_buscador_proveedores():
    st.title("🔍 Buscar Clases del Gimnasio")

    with st.expander("Filtros de Búsqueda", expanded=True):
        col1, col2 = st.columns(2)

        with col1:
            busqueda_texto = st.text_input("Buscar por nombre de clase:")

        with col2:
            dia_filtro = st.text_input("Buscar por días (Ej: Lunes, Martes):")

    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT id_clase, nombre_clase, horario, dias FROM clases")
            datos = cur.fetchall()
            columnas = [desc[0] for desc in cur.description]
            df = pd.DataFrame(datos, columns=columnas)

            if busqueda_texto:
                df = df[df["nombre_clase"].str.lower().str.contains(busqueda_texto.lower())]
            if dia_filtro:
                df = df[df["dias"].str.lower().str.contains(dia_filtro.lower())]

            st.markdown(f"**{len(df)} resultados encontrados**")
            st.dataframe(df, use_container_width=True)
    except Exception as e:
        st.error(f"Error al buscar clases: {e}")
