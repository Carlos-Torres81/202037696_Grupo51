# Tarea 3 - Mapeo de Datasheets a Diccionarios (Escenario 2: MPU6050)
# Consulta segura de registros con .get() y control numérico de intentos
 
registro_mpu = {
    "0x3B": {"register_name": "ACCEL_XOUT_H", "bit_mask": 0xFF, "sampling_rate": 1000},
    "0x3D": {"register_name": "ACCEL_YOUT_H", "bit_mask": 0xE0, "sampling_rate": 1000},
    "0x6B": {"register_name": "PWR_MGMT_1", "bit_mask": 0x40, "sampling_rate": 100},
}
 
MAX_INTENTOS = 3  # control numérico del ciclo de búsqueda
 
def buscar_registro(entrada):
    """Busca por dirección hexadecimal o por nombre. Devuelve (direccion, datos)."""
    texto = entrada.strip()
    clave = "0x" + texto[2:].upper() if texto.lower().startswith("0x") else texto
    datos = registro_mpu.get(clave)  # acceso seguro: no lanza KeyError
    if datos is not None:
        return clave, datos
    for direccion, info in registro_mpu.items():
        if info.get("register_name", "").upper() == texto.upper():
            return direccion, info
    return None, None
 
def mostrar_registro(direccion, datos):
    print(f"\n--- Registro {direccion} ---")
    print(f"  Nombre        : {datos.get('register_name', 'N/D')}")
    print(f"  Máscara de bits: {hex(datos.get('bit_mask', 0))}")
    print(f"  Frecuencia    : {datos.get('sampling_rate', 'N/D')} Hz\n")
 
intentos = 0
while intentos < MAX_INTENTOS:
    consulta = input("Ingrese dirección (ej. 0x3B) o nombre del registro ('salir' para terminar): ")
    if consulta.strip().lower() == "salir":
        print("Programa finalizado por el usuario.")
        break
    direccion, datos = buscar_registro(consulta)
    if datos is not None:
        mostrar_registro(direccion, datos)
        break
    intentos += 1
    print(f"Registro no encontrado. Intentos restantes: {MAX_INTENTOS - intentos}\n")
else:
    print("Se alcanzó el máximo de intentos. Programa finalizado.")
