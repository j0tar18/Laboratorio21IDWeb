"""6. Crear un módulo geometria.py con lo hecho en el ejercicio 3 y utilizarlo desde otro archivo"""
import geometria

print("=== EJERCICIO 06 ===")

figuras = [
    geometria.Rectangulo(base=8, altura=5),
    geometria.Triangulo(base=6, altura=4, lado1=5, lado2=5, lado3=6),
    geometria.Circulo(radio=3)
]

print("\nDATOS DE LAS FIGURAS:")
for figura in figuras:
    figura.mostrar_datos()

print("\n\nPRUEBA DE OBJETOS INDIVIDUALES:")
print("\nCreando un rectángulo de 10x6:")
rect = geometria.Rectangulo(10, 6)
rect.mostrar_datos()

print("\nCreando un círculo de radio 7:")
circ = geometria.Circulo(7)
circ.mostrar_datos()

print("\nCreando un triángulo equilátero de lado 5:")
tri = geometria.Triangulo(base=5, altura=4.33, lado1=5, lado2=5, lado3=5)
tri.mostrar_datos()