"""9. Simular el comportamiento de un programa que realiza 3 consultas a una base de datos remota, cada una con un tiempo de respuesta variable entre 1 y 5 segundos. Se quiere comparar la concurrencia usando hilos, tareas asíncronas y procesos"""

import threading
import asyncio
import multiprocessing
import time
import random

def consulta_db(nombre, tiempo_respuesta):
    print(f"Iniciando consulta: {nombre}")
    time.sleep(tiempo_respuesta)
    print(f"Finalizó consulta: {nombre} (duró {tiempo_respuesta}s)")
    return f"Resultado de {nombre}"

async def consulta_db_async(nombre, tiempo_respuesta):
    print(f"Iniciando consulta asíncrona: {nombre}")
    await asyncio.sleep(tiempo_respuesta)
    print(f"Finalizó consulta asíncrona: {nombre} (duró {tiempo_respuesta}s)")
    return f"Resultado de {nombre}"

tiempos = [random.randint(1, 5) for _ in range(3)]
print(f"\nTiempos de respuesta simulados: {tiempos} segundos")

print("MÉTODO 1: USANDO HILOS (threading)")

inicio = time.time()

hilos = []
for i, tiempo in enumerate(tiempos, 1):
    hilo = threading.Thread(target=consulta_db, args=(f"Consulta {i}", tiempo))
    hilo.start()
    hilos.append(hilo)

for hilo in hilos:
    hilo.join()

tiempo_hilos = time.time() - inicio
print(f"\nTiempo total con hilos: {tiempo_hilos:.2f} segundos")

print("MÉTODO 2: USANDO TAREAS ASÍNCRONAS (asyncio)")

async def ejecutar_async():
    inicio = time.time()
    
    tareas = [
        consulta_db_async(f"Consulta {i}", tiempo)
        for i, tiempo in enumerate(tiempos, 1)
    ]
    
    await asyncio.gather(*tareas)
    
    return time.time() - inicio

tiempo_async = asyncio.run(ejecutar_async())
print(f"\nTiempo total con asyncio: {tiempo_async:.2f} segundos")

print("MÉTODO 3: USANDO PROCESOS (multiprocessing)")

if __name__ == "__main__":
    inicio = time.time()
    
    procesos = []
    for i, tiempo in enumerate(tiempos, 1):
        proceso = multiprocessing.Process(target=consulta_db, args=(f"Consulta {i}", tiempo))
        proceso.start()
        procesos.append(proceso)
    
    for proceso in procesos:
        proceso.join()
    
    tiempo_procesos = time.time() - inicio
    print(f"\nTiempo total con procesos: {tiempo_procesos:.2f} segundos")
    
    print("=== COMPARACIÓN DE RESULTADOS ===\n")
    print(f"Tiempo con hilos (threading):     {tiempo_hilos:.2f} segundos")
    print(f"Tiempo con asyncio:                {tiempo_async:.2f} segundos")
    print(f"Tiempo con procesos:               {tiempo_procesos:.2f} segundos")
    print(f"Tiempo si fuera secuencial:        {sum(tiempos):.2f} segundos")
