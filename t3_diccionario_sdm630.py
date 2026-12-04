# ANDRES FELIPE TORRES AGUIRRE
"""Módulo de monitoreo Modbus para medidor Eastron SDM630 (Tarea 3)."""

POWER_SDM = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
    },
}

MAX_CONSULTAS = 5


def ejecutar_consulta_sdm630():
    """Inicia la consulta segura de registros del medidor SDM630."""
    contador = 0

    print("--- Sistema de Monitoreo Modbus: Eastron SDM630 ---")
    print(f"Puede realizar hasta {MAX_CONSULTAS} consultas.\n")

    while contador < MAX_CONSULTAS:
        contador += 1
        print(f"[Consulta {contador}/{MAX_CONSULTAS}]")
        direccion = input(
            "Ingrese dirección (ej. 0x00, 0x06, 0x46) o 'salir': "
        ).strip()

        if direccion.lower() == "salir":
            print("Cerrando sesión de consulta segura.")
            break

        registro = POWER_SDM.get(direccion)

        if registro:
            print(f"-> REGISTRO ENCONTRADO para {direccion}:")
            print(f"   - Fase mapeada    : {registro.get('phase', 'N/D')}")
            print(
                f"   - Formato técnico : {registro.get('data_format', 'N/D')}"
            )
            print(
                f"   - Umbral alarma   : "
                f"{registro.get('alarm_threshold', 'N/D')}"
            )
        else:
            print(f"-> ERROR: La dirección '{direccion}' no existe.")

        print("-" * 60)

    if contador >= MAX_CONSULTAS:
        print("\n[AVISO]: Se alcanzó el límite numérico de seguridad.")


if __name__ == "__main__":
    ejecutar_consulta_sdm630()
