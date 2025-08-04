import streamlit as st

from routes.auth import mostrar_login
from routes.clientes import mostrar_cliente
from routes.dashboard import mostrar_dash
from routes.paginación import mostrar_buscador_con_paginacion
from routes.proveedores import mostrar_proveedores
from routes.membresia import mostrar_membresias
from routes.reportes import mostrar_reportes
from routes.bitacora import mostrar_bitacora
from services.search import mostrar_buscador_proveedores


def main():
    if "autenticado" not in st.session_state:
        st.session_state.autenticado = True

    if "pagina_actual" not in st.session_state:
        st.session_state.pagina_actual = "Clientes"

    if "usuario" not in st.session_state:
        st.session_state.usuario = "admin"  

    if st.session_state.autenticado:
        with st.sidebar:
            st.title("Menú del Gimnasio 🏋️")
            opcion = st.selectbox(
                "Selecciona una vista",
                [
                    "Clientes",
                    "Dashboard",
                    "Buscar Clases",
                    "Buscar Proveedores",
                    "Proveedores",
                    "Membresías",
                    "Reportes",
                    "Bitácora",
                ]
            )
            st.session_state.pagina_actual = opcion

        if st.session_state.pagina_actual == "Clientes":
            mostrar_cliente()
        elif st.session_state.pagina_actual == "Dashboard":
            mostrar_dash()
        elif st.session_state.pagina_actual == "Buscar Clases":
            mostrar_buscador_con_paginacion()
        elif st.session_state.pagina_actual == "Buscar Proveedores":
            mostrar_buscador_proveedores()
        elif st.session_state.pagina_actual == "Proveedores":
            mostrar_proveedores()
        elif st.session_state.pagina_actual == "Membresías":
            mostrar_membresias()
        elif st.session_state.pagina_actual == "Reportes":
            mostrar_reportes()
        elif st.session_state.pagina_actual == "Bitácora":
            mostrar_bitacora()
    else:
        mostrar_login()

if __name__ == "__main__":
    main()
