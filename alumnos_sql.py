import sqlite3

con = sqlite3.connect("alumnos.db")

cur = con.cursor()

# Crear la tabla
#cur.execute("""
#    create table if not exists alumnos(
#        id integer primary key autoincrement,
#        nombre text not null,
#        promedio real not null
#    )
#""")

# alumnos
alumnos = [
    (
        "Carlos Lopez", 5.5
    ),
    (
        "Ana Figueroa", 9.8
    )
]

#cur.executemany(
#    "insert into alumnos (nombre, promedio) values (?, ?)",
#    alumnos
#)

#con.commit()

# consulta
cur.execute("select id, nombre, promedio from alumnos")
print("Alumnos select")
for fila in cur.fetchall():
    #print(fila)
    print(f"{fila[0]}: {fila[1]} {fila[2]}")