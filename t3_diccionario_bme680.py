# JAIR DARIO TORRES BAOS 
"""Módulo de consulta de registros I2C para sensor BME680 (Tarea 3)."""

MAPA_BME680 = {
    "0x60": {
        "nombre": "STATUS_REG",
        "status": False,
        "calib_val": 14,
        "limit": 100,
    },
    "0x61": {
        "nombre": "CHIP_ID",
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "nombre": "CONFIG_REG",
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}

MAX_INTENTOS = 3


def ejecutar_consulta_bme680():
    """Inicia la consulta segura de registros del sensor BME680."""
    contador_intentos = 0
    registro_encontrado = None

    print("=" * 50)
    print("   SISTEMA DE CONSULTA SEGURA - BME680 (I2C)")
    print("=" * 50)

    while contador_intentos < MAX_INTENTOS:
        contador_intentos += 1
        print(f"\n[Intento {contador_intentos} de {MAX_INTENTOS}]")
        direccion = input(
            "Ingrese dirección hexadecimal (ej. 0x61): "
        ).strip()

        registro_encontrado = MAPA_BME680.get(direccion)

        if registro_encontrado is not None:
            print("\n--- REGISTRO ENCONTRADO DE FORMA SEGURA ---")
            print(f"  > Dirección Hex   : {direccion}")
            nombre = registro_encontrado.get("nombre", "N/A")
            estado = registro_encontrado.get("status", "N/A")
            calib = registro_encontrado.get("calib_val", "N/A")
            limite = registro_encontrado.get("limit", "N/A")
            print(f"  > Nombre Registro : {nombre}")
            print(f"  > Estado (Status) : {estado}")
            print(f"  > Val. Calibración: {calib}")
            print(f"  > Límite Máximo   : {limite}")
            print("-" * 45)
            break

        print(f"\n[ERROR]: La dirección '{direccion}' no existe.")

    if contador_intentos >= MAX_INTENTOS and registro_encontrado is None:
        print("\n[ALERTA]: Límite máximo de búsquedas alcanzado.")


if __name__ == "__main__":
    ejecutar_consulta_bme680()
