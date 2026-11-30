def formatear_ejercicio(texto):
    """Limpia espacios y deja el nombre del ejercicio con formato capitalizado."""
    return " ".join(texto.strip().split()).title()


def crear_matriz_plan(ejercicios, peso_base):
    """
    Crea una matriz (lista de listas) de 4 semanas x ejercicios con cargas
    progresivas en kg.
    """
    if not ejercicios or peso_base <= 0:
        return []

    factores = [1.0, 1.025, 1.05, 1.075]
    matriz = []
    for factor in factores:
        fila = [round(peso_base * factor, 1) for _ in ejercicios]
        matriz.append(fila)
    return matriz


def promedio_por_columna(matriz, ejercicios):
    """Recorre la matriz por columnas (ejercicios) y calcula su promedio en kg."""
    if not matriz or not ejercicios:
        return []

    resultados = []
    for col in range(len(ejercicios)):
        suma = 0.0
        for fila in range(len(matriz)):
            suma += matriz[fila][col]
        resultados.append((ejercicios[col], round(suma / len(matriz), 1)))
    return resultados