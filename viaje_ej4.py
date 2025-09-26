distancia = 225_000_000  # km

# Velocidades de 10,000 a 50,000 km/h en saltos de 10,000
for velocidad in range(10000, 50001, 10000):
    tiempo_horas = distancia / velocidad
    tiempo_dias = tiempo_horas / 24
    print(f"Velocidad: {velocidad} km/h -> Tiempo: {tiempo_dias:.2f} días")

