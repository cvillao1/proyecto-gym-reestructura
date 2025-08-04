import streamlit as st
import pandas as pd
from math import ceil
from config import get_connection

def mostrar_buscador_con_paginacion():
    st.title("📆 Asistencias a Clases")

    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""
                SELECT a.id_asistencia, c.nombre AS cliente, cl.nombre_clase, a.fecha
                FROM asistencias_clases a
                JOIN clientes c ON a.id_cliente = c.id_cliente
                JOIN clases cl ON a.id_clase = cl.id_clase
                ORDER BY a.id_asistencia ASC
            """)
            datos = cur.fetchall()
            columnas = [desc[0] for desc in cur.description]
            df = pd.DataFrame(datos, columns=columnas)

            if df.empty:
                st.warning("⚠️ No hay asistencias registradas.")
                return

            # Filtros
            with st.expander("🔍 Filtros"):
                col1, col2 = st.columns(2)
                filtro_cliente = col1.text_input("Buscar por nombre de cliente:")
                filtro_clase = col2.text_input("Buscar por nombre de clase:")

                if filtro_cliente:
                    df = df[df["cliente"].str.lower().str.contains(filtro_cliente.lower())]
                if filtro_clase:
                    df = df[df["nombre_clase"].str.lower().str.contains(filtro_clase.lower())]

            if df.empty:
                st.warning("🔎 No se encontraron resultados con esos filtros.")
                return

            # Paginación segura
            items_por_pagina = 10
            total_paginas = ceil(len(df) / items_por_pagina)

            pagina = st.number_input("Página:", min_value=1, max_value=max(total_paginas, 1), value=1)

            inicio = (pagina - 1) * items_por_pagina
            fin = inicio + items_por_pagina
            df_pagina = df.iloc[inicio:fin]

            st.caption(f"Mostrando {len(df_pagina)} de {len(df)} asistencias encontradas")
            st.dataframe(df_pagina, use_container_width=True)

    except Exception as e:
        st.error(f"Error al cargar asistencias: {e}")
