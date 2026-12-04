# ESCENARIO 2: Dosificación de presión en red de gas natural
presion = 1.5  # Presión inicial en bar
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