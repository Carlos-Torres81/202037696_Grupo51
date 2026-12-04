# JAIR DARIO TORRES BAOS
"""Módulo de control térmico para autoclave industrial (Tarea 2)."""

def ejecutar_control_autoclave():
    """Simula el ciclo de esterilización y seguridad térmica."""
    sistema_activo = True
    temperatura = 110
    ciclos = 0
    max_ciclos = 30

    while sistema_activo and ciclos < max_ciclos:
        print(f"Temperatura actual: {temperatura} °C")

        if temperatura > 130:
            print("ALERTA CRÍTICA: Parada de emergencia")
            sistema_activo = False
        elif temperatura < 115:
            print("Estado: Calentando autoclave")
            temperatura += 2
        elif 115 <= temperatura <= 121:
            print("Estado: Fase estable de esterilización")
            temperatura += 1
        else:
            print("Estado: Enfriamiento activo")
            temperatura -= 3

        ciclos += 1

    print("\nSistema finalizado.")

    if temperatura > 130:
        print("Motivo: Se superó el límite crítico de 130 °C.")
    elif ciclos >= max_ciclos:
        print("Motivo: Se alcanzó el límite de ciclos de simulación.")


if __name__ == "__main__":
    ejecutar_control_autoclave()
