# CONSULTA SEGURA - CONTROLADOR SOLAR PHOCOS MPPT 
# ESTUDIANTE: NOE NIÑO
mppt_phocos = {
    "0x10": {
        "nombre": "Voltaje del Arreglo FV",
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "nombre": "Corriente de Carga de Bateria",
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "nombre": "Estado del Relevador de Salida",
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}

nombres = {
    "voltaje del arreglo fv": "0x10",
    "corriente de carga de bateria": "0x11",
    "estado del relevador de salida": "0x15"
}
intentos = 0
max_intentos = 5
print("=== CONSULTA SEGURA PHOCOS MPPT ===")
print("Escriba 0x10, 0x11, 0x15 o el nombre del registro.")
print("Escriba salir para terminar.")
while intentos < max_intentos:
    consulta = input("\nIngrese el registro: ").strip().lower()
    if consulta == "salir":
        print("Programa finalizado.")
        break
    # Buscar primero por nombre y después por dirección
    direccion = nombres.get(consulta, consulta)

    # Consulta segura del diccionario
    registro = mppt_phocos.get(direccion)
    if registro is None:
        intentos += 1
        print("Error controlado: registro no encontrado.")
        print(f"Intentos fallidos: {intentos}/{max_intentos}")
        continue
    print("\n--- REGISTRO ENCONTRADO ---")
    print("Direccion:", direccion)
    print("Nombre:", registro.get("nombre", "No disponible"))
    print("Origen:", registro.get("hardware_source", "No disponible"))
    print("Limite maximo seguro:", registro.get("max_safe_value", "No disponible"))
    print("Bandera del sistema:", registro.get("system_flag", "No disponible"))
if intentos >= max_intentos:
    print("Limite de intentos fallidos alcanzado.")
    print("Programa finalizado por seguridad.")
