# CARLOS ALBERTO TORRES MONTANO
"""Módulo de control para sistema de bombeo hidroeléctrico (Tarea 2)."""


def ejecutar_control_bombeo():
    """Simula la gestión de nivel mediante sensor ultrasónico."""
    nivel = 50
    monitoreo = True
    ciclos = 0
    max_ciclos = 25

    while monitoreo and ciclos < max_ciclos:
        print(f"Nivel actual del embalse: {nivel}%")

        if nivel == 0 or nivel == 100:
            print("ERROR: Falla de lectura del sensor")
            monitoreo = False
        elif nivel < 15:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += 5
        elif 15 <= nivel <= 85:
            print("Control: Operación hidráulica normal")
            nivel += 2
        else:
            print("Control: Bomba apagada - Tanque lleno")
            nivel -= 4

        ciclos += 1

    print("\nMonitoreo hidráulico finalizado.")


if __name__ == "__main__":
    ejecutar_control_bombeo()
