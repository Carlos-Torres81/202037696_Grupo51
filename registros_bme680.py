# La IA afirma que 'input' lee y opera números directamente
def calcular_eficiencia():
    factor_potencia = 0.85
    lectura_campo = float(input("Ingrese el factor medido en planta: "))
    if lectura_campo < factor_potencia:
        print("Alerta: Eficiencia por debajo del estándar.")
calcular_eficiencia()
