import streamlit as st
from config import get_connection
import pandas as pd

def mostrar_membresias():
    st.title("💳 Gestión de Membresías")
    st.markdown("---")

    # Solo admin puede agregar
    if st.session_state.rol == "admin":
        with st.expander("➕ Agregar Nueva Membresía", expanded=False):
            with st.form(key="form_membresia"):
                tipo = st.text_input("Tipo de Membresía*", placeholder="Ej: Mensual")
                descripcion = st.text_area("Descripción")
                precio = st.number_input("Precio", min_value=0.0, step=0.01)
                duracion = st.number_input("Duración (días)", min_value=1)
                estado = st.selectbox("Estado", ["Activa", "Inactiva"])

                if st.form_submit_button("Guardar Membresía"):
                    if not tipo or not estado:
                        st.error("⚠️ Tipo y Estado son obligatorios.")
                    else:
                        try:
                            conn = get_connection()
                            with conn.cursor() as cur:
                                cur.execute("""
                                    INSERT INTO membresias (tipo, descripcion, precio, duracion_dias, estado)
                                    VALUES (%s, %s, %s, %s, %s)
                                """, (tipo, descripcion, precio, duracion, estado))
                                conn.commit()
                                st.success("Membresía registrada correctamente.")
                        except Exception as e:
                            st.error(f"Error al guardar membresía: {e}")

    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT id_membresia, tipo, precio, duracion_dias, estado FROM membresias ORDER BY id_membresia")
            datos = cur.fetchall()
            columnas = [desc[0] for desc in cur.description]
            df = pd.DataFrame(datos, columns=columnas)

            with st.expander("🔍 Filtros"):
                col1, col2 = st.columns(2)
                tipo_filtro = col1.selectbox("Filtrar por tipo", ["Todos"] + sorted(df["tipo"].unique()))
                estado_filtro = col2.selectbox("Filtrar por estado", ["Todos", "Activa", "Inactiva"])

                if tipo_filtro != "Todos":
                    df = df[df["tipo"] == tipo_filtro]
                if estado_filtro != "Todos":
                    df = df[df["estado"] == estado_filtro]

            st.dataframe(df, use_container_width=True)
    except Exception as e:
        st.error(f"Error al cargar membresías: {e}")
