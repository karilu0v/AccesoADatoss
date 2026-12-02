import sqlite3
from pathlib import Path

#Ej 5: nota mental usar path para acceder a la bd ayuda 
try:
    RUTA_BD = Path(__file__).parent.parent/ "escuela.db"
    conn = sqlite3.connect(RUTA_BD)
    cur = conn.cursor()
    
    # 1. Insertar departamentos
    sql_deptos = "INSERT INTO departamentos (codigo, nombre, sede) VALUES (?, ?, ?)"
    departamentos = [
        ["VEN", "Ventas", "Madrid"],
        ["TEC", "Tecnología", "Barcelona"],
        ["ADM", "Administración", "Sevilla"],
    ]
    cur.executemany(sql_deptos, departamentos)

    # 2. Insertar empleados
    sql_empleados = "INSERT INTO empleados (nombre, email, salario, alta, depto) VALUES (?, ?, ?, ?, ?)"
    empleados = [
        ["Ana Ruiz", "ana@empresa.es", 2400.00, "2021-03-15", "VEN"],
        ["Luis Pérez", "luis@empresa.es", 2750.00, "2019-11-02", "TEC"],
        ["Marta Gil", "marta@empresa.es", 1980.00, "2023-01-09", "ADM"],
        ["Iván Soto", "ivan@empresa.es", 3100.00, "2018-06-30", "TEC"],
        ["Clara Núñez", "clara@empresa.es", 2250.00, "2022-09-01", "VEN"],
    ]
    cur.executemany(sql_empleados, empleados)
    
    sql = "INSERT INTO empleados (nombre, email, salario, alta, depto) VALUES (?, ?, ?, ?, ?)"
    cur.execute(sql, ["Pedro Gómez", "pedro@empresa.es", 2600.00, "2024-02-10", "TEC"])

    print("ID del nuevo empleado:", cur.lastrowid)
    
    
    sql = "SELECT COUNT(*) FROM empleados"
    cur.execute(sql)
    empleados = cur.fetchone() [0]
    print("empleados:", empleados)
    
    conn.commit()
except:
    conn.rollback()
finally:
    conn.close()

