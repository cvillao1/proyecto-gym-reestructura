import streamlit as st
import pandas as pd
from ..db.config import get_connection

def mostrar_bitacora():
    if "rol" not in st.session_state or st.session_state.rol != "admin":
        st.error("Acceso denegado. Solo el administrador puede ver la bitácora.")
        return

    st.title("📋 Bitácora de Auditoría")
    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM bitacora ORDER BY hora_ingreso DESC")
        rows = cur.fetchall()
        cols = [desc[0] for desc in cur.description]
        df = pd.DataFrame(rows, columns=cols)
        st.dataframe(df, use_container_width=True)

