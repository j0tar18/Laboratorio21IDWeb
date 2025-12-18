"""Leer la operación como un solo string
Ejemplo: "10 / 2"
Separar los componentes y validar:
• numero1 y numero2 deben poder convertirse a float
• operador debe ser uno de: + - * /
Realizar la operación, pero manejar las excepciones:
• División entre cero → mostrar mensaje personalizado
• Valores inválidos → manejar ValueError
• Operador inválido → lanzar una excepción personalizada (crear clase que herede de Exception)"""

"""
Laboratorio 21 - Ejercicio 5
Autor: [Tu Nombre]
Colaboración: Claude (Anthropic AI)
Descripción: Calculadora que lee operaciones como string y maneja excepciones
"""

class OperadorInvalidoError(Exception):
    def __init__(self, operador):
        self.operador = operador
        super().__init__(f"Operador inválido: '{operador}'. Solo se permiten: +, -, *, /")


print("=== EJERCICIO 05 ===")

operaciones_prueba = [
    "10 / 2", "15 + 5", "20 - 8", "6 * 7", "10 / 0", "abc + 5", "10 % 2", "10 ** 2",
    "15.5 / 3", "100 - 50.5", "10 + xyz", "10/2"
]

print("\n--- PRUEBAS ---\n")
for operacion in operaciones_prueba:
    print(f"Operación: '{operacion}'")
    
    try:
        partes = operacion.strip().split()
        
        if len(partes) != 3:
            raise ValueError("Formato inválido. Use: numero operador numero (ej: 10 + 5)")
        
        numero1_str, operador, numero2_str = partes
        
        numero1 = float(numero1_str)
        numero2 = float(numero2_str)
        
        if operador not in ['+', '-', '*', '/']:
            raise OperadorInvalidoError(operador)
        
        if operador == '+':
            resultado = numero1 + numero2
        elif operador == '-':
            resultado = numero1 - numero2
        elif operador == '*':
            resultado = numero1 * numero2
        elif operador == '/':
            if numero2 == 0:
                raise ZeroDivisionError("No se puede dividir entre cero")
            resultado = numero1 / numero2
        
        print(f"Resultado: {resultado}\n")
    
    except ValueError as e:
        if "could not convert" in str(e):
            print(f"Error: Los valores ingresados no son números válidos\n")
        else:
            print(f"Error: {e}\n")
    
    except ZeroDivisionError as e:
        print(f"Error de división: {e}\n")
    
    except OperadorInvalidoError as e:
        print(f"{e}\n")
    
    except Exception as e:
        print(f"Error inesperado: {e}\n")
