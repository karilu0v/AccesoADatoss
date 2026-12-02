import sqlite3
from pathlib import Path

#Ej 13
try:
    RUTA_BD = Path(__file__).parent.parent/ "escuela.db"
    with sqlite3.connect("escuela.db") as conn:
        cur = conn.cursor()
        cur.execute('''SELECT 
                            d.nombre AS departamento,
                            COUNT(e.email) AS numero_personas,
                            ROUND(AVG(e.salario), 2) AS salario_medio,
                            MAX(e.salario) AS salario_maximo
                        FROM departamentos d
                        JOIN empleados e ON d.codigo = e.depto
                        GROUP BY d.codigo, d.nombre
                        ORDER BY salario_medio DESC;
''')
        sentencia = cur.fetchall()
        #print(sentencia)
        print("departamento\tpersonas\tmedia\tmaximo")
        for s in sentencia:
            for dato in s:
                print(dato,"\t", end="")
            print()    
except:
    conn.rollback()