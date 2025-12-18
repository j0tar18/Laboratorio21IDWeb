"""8. Crear una lista de diccionarios donde cada diccionario represente un equipo de fútbol, con las siguientes claves:
Nombre, país, nivelAtaque, nivelDefensa
Luego, convierte la lista completa a una cadena JSON y muéstrala en pantalla con formato legible."""

import json

print("=== EJERCICIO 08 ===")

equipos = [
    {
        "nombre": "Real Madrid",
        "pais": "España",
        "nivelAtaque": 70,
        "nivelDefensa": 60
    },
    {
        "nombre": "Manchester City",
        "pais": "Inglaterra",
        "nivelAtaque": 93,
        "nivelDefensa": 90
    },
    {
        "nombre": "Bayern Munich",
        "pais": "Alemania",
        "nivelAtaque": 91,
        "nivelDefensa": 87
    },
    {
        "nombre": "Paris Saint-Germain",
        "pais": "Francia",
        "nivelAtaque": 94,
        "nivelDefensa": 82
    },
    {
        "nombre": "Barcelona",
        "pais": "España",
        "nivelAtaque": 99,
        "nivelDefensa": 90
    },
    {
        "nombre": "Liverpool",
        "pais": "Inglaterra",
        "nivelAtaque": 90,
        "nivelDefensa": 89
    },
    {
        "nombre": "Inter de Milán",
        "pais": "Italia",
        "nivelAtaque": 86,
        "nivelDefensa": 91
    },
    {
        "nombre": "Boca Juniors",
        "pais": "Argentina",
        "nivelAtaque": 84,
        "nivelDefensa": 80
    }
]

print("\n=== LISTA DE EQUIPOS ===")

for i, equipo in enumerate(equipos, 1):
    print(f"{i}. {equipo['nombre']} ({equipo['pais']})")
    print(f"   Ataque: {equipo['nivelAtaque']} | Defensa: {equipo['nivelDefensa']}\n")

json_string = json.dumps(equipos, indent=4, ensure_ascii=False)

with open("equipos.json", "w", encoding="utf-8") as archivo:
    json.dump(equipos, archivo, indent=4, ensure_ascii=False)

print("Archivo 'equipos.json' creado exitosamente")
