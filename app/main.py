from datetime import date

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app import calculos
from app import consultas


app = FastAPI(
    title="Sistema de Facturación ERCO",
    description="API para calcular conceptos de energía eléctrica",
    version="1.0.0"
)


class FacturaRequest(BaseModel):
    id_service: int
    year: int = Field(ge=2000, le=2100)
    month: int = Field(ge=1, le=12)


@app.get("/")
def inicio():
    return {"mensaje": "API de facturación funcionando"}


@app.post("/calculate-invoice")
def calcular_factura(datos: FacturaRequest):

    inicio_mes = date(datos.year, datos.month, 1)

    if datos.month == 12:
        fin_mes = date(datos.year + 1, 1, 1)
    else:
        fin_mes = date(datos.year, datos.month + 1, 1)

    try:
        # Consultamos las tarifas del servicio.
        tarifa = consultas.obtener_tarifa(datos.id_service)
        if tarifa is None:
            raise HTTPException(status_code=404, detail="El servicio no existe")
        tarifa_cu, tarifa_c = tarifa

        # Consultamos el consumo y la inyección del mes.
        consumo = consultas.obtener_consumo_total(
            datos.id_service, inicio_mes, fin_mes
        )

        inyeccion = consultas.obtener_inyeccion_total(
            datos.id_service, inicio_mes, fin_mes
        )

        # Consultamos los datos horarios para calcular EE2.
        horas = consultas.obtener_horas(
            datos.id_service, inicio_mes, fin_mes
        )

        inyecciones_horarias = [float(hora[1]) for hora in horas]
        precios_horarios = [float(hora[2]) for hora in horas]

        # Calculamos los cuatro conceptos.
        ea = calculos.calcular_ea(consumo, tarifa_cu)
        ec = calculos.calcular_ec(inyeccion, tarifa_c)

        cantidad_ee1 = min(consumo, inyeccion)
        ee1 = calculos.calcular_ee1(cantidad_ee1, tarifa_cu)

        ee2 = calculos.calcular_ee2(
            inyecciones_horarias, consumo, precios_horarios
        )

        total = ea + ec + ee1 + ee2

        return {
            "id_service": datos.id_service,
            "periodo": datos.year * 100 + datos.month,
            "consumo_kwh": consumo,
            "inyeccion_kwh": inyeccion,
            "EA": ea,
            "EC": ec,
            "EE1": ee1,
            "EE2": ee2,
            "total": total
        }

    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))