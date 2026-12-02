import sqlite3
from pathlib import Path

RUTA_BD = Path(__file__).parent.parent / "escuela.db"
conn = sqlite3.connect(RUTA_BD)

try:
    cur = conn.cursor()
    sql = "INSERT INTO empleados (nombre, email, salario, alta, depto) VALUES (?, ?, ?, ?, ?)"

    datos_prueba = [
        ["Ana Duplicada", "ana@empresa.es", 2500.00, "2024-02-10", "TEC"],
        ["Nuevo Negativo", "nuevo@empresa.es", -2600.00, "2024-02-10", "TEC"],
    ]

    for empleado in datos_prueba:
        email = empleado[1]
        try:
            with conn:
                cur.execute(sql, empleado)
        except sqlite3.IntegrityError as e:
            print(f"{email} -> {e}")

finally:
    conn.close()

