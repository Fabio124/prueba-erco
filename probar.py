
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