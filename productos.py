import json

productos = [
    {
        "nombre": "Cuaderno",
        "precio": 1000,
        "stock": 10
    },
    {
        "nombre": "Lapicera",
        "precio": 500,
        "stock": 10
    },
    {
        "nombre": "Regla",
        "precio": 700,
        "stock": 100
    }
]

# Guardar
with open("productos.json", "w", encoding="utf-8") as file:
    json.dump(productos, file, ensure_ascii=False, indent=2)


# Leer
with open("productos.json", "r", encoding="utf-8") as file:
    productos_cargados = json.load(file)

print(productos_cargados)