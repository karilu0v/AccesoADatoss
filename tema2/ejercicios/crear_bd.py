import sqlite3

#Ej 4
try:
    conn = sqlite3.connect("escuela.db")
    cur = conn.cursor()
    cur.executescript("""
        CREATE TABLE IF NOT EXISTS departamentos (
            codigo TEXT PRIMARY KEY, -- 'VEN', 'TEC', 'ADM'
            nombre TEXT NOT NULL UNIQUE,
            sede TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS empleados (
            id INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            email TEXT UNIQUE,
            salario REAL NOT NULL DEFAULT 0 CHECK (salario >= 0),
            alta TEXT NOT NULL, -- fecha ISO: '2021-03-15'
            depto TEXT REFERENCES departamentos(codigo)
        );
    """)
    sql = "SELECT name FROM sqlite_master WHERE type = 'table'"
    cur.execute(sql)
    tablas = cur.fetchall()
    print("tablas", tablas)
except:
    print("Error en la bd")  
finally: 
    conn.close()