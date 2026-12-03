repetir = 's'

while repetir == 's':
    distancia_km = int(input('¿Cuál es la distancia de la Tierra a la Luna?: '))
    velocidad_kmh = int(input('¿Cuál es la velocidad a la que viajan?: '))
    tiempo_horas = distancia_km // velocidad_kmh
    tiempo_dias = tiempo_horas // 24
    tiempo_semanas = tiempo_dias // 7
    dias_restantes = tiempo_dias % 7
    print(f"Tardarías {tiempo_semanas} semanas y {dias_restantes} días en llegar.")
    repetir = input('¿Desea repetir la simulación?: (s/n): ')