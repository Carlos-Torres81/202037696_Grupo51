# CARLOS ALBERTO TORRES MONTANO
"""Módulo de consulta de registros I2C para sensor MPU6050 (Tarea 3)."""

REGISTRO_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}

MAX_INTENTOS = 3


def buscar_registro_mpu(entrada):
    """Busca un registro por dirección hexadecimal o nombre."""
    texto = entrada.strip()
    if texto.lower().startswith("0x"):
        clave = "0x" + texto[2:].upper()
    else:
        clave = texto

    datos = REGISTRO_MPU.get(clave)
    if datos is not None:
        return clave, datos

    for direccion, info in REGISTRO_MPU.items():
        if info.get("register_name", "").upper() == texto.upper():
            return direccion, info

    return None, None


def mostrar_registro_mpu(direccion, datos):
    """Imprime las especificaciones técnicas del registro MPU6050."""
    print(f"\n--- Registro {direccion} ---")
    print(f"  Nombre         : {datos.get('register_name', 'N/D')}")
    print(f"  Máscara de bits: {hex(datos.get('bit_mask', 0))}")
    print(f"  Frecuencia     : {datos.get('sampling_rate', 'N/D')} Hz\n")


def ejecutar_consulta_mpu6050():
    """Inicia la sesión interactiva de búsqueda segura en MPU6050."""
    intentos = 0
    while intentos < MAX_INTENTOS:
        consulta = input(
            "Ingrese dirección (ej. 0x3B), nombre o 'salir': "
        )
        if consulta.strip().lower() == "salir":
            print("Consulta MPU6050 finalizada por el usuario.")
            break

        direccion, datos = buscar_registro_mpu(consulta)
        if datos is not None:
            mostrar_registro_mpu(direccion, datos)
            break

        intentos += 1
        restantes = MAX_INTENTOS - intentos
        print(f"Registro no encontrado. Intentos restantes: {restantes}\n")
    else:
        print("Se alcanzó el máximo de intentos permitidos.")


if __name__ == "__main__":
    ejecutar_consulta_mpu6050()
