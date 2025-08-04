import streamlit as st
import pandas as pd
from config import get_connection

def mostrar_proveedores():
    st.title("🏋️ Gestión de Entrenadores")
    st.markdown("---")

    # Solo admin puede agregar
    if st.session_state.rol == "admin":
        with st.expander("➕ Agregar Entrenador", expanded=False):
            with st.form(key="form_entrenador"):
                nombre = st.text_input("Nombre del Entrenador*", placeholder="Ej: Daniel Ríos")
                cedula = st.text_input("Cédula*", placeholder="Ej: 1309988776")
                especialidad = st.text_input("Especialidad", placeholder="Ej: Cardio, Pesas")
                if st.form_submit_button("Guardar Entrenador"):
                    if not nombre or not cedula:
                        st.error("⚠️ Los campos marcados con * son obligatorios.")
                    else:
                        try:
                            conn = get_connection()
                            with conn.cursor() as cur:
                                cur.execute("""
                                    INSERT INTO empleados (nombre, cedula, cargo)
                                    VALUES (%s, %s, 'Entrenador')
                                    RETURNING id_empleado
                                """, (nombre, cedula))
                                id_empleado = cur.fetchone()[0]
                                cur.execute("""
                                    INSERT INTO entrenadores (id_entrenador, especialidad)
                                    VALUES (%s, %s)
                                """, (id_empleado, especialidad))
                                conn.commit()
                                st.success("Entrenador registrado correctamente.")
                        except Exception as e:
                            st.error(f"Error al registrar: {e}")

    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""
                SELECT e.id_empleado, e.nombre, e.cedula, t.especialidad
                FROM empleados e
                JOIN entrenadores t ON e.id_empleado = t.id_entrenador
                ORDER BY e.id_empleado
            """)
            datos = cur.fetchall()
            columnas = [desc[0] for desc in cur.description]
            df = pd.DataFrame(datos, columns=columnas)

            with st.expander("🔍 Filtros"):
                col1, col2 = st.columns(2)
                filtro_nombre = col1.text_input("Buscar por nombre del entrenador")
                filtro_especialidad = col2.selectbox("Filtrar por especialidad", ["Todas"] + sorted(df["especialidad"].dropna().unique()))

                if filtro_nombre:
                    df = df[df["nombre"].str.lower().str.contains(filtro_nombre.lower())]
                if filtro_especialidad != "Todas":
                    df = df[df["especialidad"] == filtro_especialidad]

            st.dataframe(df, use_container_width=True)
    except Exception as e:
        st.error(f"Error al mostrar entrenadores: {e}")
