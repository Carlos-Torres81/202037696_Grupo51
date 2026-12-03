# Jesus david losada 
chequeo_baterias = True # activa el ciclo
voltios = 16            # se inicializa la variable voltios en 16
import time             # me da un tiempo de ejecucion entre valor y valor

while chequeo_baterias: # se inicia el ciclo
 print("Voltaje actual:", voltios, "V") # anexe esta linea para que me muestre el voltaje actual
 if voltios > 30:       # se compara el voltaje inicial y si es mayor a 30 muestre un mensaje
  print ("PELIGRO: Sobretension extrema. Fusible abierto.") # imprime el mensaje
  chequeo_baterias = False  #apaga el ciclo while
 elif voltios < 21:         #compara el voltaje y si es menor a 21 muestra mensaje
  print ("proteccion: desconexion de carga por descarga") # imprime el mensaje
  voltios += 1.0   # aumenta la variable de voltios de 1 en 1
 elif voltios >= 21 and voltios <= 27.5: # se aplica una condicional con un operador logico para que este en ese rango
  print ("proteccion: sistema operativo en flotacion") # imprime el mensaje
  voltios += 0.2  # aumenta la variable voltios de 0.2 en 0.2
 else: # si no se cumplen las compraciones anteriores se ejecuta las lineas siguientes
  print ("proteccion: disipador termico activado") # imprime el mensaje
  voltios -= 1.5  # disminuye la variable voltios de 1.5 en 1.5
 time.sleep(2)