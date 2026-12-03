distancia_a_marte = 225000000
for velocidad in range(10000, 50001, 10000):
    tiempo_horas = distancia_a_marte // velocidad
    tiempo_dias = tiempo_horas // 24
    tiempo_semanas = tiempo_dias // 7
    dias_restantes = tiempo_dias % 7
    print(f'Se tardan {tiempo_semanas} semanas y {dias_restantes} días en llegar a Marte a una velocidad de {velocidad}kmh ')