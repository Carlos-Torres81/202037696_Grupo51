# ANDRES FELIPE TORRES AGUIRRE
"""Módulo de dosificación de presión en red de gas natural (Tarea 2)."""


def ejecutar_control_gas():
    """Simula el monitoreo y regulación de presión en bar."""
    presion = 1.5

    for lectura in range(10):
        print(f"\nLectura {lectura + 1}: {presion:.1f} bar")

        if presion >= 6.0:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break
        elif presion < 2.0:
            print("Acción: Inyectando presión a la red")
            presion += 0.5
        elif presion <= 4.5:
            print("Acción: Flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Acción: Purga de emergencia abierta")
            presion -= 0.8


if __name__ == "__main__":
    ejecutar_control_gas()
