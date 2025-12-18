""""7. Crear un programa que permita Copiar el contenido de un archivo a otro. 2 versiones: una para archivos de texto y otra para archivos binarios"""

print("=== EJERCICIO 07 ===")

print("\n--- VERSION 1: COPIAR ARCHIVO DE TEXTO ---\n")

archivo_origen_texto = input("Ingrese el nombre del archivo de texto origen: ")
archivo_destino_texto = input("Ingrese el nombre del archivo de texto destino: ")

try:
    with open(archivo_origen_texto, "r") as origen:
        contenido = origen.read()
    
    with open(archivo_destino_texto, "w") as destino:
        destino.write(contenido)
    
    print(f"\nArchivo de texto copiado exitosamente")
    print(f"Origen: {archivo_origen_texto}")
    print(f"Destino: {archivo_destino_texto}")
    print(f"Bytes copiados: {len(contenido.encode('utf-8'))}")

except FileNotFoundError:
    print(f"\nError: El archivo '{archivo_origen_texto}' no existe")
except PermissionError:
    print(f"\nError: No tiene permisos para acceder a los archivos")
except Exception as e:
    print(f"\nError al copiar archivo de texto: {e}")

print("\n--- VERSION 2: COPIAR ARCHIVO BINARIO ---\n")

archivo_origen_binario = input("Ingrese el nombre del archivo binario origen: ")
archivo_destino_binario = input("Ingrese el nombre del archivo binario destino: ")

try:
    with open(archivo_origen_binario, "rb") as origen:
        contenido_binario = origen.read()
    
    with open(archivo_destino_binario, "wb") as destino:
        destino.write(contenido_binario)
    
    print(f"\nArchivo binario copiado exitosamente")
    print(f"Origen: {archivo_origen_binario}")
    print(f"Destino: {archivo_destino_binario}")
    print(f"Bytes copiados: {len(contenido_binario)}")

except FileNotFoundError:
    print(f"\nError: El archivo '{archivo_origen_binario}' no existe")
except PermissionError:
    print(f"\nError: No tiene permisos para acceder a los archivos")
except Exception as e:
    print(f"\nError al copiar archivo binario: {e}")

print("\nPROGRAMA FINALIZADO")
