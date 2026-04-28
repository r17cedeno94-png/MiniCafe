import sqlite3
from datetime import datetime
import os


def conectar():
    return sqlite3.connect("minicafe.db")


def crear_tablas():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS paquetes (
        id_paquete INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        descripcion TEXT,
        precio REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ventas (
        id_venta INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT,
        id_paquete INTEGER,
        FOREIGN KEY (id_paquete) REFERENCES paquetes(id_paquete)
    )
    """)

    conexion.commit()
    conexion.close()


def cargar_datos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT COUNT(*) FROM paquetes")
    cantidad = cursor.fetchone()[0]

    if cantidad == 0:

        paquetes = [
            ("Desayuno", "Huevos, tostadas, cafe y jugo", 50.00),
            ("Almuercito", "Pollo a la plancha, arroz y bebida", 80.00),
            ("Ensalada", "Ensalada de pollo, sopa y bebida", 60.00),
            ("Comidita", "Sandwich de pollo, papas fritas y bebida", 70.00),
            ("Postrecito", "Postre del dia y malteada", 80.00)
        ]

        cursor.executemany(
            "INSERT INTO paquetes (nombre, descripcion, precio) VALUES (?, ?, ?)",
            paquetes
        )

    cursor.execute("SELECT COUNT(*) FROM ventas")
    cantidad = cursor.fetchone()[0]

    if cantidad == 0:

        ventas = [
            ("2020-01-15 13:00:00", 3),
            ("2020-01-15 14:00:00", 1),
            ("2020-01-15 15:00:00", 3),
            ("2020-01-15 16:00:00", 4),
            ("2020-01-15 18:00:00", 5)
        ]

        cursor.executemany(
            "INSERT INTO ventas (fecha, id_paquete) VALUES (?, ?)",
             ventas
        )

    conexion.commit()
    conexion.close()

def limpiar():
    os.system("cls" if os.name == "nt" else "clear")

def mostrar_paquetes():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT id_paquete, nombre FROM paquetes")
    paquetes = cursor.fetchall()

    for p in paquetes:
        print(f"{p[0]} - {p[1]}")


def registrar_venta(id_paquete):
    conexion = conectar()
    cursor = conexion.cursor()

    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        "INSERT INTO ventas (fecha, id_paquete) VALUES (?, ?)",
        (fecha, id_paquete)
    )


def sistema_ventas():
        while True:
            limpiar()
            mostrar_paquetes()

            opcion = input("\n¿Qué paquete se ha vendido? (o cancelar): ")

            if opcion.lower() == "cancelar":
                break

            if opcion.isdigit():
                registrar_venta(int(opcion))


def reporte():
    limpiar()

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM ventas")
    datos = cursor.fetchall()

    print("DEBUG ventas:", datos)

    conexion.close()
    input("\nPresiona Enter...")
    


def menu():
    print("MENÚ INICIANDO")
    
    while True:
        limpiar()
        print("=== MiniCafe ===")
        print("1. Sistema de ventas")
        print("2. Reporte diario")
        print("3. Salir")

        opcion = input("Selecciona una opcion: ").strip()
        print("DEBUG opcion:", opcion)

        if opcion == "1":
            print("Entrando a ventas")
            sistema_ventas()

        elif opcion == "2":
            print("Entrando a reporte")
            reporte()

        elif opcion == "3":
            break


if __name__ == "__main__":
    print("1. Antes de crear tablas")

    crear_tablas()
    print("2. Despues de crear tablas")

    cargar_datos()
    print("3. Despues de cargar datos")

    menu()
    print("4. Entro al menú")                    
