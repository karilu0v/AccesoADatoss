import sqlite3
from pathlib import Path

#Ej 14
try:
    RUTA_BD = Path(__file__).parent.parent/ "escuela.db"
    with sqlite3.connect("escuela.db") as conn:
        cur = conn.cursor()
        cur.execute('''SELECT 
                            d.nombre AS departamento,
                            ROUND(AVG(e.salario), 2) AS salario_medio
                        FROM departamentos d
                        JOIN empleados e ON d.codigo = e.depto
                        GROUP BY d.codigo, d.nombre
                        HAVING AVG(e.salario) > 2300;
        ''')
        sentencia = cur.fetchall()
        cur.execute('''SELECT nombre, salario
                            FROM empleados
                            WHERE salario > (SELECT AVG(salario) FROM empleados)
                            ORDER BY salario DESC;
                ''')
        empleados = cur.fetchall()  
    print("departamentos con media > 230")
    for s in sentencia:
       print(s)
    print("empleados por encima de la media")
    for s in empleados:
        print(s)
except:
    conn.rollback()