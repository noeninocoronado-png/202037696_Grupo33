"""Consulta segura de registros del controlador solar Phocos MPPT.

Curso: Lenguajes Interpretados (202037696) - UNAD
Autor: Noe Niño
"""

MAX_INTENTOS = 5

MPPT_PHOCOS = {
    "0x10": {
        "nombre": "Voltaje del Arreglo FV",
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "nombre": "Corriente de Carga de Bateria",
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "nombre": "Estado del Relevador de Salida",
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}

NOMBRES_REGISTRO = {
    "voltaje del arreglo fv": "0x10",
    "corriente de carga de bateria": "0x11",
    "estado del relevador de salida": "0x15",
}


def buscar_registro(consulta):
    """Devuelve la dirección y el registro, buscando por nombre o dirección."""
    direccion = NOMBRES_REGISTRO.get(consulta, consulta)
    return direccion, MPPT_PHOCOS.get(direccion)


def mostrar_registro(direccion, registro):
    """Imprime los datos de un registro encontrado."""
    print("\n--- REGISTRO ENCONTRADO ---")
    print(f"Direccion: {direccion}")
    print(f"Nombre: {registro.get('nombre', 'No disponible')}")
    print(f"Origen: {registro.get('hardware_source', 'No disponible')}")
    limite = registro.get("max_safe_value", "No disponible")
    print(f"Limite maximo seguro: {limite}")
    bandera = registro.get("system_flag", "No disponible")
    print(f"Bandera del sistema: {bandera}")


def main():
    """Ejecuta el ciclo de consulta con límite de intentos fallidos."""
    intentos = 0
    print("=== CONSULTA SEGURA PHOCOS MPPT ===")
    print("Escriba 0x10, 0x11, 0x15 o el nombre del registro.")
    print("Escriba salir para terminar.")

    while intentos < MAX_INTENTOS:
        consulta = input("\nIngrese el registro: ").strip().lower()
        if consulta == "salir":
            print("Programa finalizado.")
            return

        direccion, registro = buscar_registro(consulta)
        if registro is None:
            intentos += 1
            print("Error controlado: registro no encontrado.")
            print(f"Intentos fallidos: {intentos}/{MAX_INTENTOS}")
            continue

        mostrar_registro(direccion, registro)

    print("Limite de intentos fallidos alcanzado.")
    print("Programa finalizado por seguridad.")


if __name__ == "__main__":
    main()
