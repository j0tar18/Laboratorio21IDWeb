"""3. Usando una jerarquía de clases que permita calcular el área y el perímetro de Rectángulo, Triángulo y Círculo. Crear una lista con un objeto de cada figura y mostrar sus datos"""

import math

class Figura:
    def __init__(self, nombre):
        self.nombre = nombre
    
    def calcular_area(self):
        return "Área desconocida"
    
    def calcular_perimetro(self):
        return "Perímetro desconocido"
    
    def mostrar_datos(self):
        print(f"Figura: {self.nombre}")
        print(f"Área: {self.calcular_area():.2f}")
        print(f"Perímetro: {self.calcular_perimetro():.2f}")


class Rectangulo(Figura):
    def __init__(self, base, altura):
        super().__init__("Rectángulo")
        self.base = base
        self.altura = altura
    
    def calcular_area(self):
        return self.base * self.altura
    
    def calcular_perimetro(self):
        return 2 * (self.base + self.altura)
    
    def mostrar_datos(self):
        print(f"Figura: {self.nombre}")
        print(f"Base: {self.base}")
        print(f"Altura: {self.altura}")
        print(f"Área: {self.calcular_area():.2f}")
        print(f"Perímetro: {self.calcular_perimetro():.2f}")

class Triangulo(Figura):
    def __init__(self, base, altura, lado1, lado2, lado3):
        super().__init__("Triángulo")
        self.base = base
        self.altura = altura
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3
    
    def calcular_area(self):
        return (self.base * self.altura) / 2
    
    def calcular_perimetro(self):
        return self.lado1 + self.lado2 + self.lado3
    
    def mostrar_datos(self):
        print(f"Figura: {self.nombre}")
        print(f"Base: {self.base}")
        print(f"Altura: {self.altura}")
        print(f"Lados: {self.lado1}, {self.lado2}, {self.lado3}")
        print(f"Área: {self.calcular_area():.2f}")
        print(f"Perímetro: {self.calcular_perimetro():.2f}")


class Circulo(Figura):
    
    def __init__(self, radio):
        super().__init__("Círculo")
        self.radio = radio
    
    def calcular_area(self):
        return math.pi * (self.radio ** 2)
    
    def calcular_perimetro(self):
        return 2 * math.pi * self.radio
    
    def mostrar_datos(self):
        print(f"Figura: {self.nombre}")
        print(f"Radio: {self.radio}")
        print(f"Área: {self.calcular_area():.2f}")
        print(f"Perímetro (Circunferencia): {self.calcular_perimetro():.2f}")


if __name__ == "__main__":
    print("=== EJERCICIO 03 ===")
    
    figuras = [
        Rectangulo(base=5, altura=3),
        Triangulo(base=6, altura=4, lado1=5, lado2=5, lado3=6),
        Circulo(radio=4)
    ]
    
    print("\n=== DATOS DE LAS FIGURAS ===")
    for figura in figuras:
        figura.mostrar_datos()
        print()
    