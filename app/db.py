import psycopg

def obtener_conexion():
    return psycopg.connect(
        host="localhost",
        port=5433,
        dbname="erco",
        user="erco",
        password="erco123",
    )