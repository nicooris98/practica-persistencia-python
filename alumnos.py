# Generar un archivo txt

alumnos = ["Ana Lopez", "Carlos Lopez", "Nicolas Ortiz"]

# Escritura
with open("alumno.txt", "w", encoding="utf-8") as file:
    for al in alumnos:
        file.write(al + "\n")

# Lectura
with open("alumno.txt", "r", encoding="utf-8") as file:
    for i, linea in enumerate(file, start=1):
        print({linea})

# with cierra el archivo automaticamente