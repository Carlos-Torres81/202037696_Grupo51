# JESUS DAVID LOSADA CLAVIJO
"""Módulo de monitoreo y protección de banco de baterías (Tarea 2)."""

import time


def ejecutar_control_baterias():
    """Simula la regulación de voltaje y protección térmica."""
    chequeo_baterias = True
    voltios = 16.0
    ciclos = 0
    max_ciclos = 20

    while chequeo_baterias and ciclos < max_ciclos:
        print(f"Voltaje actual: {voltios:.1f} V")

        if voltios > 30:
            print("PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < 21:
            print("Protección: Desconexión de carga por descarga")
            voltios += 1.0
        elif 21 <= voltios <= 27.5:
            print("Protección: Sistema operativo en flotación")
            voltios += 0.2
        else:
            print("Protección: Disipador térmico activado")
            voltios -= 1.5

        ciclos += 1
        time.sleep(0.5)

    print("\nMonitoreo de baterías finalizado.")


if __name__ == "__main__":
    ejecutar_control_baterias()
