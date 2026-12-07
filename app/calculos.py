

# Calculando el costo total de energía eléctrica (EA) en base al consumo y la tarifa.
#     consumo_kwh : El consumo de energía en kWh.
#     tarifa_cu : La tarifa por kWh.
# Returns:
#      El costo total de energía eléctrica.
  
def calcular_ea(consumo_kwh: float, tarifa_cu: float):
    
    return consumo_kwh * tarifa_cu



# Calculando el costo total de energía consumida (EC) en base a la inyección y la tarifa.
#     inyeccion_kwh (float): La cantidad de energía inyectada en kWh.
#     tarifa_c (float): La tarifa por kWh para la energía consumida.
# Returns:
#     float: El costo total de energía consumida.   



def calcular_ec(inyeccion_kwh: float, tarifa_c: float):
    
    return inyeccion_kwh * tarifa_c




# Calculando el costo total de energía eléctrica (EE1) en base al valor real y la tarifa.
#     cantidad_kwh: El valor menor entre inyeccion  el consumo 
#     tarifa_cu: La tarifa por kWh.
# Returns:
#     float: El costo total de energía eléctrica.

def calcular_ee1( cantidad_kwh: float, tarifa_cu: float):      

    return cantidad_kwh * (-tarifa_cu)
   


# Calculando el costo total de energía eléctrica (EE2) en base a la inyección y el consumo.
#     inyeccion_kwh (float): La cantidad de energía inyectada en kWh.
#     consumo_kwh (float): La cantidad de energía consumida en kWh.
# Returns:
#     float: El costo total de energía eléctrica.

def calcular_ee2(inyeccion_kwh:list[float], consumo_kwh: float, lista_precios_kwh: list[float])-> float:
    
        
        
    inyeccion_acumulada=0
    inyeccion_acumulada_real=0
    excesos_acumulados=[] # Aquí guardamos el exceso acumulado.
    exceso_anterior=0

    # Validamos que exista un precio para cada hora de inyección.
    if len(inyeccion_kwh) != len(lista_precios_kwh):
        raise ValueError("La cantidad de inyecciones y precios debe ser igual")

    
    for inyeccion_hora in inyeccion_kwh : # Recorremos la inyección de cada hora.
        
        inyeccion_acumulada+=inyeccion_hora
        exceso =max(0, inyeccion_acumulada-consumo_kwh)
        excesos_acumulados.append(exceso)# Guardamos el exceso acumulado
       

    excesos = []
    for exceso_acumulado in excesos_acumulados:
        exceso_hora=exceso_acumulado-exceso_anterior  # Calculamos cuánto exceso nuevo apareció en esta hora.
        exceso_anterior=exceso_acumulado
        excesos.append(exceso_hora) # Guardamos el exceso correspondiente a esta hora.
           
    
    # Calculamos el valor económico del EE2
    precios_hora=lista_precios_kwh  
    ee2 = 0

    for cantidad, precio in zip(excesos, precios_hora):
        ee2 += cantidad * precio

    return ee2




