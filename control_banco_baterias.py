UMBRAL_SUBVOLTAJE = 21.0
UMBRAL_SATURACION = 27.5
UMBRAL_SOBRETENSION = 30.0
MAX_CICLOS = 20  # evita bucle infinito
 
voltios = 26.0
chequeo_baterias = True
ciclo = 0
 
while chequeo_baterias and ciclo < MAX_CICLOS:
    ciclo += 1
 
    if voltios > UMBRAL_SOBRETENSION:
        print("PELIGRO: sobretension extrema. "
              "Fusible abierto.")
        chequeo_baterias = False
 
    elif voltios < UMBRAL_SUBVOLTAJE:
        print("corte_baja: desconexion de carga "
              "no prioritaria")
        voltios += 1.0
 
    elif UMBRAL_SUBVOLTAJE <= voltios <= UMBRAL_SATURACION:
        print("flotacion segura: operacion normal")
        voltios += 0.2
 
    else:
        print("banco_saturado: disipador termico "
              "activado")
        voltios -= 1.5
