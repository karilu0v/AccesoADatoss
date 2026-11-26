import sqlite3

#esto realiza la conexión inicial con la base de datos
conn = sqlite3.connect("iventarioShinChen.db")
cur = conn.cursor() #realiza un cursor a partir de la conexión

#ejecuta el scipt sql ya sea una o más sentencias
cur.executescript("""
CREATE TABLE IF NOT EXISTS juegos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL
); 

CREATE TABLE IF NOT EXISTS expansiones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    juego_id INTEGER NOT NULL REFERENCES juegos(id),
    nombre TEXT NOT NULL,
    fecha_lanzamiento TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS cartas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    expansion_id INTEGER NOT NULL REFERENCES expansion(id),
    nombre TEXT NOT NULL,
    rareza TEXT NOT NULL,
    num_coleccion TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS inventario_cartas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    carta_id INTEGER NOT NULL REFERENCES cartas(id),
    condicion TEXT NOT NULL  CHECK(condicion IN ('NM', 'LP', 'MP', 'HP', 'DMG')),
    idioma TEXT NOT NULL,
    acabado TEXT NOT NULL,
    precio_venta  REAL NOT NULL CHECK(precio_venta>=0),
    stock INTEGER NOT NULL 
);

CREATE TABLE IF NOT EXISTS productos_sellados(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    expansion_id INTEGER NOT NULL REFERENCES expansion(id),
    tipo TEXT NOT NULL,
    idioma TEXT NOT NULL,
    precio_venta  REAL NOT NULL CHECK(precio_venta>=0),
    stock INTEGER NOT NULL 

);

""")

#insercción inicial de datos
'''
sql= "INSERT INTO juegos(nombre) VALUES(?)"
cur.execute(sql, ["Pokémon",])
sql= "INSERT INTO expansiones(juego_id, nombre, fecha_lanzamiento) VALUES(?,?,?)"
cur.execute(sql, [1, "Pitch Black", "17/07/2026"])
sql= "INSERT INTO cartas(expansion_id, nombre, rareza, num_coleccion) VALUES(?,?,?,?)"
cur.execute(sql, [1, "Slowbro", "Illustration rare", "090/064"])
sql= "INSERT INTO inventario_cartas(carta_id, condicion, idioma, acabado, precio_venta,stock) VALUES(?,?,?,?,?,?)"
cur.execute(sql, [1,"HP", "Italiano", "Foil", 4.62, 3])
sql= "INSERT INTO productos_sellados(expansion_id, tipo, idioma, precio_venta, stock) VALUES(?,?,?,?,?)"
cur.execute(sql, [1,"Blister", "Inglés", 8.0, 5])

conn.commit()
conn.close()
'''

def aniadir(tabla):
    match tabla:
        case "juegos":
            sql= "INSERT INTO juegos (nombre) VALUES(?)"
            nombre = input("¿Cuál es el nombre del juego que deseas insertar?")
            cur.execute(sql, [nombre,])
        case "expansiones":
            sql= "INSERT INTO expansiones(juego_id, nombre, fecha_lanzamiento) VALUES(?,?,?)"
            id_juego= input("¿Cuál es el id del juego al que pertenece la expansión?")
            try:
                id_juego = int(id_juego)
            except ValueError:
                print("Es necesario que sea un número entero")
                continue
            nombre = input("¿Cuál es el nombre del juego que deseas insertar?")
            fec_lan = input("¿En qué fecha se lanzó?")
            cur.execute(sql, [id_juegos, "Pitch Black", "17/07/2026"])
        case "juegos":
            sql= "INSERT INTO " + tabla + "(nombre) VALUES(?)"
            nombre = ("¿Cuál es el nombre del juego que deseas insertar?")
            cur.execute(sql, [nombre,])
        case "juegos":
            sql= "INSERT INTO " + tabla + "(nombre) VALUES(?)"
            nombre = ("¿Cuál es el nombre del juego que deseas insertar?")
            cur.execute(sql, [nombre,])
        case "juegos":
            sql= "INSERT INTO " + tabla + "(nombre) VALUES(?)"
            nombre = ("¿Cuál es el nombre del juego que deseas insertar?")
            cur.execute(sql, [nombre,])

def crear():
    tabla = None
    print ("Elige la tabla en la que quieras crear tus cositas")
    print("opcion 1: juegos")
    print("opcion 2: expansiones")
    print("opcion 3: cartas")
    print("opcion 4: inventario_cartas")
    print("opcion 5: productos_sellados")
    print("opcion 6: salir")
    respuesta = input("introduce la opcion que quieres (1-6)")
    
    numValido = False
    while not numValido:
            
        try:
            respuesta = int(respuesta)
            if respuesta >= 1 and respuesta <= 6:
                numValido = True
            else:
                respuesta = input("Introduce una opción correcta(1-6): ")
        except ValueError:
            respuesta = input("Introduce una opción correcta(1-6): ")
            
    match respuesta:
        case 1:
            print("Añades un juego")
            tabla = "juegos"
            aniadir(tabla)
        case 2:
            print("Añades una expansión")
            tabla = "expansiones"
            aniadir(tabla)
        case 3:
            print("Añades una carta")
            tabla = "cartas"
            aniadir(tabla)
        case 4:
            print("Añades una carta al inventario")
        case 5:
            print("Añades un producto sellado")
        case 6:
            print("Sales")
    
# menú de opciones para el usario
def menu():
    estaTerminado = False
    while not estaTerminado:
        print("MENÚ DE OPCIONES DE LA TIENDA SHIN CHEN TCG")
        print("-"*50)
        print("Opción 1: Crear")
        print("Opción 2: Leer")
        print("Opción 3: Actualizar")
        print("Opción 4: Eliminar")
        print("Opción 5: Sales")
        
        respuesta = input("Introduce la opción que quieres(1-5): ")
        
        numValido = False
        while not numValido:
            
            try:
                respuesta = int(respuesta)
                if respuesta >= 1 and respuesta <= 5:
                    numValido = True
                else:
                    respuesta = input("Introduce una opción correcta(1-5): ")
            except ValueError:
                respuesta = input("Introduce una opción correcta(1-5): ")
            
        print("Has elegido: ")
        match respuesta:
            case 1:
                print("CREAR")
                crear()
            case 2:
                print("LEER")
            case 3:
                print("ACTUALIZAR")
            case 4:
                print("BORRAR") 
            case 5:
                estaTerminado = True
                print("ADIOS")
        print("-"*50)
                
                
                
#main
menu()