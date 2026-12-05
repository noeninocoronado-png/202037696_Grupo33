"""Control por umbrales del voltaje del banco de baterias.

Curso: Lenguajes Interpretados (202037696) - UNAD
Autor: Noe Niño
"""

UMBRAL_SUBVOLTAJE = 21.0
UMBRAL_SATURACION = 27.5
UMBRAL_SOBRETENSION = 30.0
MAX_CICLOS = 20  # Evita un bucle infinito.
VOLTAJE_INICIAL = 26.0


def evaluar_voltaje(voltios):
    """Devuelve el mensaje, el nuevo voltaje y si el chequeo continua."""
    if voltios > UMBRAL_SOBRETENSION:
        mensaje = "PELIGRO: sobretension extrema. Fusible abierto."
        return mensaje, voltios, False

    if voltios < UMBRAL_SUBVOLTAJE:
        mensaje = "corte_baja: desconexion de carga no prioritaria"
        return mensaje, voltios + 1.0, True

    if voltios <= UMBRAL_SATURACION:
        mensaje = "flotacion segura: operacion normal"
        return mensaje, voltios + 0.2, True

    mensaje = "banco_saturado: disipador termico activado"
    return mensaje, voltios - 1.5, True


def main():
    """Ejecuta el chequeo del banco durante un numero maximo de ciclos."""
    voltios = VOLTAJE_INICIAL
    chequeo_baterias = True
    ciclo = 0

    while chequeo_baterias and ciclo < MAX_CICLOS:
        ciclo += 1
        mensaje, voltios, chequeo_baterias = evaluar_voltaje(voltios)
        print(mensaje)


if __name__ == "__main__":
    main()
