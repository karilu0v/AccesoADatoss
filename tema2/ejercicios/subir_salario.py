import sqlite3
from pathlib import Path

#Ej 7
try:
    RUTA_BD = Path(__file__).parent.parent/ "escuela.db"
    conn = sqlite3.connect(RUTA_BD)
    cur = conn.cursor()

    sql = "UPDATE empleados SET salario = ROUND(salario + (salario * 0.08), 2) WHERE depto = ?"
    cur.execute(sql, ["VEN",])
    print("filas afectadas: ", cur.rowcount)
    sql = "SELECT nombre, salario from empleados WHERE depto = ? "
    cur.execute(sql, ["VEN",])
    sentencia = cur.fetchall()    
    print("Salarios actualizados: ")
    print(sentencia)
    print("_" * 125)    
    conn.commit()
except:
    conn.rollback()
finally:
    conn.close()
