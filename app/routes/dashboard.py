
import streamlit as st
from config import get_connection
import pandas as pd

def mostrar_dash():
    st.title("📋 Rutinas Asignadas a Clientes")
    st.markdown("---")

    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""
                SELECT r.id_rutina, c.nombre AS cliente, e.nombre AS entrenador, r.objetivo, r.fecha_asignacion
                FROM rutinas r
                JOIN clientes c ON r.id_cliente = c.id_cliente
                JOIN entrenadores t ON r.id_entrenador = t.id_entrenador
                JOIN empleados e ON t.id_entrenador = e.id_empleado
                ORDER BY r.id_rutina ASC
            """)
            datos = cur.fetchall()
            columnas = [desc[0] for desc in cur.description]
            df = pd.DataFrame(datos, columns=columnas)

            st.dataframe(df, use_container_width=True)
    except Exception as e:
        st.error(f"Error al obtener rutinas: {e}")
