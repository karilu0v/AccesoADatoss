import sqlite3



def listar(cur):
    opciones = ("todo", "nombre", "email", "salario", "alta", "depto")
    parametro = input(
        "¿Qué desea consultar de la tabla empleados? (todo|nombre|email|salario|alta|depto): "
    ).lower()

    while parametro not in opciones:
        parametro = input(
            "Introduce un valor correcto (todo|nombre|email|salario|alta|depto): "
        ).lower()

    if parametro == "todo":
        parametro = "*"

    # Al estar validado en la tupla 'opciones', es seguro usar f-string
    sql = f"SELECT {parametro} FROM empleados"
    cur.execute(sql)

    filas = cur.fetchall()
    for fila in filas:
        print(fila)

def buscar(cur):
    opciones = ("nombre", "email", "depto")
    parametro = (
        input("¿Por cuál opción desea buscar al empleado? (nombre|email|depto): ")
        .strip()
        .lower()
    )

    while parametro not in opciones:
        parametro = (
            input("Introduce un valor correcto (nombre|email|depto): ")
            .strip()
            .lower()
        )

    dato = input("¿Cuál es el dato?: ").strip()

    if parametro == "depto":
        sql = "SELECT * FROM empleados WHERE depto = ?"
        cur.execute(sql, [dato.upper()])
    else:
        sql = f"SELECT * FROM empleados WHERE {parametro} LIKE ?"
        cur.execute(sql, [f"%{dato}%"])

    filas = cur.fetchall()
    print(f"Resultados encontrados: {len(filas)}")
    for fila in filas:
        print(fila)


def menu_opciones(cur):
    terminado = False
    
    while not terminado:
        print("MENÚ DE LA TABLA EMPLEADOS")
        print("1-listar")
        print("2-buscar")
        print("3-aniadir")
        print("4-subir salario")
        print("5-borrar")
        print("6-salir")
        print("-" *50)
        
        respuesta = input("Introduce tu respuesta (1-6): ")
        respuesta_valida = False
        while not respuesta_valida:
            try:
                respuesta = int(respuesta)
                if respuesta<0 or respuesta>6:
                    respuesta = input("Introduce una respuesta valida(1-6): ")
                else:
                    respuesta_valida = True
            except:
                respuesta = input("Introduce una respuesta valida(1-6): ")
        print("-" *50)
        print("Has elegido: ", end = "")
        match respuesta:
            case 1:
                print("LISTAR")
                listar(cur)
            case 2:
                print("BUSCAR")
                buscar(cur)
            case 3:
                print("ANIADIR")
            case 4:
                print("SUBIR SALARIO")
            case 5:
                print("BORRAR")
            case 6:
                print("SALIR")
                print("bye")
                terminado = True
#main
                
conn = sqlite3.connect("prueba.db") #TO DO: cambiar nombre
cur = conn.cursor()

menu_opciones(cur)






