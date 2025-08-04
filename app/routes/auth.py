import streamlit as st

# Diccionario con credenciales válidas
USUARIOS_VALIDOS = {
    "admin": {"password": "admin", "rol": "admin"},
    "usuario": {"password": "usuario", "rol": "usuario"},
    "invitado": {"password": "invitado", "rol": "invitado"},
}

def mostrar_login():
    st.title("Inicio de Sesión 🔐")

    usuario = st.text_input("Usuario", placeholder="Ej: admin")
    contraseña = st.text_input("Contraseña", type="password", placeholder="Ej: 1234")

    if st.button("Ingresar", type="primary"):
        datos = USUARIOS_VALIDOS.get(usuario)
        
        if datos and contraseña == datos["password"]:
            st.session_state.autenticado = True
            st.session_state.usuario = usuario
            st.session_state.rol = datos["rol"]
            st.success(f"Bienvenido, {usuario} ({datos['rol']})")
            st.rerun()
        else:
            st.error("Credenciales incorrectas")
