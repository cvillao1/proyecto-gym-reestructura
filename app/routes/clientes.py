import streamlit as st
from config import get_connection
from utils import registrar_bitacora
import pandas as pd

def mostrar_cliente():
    st.title("👥 Gestión de Clientes del Gimnasio")
    st.markdown("---")

    rol_actual = st.session_state.get("rol", "invitado")

    # Solo admin y usuario pueden agregar
    if rol_actual in ["admin", "usuario"]:
        with st.expander("➕ Agregar Nuevo Cliente", expanded=False):
            with st.form(key="form_Clientes"):
                nombre = st.text_input("Nombre Completo*", placeholder="Ej: Juan Pérez")
                cedula = st.text_input("Cédula*", placeholder="Ej: 1301123456")
                telefono = st.text_input("Teléfono", placeholder="0991234567")
                correo = st.text_input("Correo Electrónico", placeholder="Ej: juan@email.com")
                fecha_nacimiento = st.date_input("Fecha de Nacimiento")

                if st.form_submit_button("Guardar Cliente"):
                    if not nombre or not cedula:
                        st.error("⚠️ Nombre y cédula son obligatorios.")
                    else:
                        try:
                            conn = get_connection()
                            with conn.cursor() as cur:
                                cur.execute("""
                                    INSERT INTO clientes (nombre, cedula, telefono, correo, fecha_nacimiento)
                                    VALUES (%s, %s, %s, %s, %s)
                                """, (nombre, cedula, telefono, correo, fecha_nacimiento))
                                conn.commit()

                                registrar_bitacora(
                                    st.session_state.usuario,
                                    "clientes",
                                    "INSERT",
                                    f"Se agregó cliente: {nombre} con cédula {cedula}"
                                )

                                st.success(f"Cliente {nombre} registrado correctamente.")
                        except Exception as e:
                            st.error(f"Error: {e}")
    else:
        st.info("🔒 El rol 'invitado' no puede registrar nuevos clientes.")

    st.markdown("### 📋 Listado de Clientes")

    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""
        SELECT DISTINCT ON (c.id_cliente)
            c.id_cliente, c.nombre, c.cedula, c.telefono, c.correo,
            m.tipo AS tipo_membresia,
            m.estado AS estado_membresia
        FROM clientes c
        LEFT JOIN pagos p ON c.id_cliente = p.id_cliente
        LEFT JOIN membresias m ON p.id_membresia = m.id_membresia
        ORDER BY c.id_cliente, p.fecha_pago DESC

            """)
            registros = cur.fetchall()
            columnas = [desc[0] for desc in cur.description]
            df = pd.DataFrame(registros, columns=columnas)

            with st.expander("🔍 Filtros"):
                col1, col2 = st.columns(2)
                nombre_busqueda = col1.text_input("Buscar por nombre")
                estado_busqueda = col2.selectbox("Estado de membresía", ["Todos", "Activa", "Inactiva", "Sin estado"])

                if nombre_busqueda:
                    df = df[df["nombre"].str.lower().str.contains(nombre_busqueda.lower())]
                if estado_busqueda != "Todos":
                    df = df[df["estado_membresia"] == estado_busqueda]

            st.dataframe(df, use_container_width=True)

            # Solo permitir eliminar clientes al rol admin
            if rol_actual == "admin":
                with st.expander("🗑️ Eliminar Cliente"):
                    id_borrar = st.number_input("ID del cliente a eliminar", min_value=1, step=1)
                    if st.button("Eliminar Cliente"):
                        try:
                            cur.execute("DELETE FROM clientes WHERE id_cliente = %s", (id_borrar,))
                            conn.commit()

                            registrar_bitacora(
                                st.session_state.usuario,
                                "clientes",
                                "DELETE",
                                f"Se eliminó cliente con ID = {id_borrar}"
                            )

                            st.success("Cliente eliminado correctamente.")
                            st.rerun()

                        except Exception as e:
                            st.error(f"Error al eliminar: {e}")
            elif rol_actual == "usuario":
                st.info("🔒 El rol 'usuario' no tiene permisos para eliminar clientes.")
            else:
                st.info("🔒 El rol 'invitado' no tiene permisos para eliminar clientes.")
    except Exception as e:
        st.error(f"Error al obtener clientes: {e}")
