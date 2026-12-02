import sqlite3
from pathlib import Path

#Ej 8
try:
    RUTA_BD = Path(__file__).parent.parent/ "escuela.db"
    conn = sqlite3.connect(RUTA_BD)
    cur = conn.cursor()
    '''
    sql_insert = """
            INSERT INTO empleados (nombre, email, salario, alta, depto)
            VALUES (?, ?, ?, ?, ?)
        """
    cur.execute(
            sql_insert,
            ["Empleado Temporal", "email_temporal", 1800.00, "2026-11-29", "ADM"],
        )
    conn.commit()
    print(f"Empleado temporal insertado (ID: {cur.lastrowid}).")    
    '''
    sql_count = "SELECT COUNT(*) FROM empleados WHERE id= ?"
    cur.execute(sql_count, [7,])
    cantidad = cur.fetchone()[0]  # Aquí sacas el número real del COUNT(*)
    print("Filas encontradas:", cantidad)
    if cantidad == 1:
        with sqlite3.connect(RUTA_BD) as conn:
            sql = "DELETE from empleados WHERE id = ? "
            cur.execute(sql, [7,])
            if cur.rowcount != 1:
                raise ValueError ("Se esperaba una fila para borrar y ha encontrado ", cur.rowcount)
    sql = "SELECT * from empleados"
    cur.execute(sql,)
    sentencia = cur.fetchall()    
    print("Quedan los siguientes empleados: ")
    print(sentencia)
    print("_" * 125)    
except:
    conn.rollback()
finally:
    conn.close()