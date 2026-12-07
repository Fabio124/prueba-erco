import psycopg
import os
from dotenv import load_dotenv
load_dotenv()


def obtener_conexion():

    # Creamos la conexión utilizando las variables de entorno.
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )