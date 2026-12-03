distancia_total_en_km = int(input('Introduce la distancia total en km: '))
total_paradas = 0
for parada in range(150000, distancia_total_en_km, 150000):
    print(f'Parada en el km {parada}')
    total_paradas += 1
print(f'Total de paradas para repostar: {total_paradas} ')