"""Sistema Integrado de Control y Monitoreo Industrial - Grupo 51."""

from t2_control_autoclave import ejecutar_control_autoclave
from t2_control_baterias import ejecutar_control_baterias
from t2_control_bombeo import ejecutar_control_bombeo
from t2_control_gas import ejecutar_control_gas
from t3_diccionario_bme680 import ejecutar_consulta_bme680
from t3_diccionario_mpu6050 import ejecutar_consulta_mpu6050
from t3_diccionario_sdm630 import ejecutar_consulta_sdm630
from t3_diccionario_tuf2000m import ejecutar_consulta_tuf2000m


def mostrar_menu():
    """Despliega las opciones disponibles del sistema integrado."""
    print("\n" + "=" * 56)
    print("   SISTEMA INTEGRADO DE AUTOMATIZACIÓN - GRUPO 51")
    print("=" * 56)
    print(" --- MÓDULOS DE CONTROL DE PROCESOS (TAREA 2) ---")
    print("  1. Control térmico de autoclave")
    print("  2. Dosificación de presión en red de gas")
    print("  3. Sistema de bombeo hidroeléctrico")
    print("  4. Monitoreo de banco de baterías")
    print(" --- MÓDULOS DE MAPEO DE REGISTROS (TAREA 3) ---")
    print("  5. Consulta de registros sensor MPU6050 (I2C)")
    print("  6. Consulta de registros sensor BME680 (I2C)")
    print("  7. Consulta de registros medidor SDM630 (Modbus)")
    print("  8. Consulta de registros caudalímetro TUF-2000M (Modbus)")
    print("  0. Salir del sistema")
    print("=" * 56)


def main():
    """Ejecuta el bucle principal de selección de módulos."""
    opciones = {
        "1": ejecutar_control_autoclave,
        "2": ejecutar_control_gas,
        "3": ejecutar_control_bombeo,
        "4": ejecutar_control_baterias,
        "5": ejecutar_consulta_mpu6050,
        "6": ejecutar_consulta_bme680,
        "7": ejecutar_consulta_sdm630,
        "8": ejecutar_consulta_tuf2000m,
    }

    while True:
        mostrar_menu()
        seleccion = input("Seleccione una opción (0-8): ").strip()

        if seleccion == "0":
            print("Cerrando el sistema integrado. ¡Hasta pronto!")
            break

        accion = opciones.get(seleccion)
        if accion is not None:
            print()
            accion()
        else:
            print("\n[ERROR]: Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()
