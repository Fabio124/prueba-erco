
from app import calculos
from app import consultas

print(calculos.calcular_ea(50, 700)) # Ejemplo de uso de la función calcular_ea
print(calculos.calcular_ec(120, 20)) # Ejemplo de uso de la función calcular_ec
print(calculos.calcular_ee1(50, 700)) # Ejemplo de uso de la función calcular_ee1
 


print(calculos.calcular_ee2([30, 30, 30,30], 50, [500, 600, 700,800])) # Ejemplo de uso de la función calcular_ee2 con lista de inyecciones y preciosc
print(calculos.calcular_ee2([25, 25, 25,25,10,10], 60, [500, 550, 600,800,900,1000])) # Ejemplo de uso de la función calcular_ee2 con lista de inyecciones y precios


print(consultas.obtener_tarifa(2256))
print(consultas.obtener_tarifa(2478))
print(consultas.obtener_tarifa(3222))


horas = consultas.obtener_horas(
    2256,
    "2023-09-01",
    "2023-10-01"
)

print("Cantidad de registros:", len(horas))

# Mostramos los primeros 5 registros.
for hora in horas[:5]:
    print(hora)





    # Buscamos la primera hora que tenga energía inyectada.
for hora in horas:

    if hora[1] > 0:
        print("Primera hora con inyección:")
        print("Fecha:", hora[0])
        print("Inyección:", hora[1])
        print("Precio:", hora[2])
        break








print(" ")

    # Consultamos el consumo total del servicio.
consumo = consultas.obtener_consumo_total(
    2256,
    "2023-09-01",
    "2023-10-01"
)

# Consultamos la inyección total del servicio.
inyeccion = consultas.obtener_inyeccion_total(
    2256,
    "2023-09-01",
    "2023-10-01"
)

print("Consumo total:", consumo, "kWh")
print("Inyección total:", inyeccion, "kWh")

# Calculamos el excedente tipo 1.
ee1_kwh = min(consumo, inyeccion)

# Calculamos el excedente tipo 2.
ee2_kwh = max(0, inyeccion - consumo)

print("Cantidad EE1:", ee1_kwh, "kWh")
print("Cantidad EE2:", ee2_kwh, "kWh")