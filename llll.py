UMBRAL = 40

horas = [
    ["Ana",    8, 9, 8, 10, 8],
    ["Carlos", 9, 9, 9, 9, 9],
    ["Lucía",  8, 8, 8, 8, 8],
    ["Pedro",  7, 8, 6, 9, 7],
]

def calcular_jornada(fila):
    total = fila[1] + fila[2] + fila[3] + fila[4] + fila[5]
    if total > UMBRAL:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total, clasificacion

for fila in horas:
    total, clasificacion = calcular_jornada(fila)
    print(fila[0], "-", total, "horas -", clasificacion)
