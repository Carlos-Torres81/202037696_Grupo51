# Autor: Andres Felipe Torres (aftorres9724-design)
power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52
    }
}

# Control numérico del ciclo para prevenir desbordamiento de memoria
max_consultas = 5
contador = 0

print("--- Sistema de Monitoreo Modbus: Eastron SDM630 ---")
print(f"Búsqueda activa. Puede realizar hasta {max_consultas} consultas.\n")

while contador < max_consultas:
    contador += 1
    print(f"[Consulta {contador}/{max_consultas}]")
    
    # Captura de datos interactiva en la terminal
    direccion = input("Ingrese la dirección hexadecimal a consultar (ej. 0x00, 0x06, 0x46) o 'salir': ").strip()
    
    # Criterio de parada por intención directa del usuario
    if direccion.lower() == 'salir':
        print("Cerrando sesión de consulta segura.")
        break
        
    # Acceso seguro mediante método .get() para evitar excepciones 'KeyError'
    registro = power_sdm.get(direccion)
    
    if registro:
        print(f"-> REGISTRO ENCONTRADO para {direccion}:")
        print(f"   - Fase mapeada: {registro['phase']}")
        print(f"   - Formato técnico: {registro['data_format']}")
        print(f"   - Umbral de alarma: {registro['alarm_threshold']}")
    else:
        print(f"-> ERROR CONTROLADO: La dirección '{direccion}' no existe en el mapa de memoria.")
    
    print("-" * 60)

# Mensaje automático tras agotar el contador establecido
if contador >= max_consultas:
    print("\n[AVISO]: Se alcanzó el límite numérico de seguridad. Ciclo de ejecución finalizado.")