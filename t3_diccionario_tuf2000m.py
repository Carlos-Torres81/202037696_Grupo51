# JESUS DAVID LOSADA CLAVIJO 
"""Módulo de consulta Modbus para caudalímetro TUF-2000M (Tarea 3)."""

MODBUS_TUF = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1, "modbus_type": "Holding"},
    "0x03": {"unit": "m/s", "multiplier": 0.01, "modbus_type": "Input"},
    "0x09": {"unit": "m3", "multiplier": 1.0, "modbus_type": "Holding"},
}

MAX_CONSULTAS = 5


def ejecutar_consulta_tuf2000m():
    """Inicia la sesión de consulta segura para el TUF-2000M."""
    consultas_realizadas = 0

    print("=" * 50)
    print(" SISTEMA DE CONSULTA DE REGISTROS - TUF-2000M")
    print(f" Límite de seguridad: {MAX_CONSULTAS} consultas por sesión")
    print("=" * 50)
    print("Registros disponibles: 0x01, 0x03, 0x09")

    while consultas_realizadas < MAX_CONSULTAS:
        prompt = (
            f"\n[Consulta {consultas_realizadas + 1}/{MAX_CONSULTAS}] "
            "Ingrese dirección Hexadecimal (o 'salir'): "
        )
        direccion = input(prompt).strip().lower()

        if direccion == "salir":
            print("Terminando la sesión de consulta de forma segura...")
            break

        especificaciones = MODBUS_TUF.get(direccion)

        if especificaciones is not None:
            print(f" [+] Especificaciones para registro '{direccion}':")
            unidad = especificaciones.get("unit", "N/A")
            mult = especificaciones.get("multiplier", "N/A")
            tipo = especificaciones.get("modbus_type", "N/A")
            print(f"     - Unidad de medida : {unidad}")
            print(f"     - Multiplicador    : {mult}")
            print(f"     - Tipo de Registro : {tipo}")
        else:
            print(f" [-] ADVERTENCIA: '{direccion}' no existe en memoria.")
            print("     Verifique el Datasheet e intente nuevamente.")

        consultas_realizadas += 1

    if consultas_realizadas >= MAX_CONSULTAS:
        print("\n[AVISO]: Se alcanzó el límite máximo de consultas.")


if __name__ == "__main__":
    ejecutar_consulta_tuf2000m()
