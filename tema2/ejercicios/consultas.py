import sqlite3
from pathlib import Path

#Ej 6
try:
    RUTA_BD = Path(__file__).parent.parent/ "escuela.db"
    conn = sqlite3.connect(RUTA_BD)
    cur = conn.cursor()

    sql = "SELECT * from empleados order by salario "
    cur.execute(sql)
    sentencia = cur.fetchall()
    print("Salario de menor a mayor: ")
    print(sentencia)
    print("_" * 125)

    sql_tec = "SELECT nombre FROM empleados WHERE depto = ?"
    cur.execute(sql_tec, ["TEC"])
    sentencia = cur.fetchall()
    print("Trabajan en tecnología: ")
    print(sentencia)
    print("_" * 125)
    
    sql = "SELECT * FROM empleados order by salario DESC"
    cur.execute(sql)
    sentencia = cur.fetchmany(2)
    print("Mejores salarios: ")
    print(sentencia)
    print("_" * 125)
    
    sql = "SELECT email FROM empleados where email like ?"
    cur.execute(sql, ["%ana%"])
    sentencia = cur.fetchall()
    print("Mejores salarios: ")
    print(sentencia)
    print("_" * 125)
except:
    conn.rollback()
finally:
    conn.close()
