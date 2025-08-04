
import psycopg2
from db.config import get_connection

def mostrar_tabla(nombre_tabla):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(f"SELECT * FROM {nombre_tabla};")
        rows = cur.fetchall()
        print(f"\nContenido de la tabla {nombre_tabla}:")
        for row in rows:
            print(row)
    except Exception as e:
        print(f"Error consultando {nombre_tabla}: {e}")
    finally:
        cur.close()
        conn.close()

def insertar_producto():
    conn = get_connection()
    cur = conn.cursor()
    try:
        nombre = input("Nombre del producto: ")
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))
        cur.execute("INSERT INTO productos (nombre, precio, stock) VALUES (%s, %s, %s);",
                    (nombre, precio, stock))
        conn.commit()
        print("Producto insertado correctamente.")
    except Exception as e:
        print(f"Error insertando producto: {e}")
    finally:
        cur.close()
        conn.close()

def insertar_venta():
    conn = get_connection()
    cur = conn.cursor()
    try:
        id_cliente = int(input("ID Cliente: "))
        id_producto = int(input("ID Producto: "))
        cantidad = int(input("Cantidad: "))
        cur.execute("INSERT INTO ventas (id_cliente, id_producto, cantidad, fecha_venta) VALUES (%s, %s, %s, CURRENT_DATE);",
                    (id_cliente, id_producto, cantidad))
        conn.commit()
        print("Venta registrada.")
    except Exception as e:
        print(f"Error insertando venta: {e}")
    finally:
        cur.close()
        conn.close()

def insertar_encuesta():
    conn = get_connection()
    cur = conn.cursor()
    try:
        id_cliente = int(input("ID Cliente: "))
        puntuacion = int(input("Puntuación (1-5): "))
        comentario = input("Comentario: ")
        cur.execute("INSERT INTO encuestas (id_cliente, puntuacion, comentario, fecha) VALUES (%s, %s, %s, CURRENT_DATE);",
                    (id_cliente, puntuacion, comentario))
        conn.commit()
        print("Encuesta registrada.")
    except Exception as e:
        print(f"Error insertando encuesta: {e}")
    finally:
        cur.close()
        conn.close()

def menu():
    while True:
        print("\n--- SISTEMA GIMNASIO ---")
        print("1. Mostrar tabla")
        print("2. Insertar producto")
        print("3. Insertar venta")
        print("4. Insertar encuesta")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            tabla = input("Nombre de la tabla: ")
            mostrar_tabla(tabla)
        elif opcion == "2":
            insertar_producto()
        elif opcion == "3":
            insertar_venta()
        elif opcion == "4":
            insertar_encuesta()
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu()
