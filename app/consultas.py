from app.db import obtener_conexion


def obtener_tarifa(id_service: int):
    # Consulta para obtener las tarifas CU y C del servicio.
    consulta = """
        SELECT t.cu, t.c
        FROM services s
        JOIN tariffs t ON t.id_market = s.id_market
                      AND t.voltage_level = s.voltage_level
                      AND (
                        (s.voltage_level IN (2, 3) AND t.cdi IS NULL)
                        OR
                        (s.voltage_level NOT IN (2, 3) AND t.cdi = s.cdi)
                      )
        WHERE s.id_service = %s
    """
    # Abrimos la conexión con PostgreSQL.
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta, (id_service,))
            fila = cursor.fetchone()
    # Si el servicio no existe, no hay fila.
    if fila is None:
        return None
    return float(fila[0]), float(fila[1])


# Si un servicio no tiene lecturas en ese mes, SUM devuelve vacío y float() se rompe.
# COALESCE(SUM(...), 0) dice "si no hay nada, usa 0".
def obtener_consumo_total(id_service: int, inicio: str, fin: str) -> float:
    consulta = """
        SELECT COALESCE(SUM(c.value), 0)
        FROM records r
        JOIN consumption c ON c.id_record = r.id_record
                    WHERE r.id_service = %s
                    AND r.record_timestamp >= %s
                    AND r.record_timestamp < %s
    """
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta, (id_service, inicio, fin))
            fila = cursor.fetchone()
    return float(fila[0])


def obtener_inyeccion_total(id_service: int, inicio: str, fin: str) -> float:
    consulta = """
        SELECT COALESCE(SUM(i.value), 0)
        FROM records r
        JOIN injection i ON i.id_record = r.id_record
                WHERE r.id_service = %s
                AND r.record_timestamp >= %s
                AND r.record_timestamp < %s
    """
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta, (id_service, inicio, fin))
            fila = cursor.fetchone()
    return float(fila[0])


def obtener_horas(id_service: int, inicio: str, fin: str):
    consulta = """
        SELECT
            r.record_timestamp,
            i.value AS inyeccion,
            x.value AS precio
        FROM records r
        JOIN injection i ON i.id_record = r.id_record
        JOIN xm_data_hourly_per_agent x ON x.record_timestamp = r.record_timestamp
                    WHERE r.id_service = %s
                    AND r.record_timestamp >= %s
                    AND r.record_timestamp < %s
                    ORDER BY r.record_timestamp
    """
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta, (id_service, inicio, fin))
            filas = cursor.fetchall()
    return filas


def obtener_carga_por_hora():
    # Suma el consumo de todos los servicios agrupado por hora del día.
    consulta = """
        SELECT EXTRACT(HOUR FROM r.record_timestamp) AS hora,
             SUM(c.value) AS consumo_total
        FROM records r
        JOIN consumption c ON c.id_record = r.id_record
                    GROUP BY hora
                    ORDER BY hora
    """
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta)
            filas = cursor.fetchall()
    return filas


def obtener_estadisticas(id_service: int):
    # Resumen de consumo e inyección de un servicio.
    consulta = """
        SELECT COUNT(r.id_record),
               COALESCE(SUM(c.value), 0), COALESCE(AVG(c.value), 0), COALESCE(MAX(c.value), 0),
               COALESCE(SUM(i.value), 0), COALESCE(AVG(i.value), 0), COALESCE(MAX(i.value), 0)
        FROM records r
        LEFT JOIN consumption c ON c.id_record = r.id_record
        LEFT JOIN injection i ON i.id_record = r.id_record
        WHERE r.id_service = %s
    """
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta, (id_service,))
            fila = cursor.fetchone()
    return fila