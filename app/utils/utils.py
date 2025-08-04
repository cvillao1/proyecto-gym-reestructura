import socket
import datetime
from config import get_connection

def registrar_bitacora(usuario, tabla, accion, descripcion):
    try:
        ip = socket.gethostbyname(socket.gethostname())
        host = socket.gethostname()
        navegador = "Streamlit App"  # No se puede detectar user-agent fácilmente en Streamlit local

        hora = datetime.datetime.now()

        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO bitacora (usuario, hora_ingreso, ip, navegador, host, tabla_afectada, tipo_accion, descripcion)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (usuario, hora, ip, navegador, host, tabla, accion, descripcion))
            conn.commit()
    except Exception as e:
        print(f"Error registrando bitácora: {e}")
