# Prueba técnica ERCO: facturación de energía
Esta es mi solución a la prueba técnica de backend. Es una API hecha con Python, FastAPI y PostgreSQL que calcula la factura de energía de un servicio para un mes: EA, EC, EE1 y EE2
Este proyecto se hace paso a paso, y se deja anotado al final qué supuestos tomé y qué le falta.

## Cómo correrlo
Necesitas Python 3.10 o superior, Docker Desktop y DBeaver o algún cliente SQL.
1. Levantar la base de datos:
```
docker compose up -d
```
2. Crear las tablas:
```
docker exec -i erco-db psql -U erco -d erco < sql/schema.sql
```
3. Cargar los CSV con DBeaver, en este orden por las llaves foráneas: services, tariffs, xm_data_hourly_per_agent, records, consumption e injection. No los subí porque el repo es público y los datos son de ERCO

4. Instalar y arrancar:
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Antes de arrancar, copia `.env.example` como `.env`. Los valores sirven para correrlo en local. La documentación de la API queda en http://localhost:8000/docs

## Endpoints

- POST /calculate-invoice: los cuatro conceptos y el total de un servicio en un mes.
- POST /calculate-concept/{concepto}: un solo concepto (EA, EC, EE1 o EE2).
- GET /client-statistics/{service_id}: total, promedio por hora y máximo de consumo e inyección.
- GET /system-load: consumo total por hora del día, sumando todos los servicios.

Los POST reciben `{ "id_service": 2256, "year": 2023, "month": 9 }`. Si el servicio no existe responde 404, y si el mes o el año no son válidos, 422.

## Cómo está organizado

Las fórmulas están en `app/calculos.py`, las consultas SQL en `app/consultas.py` y los endpoints en `app/main.py`. Separé las fórmulas del resto para poder probarlas sin base de datos.

## Decisiones

- PostgreSQL: los datos son relacionales (servicios, registros, tarifas) y casi todo se resuelve con joins y sumas.
- NUMERIC y no float: son valores de energía y de dinero, y no quise perder precisión.
- Llaves foráneas con ON DELETE CASCADE entre `records`, `consumption` e `injection`, para que no queden datos sueltos.
- Un índice en `records (id_service, record_timestamp)`, porque casi todas las consultas filtran por servicio y por rango de fechas.
- Consultas con `%s`: nunca armo el SQL pegando texto, para evitar inyección SQL.
- La tarifase busca por mercado y nivel de tensión. El CDI solo cuenta cuando el nivel es 1. En los niveles 2 y 3 las tarifas tienen el CDI vacío.
- `COALESCE` en las sumas: si un servicio no tiene datos en un mes, da 0 y no un error.


## Dudas y errores que tuve

- **EE2 me daba negativo.** El enunciado dice "consumo menos inyección", pero el ejemplo hace lo contrario. Probé con los números del ejemplo (51000 y 48000) y me quedé con inyección menos consumo.
- **EE2 me daba 0.** Tenía el `return` dentro del `for`, así que salía en la primera vuelta. Lo moví afuera.

- **La tarifa del CDI.** Creí que los CDI de services y tariffs no coincidían. Revisando con consultas vi que el CDI solo cuenta en nivel de tensión 1, y que en los niveles 2 y 3 viene vacío.
- **Errores de entorno.** `ModuleNotFoundError` por no activar el entorno virtual, y el docker-compose me quedó dentro de `.venv`, así que lo moví.


## Supuestos sin confirmar
- Tomé el total como la suma de los cuatro conceptos. El enunciado no dice cómo se combinan.
- En el enunciado, EE2 dice "consumo menos inyección", pero el ejemplo calcula "inyección menos consumo". Seguí el ejemplo.
- `/system-load` y `/client-statistics` están poco definidos en el enunciado. Los interpreté como te lo conté arriba.
- El mes lo recibo como `year` y `month` por separado.


## Lo que le falta
- Pruebas automáticas con pytest, al menos para las fórmulas.
- Abro una conexión nueva por cada consulta. Con más usuarios habría que usar un pool.
- No tiene autenticación.
- `/calculate-concept` calcula los cuatro conceptos y devuelve solo uno. Se puede mejorar.
- Algunas consultas se podrían unir para ir menos veces a la base.
- Los CSV se cargan a mano. Un script lo haría más fácil.
