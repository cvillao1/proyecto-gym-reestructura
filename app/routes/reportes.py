import streamlit as st
import pandas as pd
from config import get_connection

def mostrar_reportes():
    if "rol" not in st.session_state:
        st.error("⚠️ No has iniciado sesión.")
        return

    if st.session_state.rol == "invitado":
        st.error("🚫 Acceso denegado. Los invitados no pueden ver los reportes.")
        return

    st.title("📊 Reportes del Gimnasio")
    st.markdown("---")

    conn = get_connection()

    # Reporte 1: Clientes con membresía, estado y pagos
    st.subheader("🧾 Clientes y Membresías")

    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT 
                    c.nombre AS cliente,
                    m.tipo AS membresia,
                    m.estado,
                    m.precio,
                    p.fecha_pago,
                    p.metodo_pago
                FROM clientes c
                LEFT JOIN pagos p ON c.id_cliente = p.id_cliente
                LEFT JOIN membresias m ON p.id_membresia = m.id_membresia
                ORDER BY cliente
            """)
            data1 = cur.fetchall()
            cols1 = [desc[0] for desc in cur.description]
            df1 = pd.DataFrame(data1, columns=cols1)
            st.dataframe(df1, use_container_width=True)

            csv1 = df1.to_csv(index=False).encode("utf-8")
            st.download_button("⬇️ Descargar CSV", csv1, file_name="clientes_membresias.csv", mime="text/csv")

    except Exception as e:
        st.error(f"Error en reporte 1: {e}")

    st.markdown("---")

    # Reporte 2: Asistencias con nombre cliente, clase, entrenador
    st.subheader("📅 Asistencias Detalladas")

    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT 
                    a.fecha,
                    c.nombre AS cliente,
                    cl.nombre_clase,
                    e.nombre AS entrenador
                FROM asistencias_clases a
                JOIN clientes c ON a.id_cliente = c.id_cliente
                JOIN clases cl ON a.id_clase = cl.id_clase
                JOIN entrenadores t ON cl.id_entrenador = t.id_entrenador
                JOIN empleados e ON t.id_entrenador = e.id_empleado
                ORDER BY a.fecha DESC
            """)
            data2 = cur.fetchall()
            cols2 = [desc[0] for desc in cur.description]
            df2 = pd.DataFrame(data2, columns=cols2)
            st.dataframe(df2, use_container_width=True)

            csv2 = df2.to_csv(index=False).encode("utf-8")
            st.download_button("⬇️ Descargar CSV", csv2, file_name="asistencias_detalladas.csv", mime="text/csv")

    except Exception as e:
        st.error(f"Error en reporte 2: {e}")
