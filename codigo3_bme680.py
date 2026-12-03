# Diccionario anidado corregido (Modelo virtual de registros)
mapa_bme680 = {
    "0x60": {
        "nombre": "STATUS_REG",
        "status": False,
        "calib_val": 14,
        "limit": 100
    },
    "0x61": {
        "nombre": "CHIP_ID",
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "nombre": "CONFIG_REG",
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Control numérico de intentos para evitar ciclos infinitos y desbordamientos de memoria
MAX_INTENTOS = 3
contador_intentos = 0

print("==================================================")
print("     SISTEMA DE CONSULTA SEGURA - BME680 (I2C)    ")
print("==================================================")

while contador_intentos < MAX_INTENTOS:
    contador_intentos += 1
    print(f"\n[Intento {contador_intentos} de {MAX_INTENTOS}]")
    
    # Solicitud de entrada al usuario
    direccion = input("Ingrese la dirección hexadecimal del registro (ej. 0x61): ").strip()
    
    # Búsqueda SEGURA mediante el método .get()
    registro_encontrado = mapa_bme680.get(direccion)
    
    if registro_encontrado is not None:
        print("\n--- ¡REGISTRO ENCONTRADO DE FORMA SEGURA! ---")
        print(f"  > Dirección Hex:    {direccion}")
        
        # Búsqueda segura de sub-claves internas
        print(f"  > Nombre Registro:  {registro_encontrado.get('nombre', 'N/A')}")
        print(f"  > Estado (Status):  {registro_encontrado.get('status', 'N/A')}")
        print(f"  > Val. Calibración: {registro_encontrado.get('calib_val', 'N/A')}")
        print(f"  > Límite Máximo:    {registro_encontrado.get('limit', 'N/A')}")
        print("---------------------------------------------")
        break  # Finaliza la búsqueda exitosamente
    else:
        print(f"\n[ERROR CONTROLADO]: La dirección '{direccion}' no existe en el mapa de memoria.")
        print("Acceso denegado/no encontrado mediante el método seguro .get().")

if contador_intentos >= MAX_INTENTOS and registro_encontrado is None:
    print("\n==================================================")
    print(" [ALERTA DE SEGURIDAD]: Se alcanzó el límite máximo de búsquedas.")
    print(" Ciclo finalizado para evitar desbordamiento de memoria.")
    print("==================================================")
