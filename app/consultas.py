from app.db import obtener_conexion


def obtener_tarifa(id_service: int) -> tuple[float, float]:
    consulta = """
        SELECT t.cu, t.c
        FROM services s
        JOIN tariffs t ON t.id_market = s.id_market
                      AND t.voltage_level = s.voltage_level
                      AND (s.voltage_level IN (2, 3) OR t.cdi = s.cdi)
        WHERE s.id_service = %s
    """
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta, (id_service,))
            fila = cursor.fetchone()
    return float(fila[0]), float(fila[1])


#Si un servicio no tiene lecturas en ese mes, SUM devuelve vacío y float() se rompe. 
# COALESCE(SUM(...), 0) dice "si no hay nada, usa 0".
def obtener_consumo_total(id_service: int, inicio: str, fin: str) -> float:
    consulta = """
        SELECT COALESCE(SUM(c.value), 0)                                            
        FROM records r
        JOIN consumption c ON c.id_record = r.id_record
                            WHERE r.id_service = %s
                            AND r.record_timestamp >= %s
                            AND r.record_timestamp <  %s
                            
        
    """
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta, (id_service, inicio, fin))
            fila = cursor.fetchone()
    return float(fila[0])


def obtener_inyeccion_total(id_service: int) -> float:
    consulta = """
       SELECT r.id_service, SUM(i.value) as total_injection    
        FROM records r 
         JOIN injection i on r.id_record= i.id_record
                            WHERE r.record_timestamp >= '2023-09-01'
                            AND r.record_timestamp <  '2023-10-01'

        WHERE r.id_service = %s
    """
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta, (id_service,))
            fila = cursor.fetchone()
    return float(fila[0])

