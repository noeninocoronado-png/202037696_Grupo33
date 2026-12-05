"""Optimizacion de CPU en la validacion de frecuencia del inversor solar.

Compara la version recursiva original contra la version iterativa
optimizada, usando el mismo historial de lecturas.

Curso: Lenguajes Interpretados (202037696) - UNAD
Autor: Noe Niño Coronado
"""

import io
import sys
import timeit
from contextlib import redirect_stdout

FRECUENCIA_MIN_HZ = 59.5
FRECUENCIA_MAX_HZ = 60.5
REPETICIONES = 100
MENSAJE_ALERTA = "DESFASE DETECTADO EN EL INVERSOR SOLAR"

HISTORIAL_FRECUENCIA = [60.1, 59.9, 60.0, 59.6, 60.4] * 800

# La version recursiva necesita mas profundidad de pila.
sys.setrecursionlimit(10000)


def validar_frecuencia_recursiva(frecuencias_nodo, indice=0):
    """Version original: recorre las lecturas con recursion."""
    if indice >= len(frecuencias_nodo):
        return True
    frecuencia_actual = frecuencias_nodo[indice]
    if frecuencia_actual < 59.5 or frecuencia_actual > 60.5:
        print(MENSAJE_ALERTA)
    return validar_frecuencia_recursiva(frecuencias_nodo, indice + 1)


def validar_frecuencia_red(frecuencias_nodo):
    """Version optimizada: recorre las lecturas con un ciclo for."""
    for frecuencia_actual in frecuencias_nodo:
        if not FRECUENCIA_MIN_HZ <= frecuencia_actual <= FRECUENCIA_MAX_HZ:
            print(MENSAJE_ALERTA)
    return True


def contar_alertas(funcion, datos):
    """Devuelve el retorno y el numero de alertas de una funcion."""
    salida = io.StringIO()
    with redirect_stdout(salida):
        retorno = funcion(datos)
    return retorno, salida.getvalue().count("DESFASE")


def medir_tiempo(funcion):
    """Devuelve el tiempo promedio por ejecucion, en microsegundos."""
    total = timeit.timeit(
        lambda: funcion(HISTORIAL_FRECUENCIA), number=REPETICIONES
    )
    return total / REPETICIONES * 1e6


def main():
    """Compara funcionamiento y tiempo de ambas versiones."""
    conjuntos = {
        "Normal (4000 lecturas)": HISTORIAL_FRECUENCIA,
        "Con fallas": [60.0, 58.9, 60.2, 61.3],
        "Limites exactos": [59.5, 60.5],
        "Todo fuera de rango": [58.0, 62.0, 59.4, 60.6],
    }

    print("--- Comparacion funcional ---")
    for nombre, datos in conjuntos.items():
        original = contar_alertas(validar_frecuencia_recursiva, datos)
        optimizado = contar_alertas(validar_frecuencia_red, datos)
        print(f"{nombre}: identico={original == optimizado}")

    tiempo_original = medir_tiempo(validar_frecuencia_recursiva)
    tiempo_optimizado = medir_tiempo(validar_frecuencia_red)
    reduccion = (tiempo_original - tiempo_optimizado) / tiempo_original * 100

    print("\n--- Resultados ---")
    print(f"Original:   {tiempo_original:.0f} us")
    print(f"Optimizado: {tiempo_optimizado:.0f} us")
    print(f"Reduccion:  {reduccion:.1f} %")
    print(f"Veces mas rapido: {tiempo_original / tiempo_optimizado:.1f}x")


if __name__ == "__main__":
    main()
