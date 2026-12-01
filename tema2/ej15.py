import sqlite3

def comprobar_resultado(cur):
    select = '''SELECT ROUND(SUM(salario),2) AS total_tecnologia
                        FROM empleados
                        WHERE depto = 'TEC';'''
    cur.execute(select)
    resultado = cur.fethone()
    return resultado

conn = sqlite3.connect("prueba.db")
cur = conn.cursor()

tec_antes = comprobar_resultado(cur)
print("total TEC antes: ", tec_antes)

try:
    with conn:

        update = '''UPDATE empleados
                        SET salario = salario + 500
                        WHERE depto = 'TEC';'''
        cur.execute(update)
        resultado = comprobar_resultado(cur)
        print("total TEC después: ", resultado)
        if resultado > 6800:
            raise ValueError ("rollback: se pasa del límite de 6800")
except ValueError as e:
    print(e)
finally:
    total_final = comprobar_resultado(cur)
    sin_cambios = total_final == tec_antes
    print("total TEC final: ", total_final, "(sin cambios: ", tec_antes, ")")
    conn.close()