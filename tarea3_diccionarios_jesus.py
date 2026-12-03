# Nombre: Jesus david losada

def iniciar_consulta():
    #creamos el diccionario donde se crean 3 direcciones con 3 caracteristicas diferentes
    modbus_tuf = {
        "0x01": {"unit": "m3/h", "multiplier": 0.1, "modbus_type": "Holding"},
        "0x03": {"unit": "m/s",  "multiplier": 0.01, "modbus_type": "Input"},
        "0x09": {"unit": "m3",   "multiplier": 1.0,  "modbus_type": "Holding"}
    }

    # limito el numero de consultas maximos
    MAX_CONSULTAS = 5
    consultas_realizadas = 0

    print("==================================================")
    print(" SISTEMA DE CONSULTA DE REGISTROS - TUF-2000M")
    print(f" Límite de seguridad: {MAX_CONSULTAS} consultas por sesión")
    print("==================================================")
    print("Registros disponibles: 0x01, 0x03, 0x09")

    while consultas_realizadas < MAX_CONSULTAS:
        # Interfaz de entrada
        direccion = input(f"\n[Consulta {consultas_realizadas + 1}/{MAX_CONSULTAS}] Ingrese la dirección Hexadecimal (o 'salir'): ").strip().lower()
        
        if direccion == 'salir':
            print("Terminando la sesión de consulta de forma segura...")
            break

        # BÚSQUEDA SEGURA: Uso del método .get() para evitar KeyError
        especificaciones = modbus_tuf.get(direccion)

        # Validación e impresión ordenada
        if especificaciones is not None:
            print(f" [+] Especificaciones encontradas para el registro '{direccion}':")
            # También usamos .get() internamente por seguridad en las subclaves
            print(f"     - Unidad de medida : {especificaciones.get('unit', 'N/A')}")
            print(f"     - Multiplicador    : {especificaciones.get('multiplier', 'N/A')}")
            print(f"     - Tipo de Registro : {especificaciones.get('modbus_type', 'N/A')}")
        else:
            print(f" [-] ADVERTENCIA: La dirección '{direccion}' no existe en el mapa de memoria.")
            print("     Verifique el Datasheet e intente nuevamente.")

        consultas_realizadas += 1

    # Cierre de ciclo por límite numérico
    if consultas_realizadas == MAX_CONSULTAS:
        print("\n[!] Límite máximo de consultas iterativas alcanzado.")
        print("[!] Ciclo detenido por protocolo de prevención de desbordamiento de memoria.")

# Ejecutar la función principal
if __name__ == "__main__":
    iniciar_consulta()