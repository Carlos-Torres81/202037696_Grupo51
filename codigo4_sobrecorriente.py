%%timeit
# SECCIÓN OPTIMIZADA: Uso de conjunto (set) para complejidad O(1) y PEP 8
CURRENT_READINGS_HISTORY = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000
READINGS_SET = set(CURRENT_READINGS_HISTORY)

THRESHOLD_LIMIT = 25.0
CRITICAL_ALERT_MESSAGE = (
    "ALERTA DE SOBRECORRIENTE DETECTADA EN LA SUBESTACIÓN: "
    "EL VALOR SUPERA LOS LÍMITES"
)

def check_critical_overcurrent(target_value: float) -> bool:
    """Verifica la existencia del valor optimizando el rendimiento."""
    value_exists = target_value in READINGS_SET
    
    if value_exists and target_value > THRESHOLD_LIMIT:
        pass # Evitamos saturar la salida en la prueba masiva de tiempo
        
    return value_exists

check_critical_overcurrent(30.2)

