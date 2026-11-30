import random
from biblioteca_proyecto import (
    crear_matriz_plan,
    formatear_ejercicio,
    promedio_por_columna,
)

ARCHIVO_HISTORIAL = "historial_entrenamientos.txt"


def calcular_bmr(peso, estatura, edad, sexo):
    """Calcula la Tasa Metabólica Basal (BMR)."""
    if sexo.strip().upper() == "M":
        bmr = (10 * peso) + (6.25 * estatura) - (5 * edad) + 5
    else:
        bmr = (10 * peso) + (6.25 * estatura) - (5 * edad) - 161
    return round(bmr, 1)


def calcular_tdee(bmr, factor_actividad):
    """Calcula el gasto energético diario total (TDEE)."""
    return round(bmr * factor_actividad, 1)


def calcular_calorias_objetivo(tdee, objetivo):
    """Ajusta calorías según objetivo: 1=Definición, 2=Mantenimiento, 3=Volumen."""
    match objetivo:
        case 1:
            return round(tdee - 500, 1)
        case 3:
            return round(tdee + 300, 1)
        case _:
            return round(tdee, 1)


def calcular_macros(peso, calorias_obj):
    """Calcula proteína, carbohidratos y grasas en gramos."""
    proteina = round(peso * 2.0, 1)
    grasas = round(peso * 0.9, 1)
    carbos = round(max(calorias_obj - (proteina * 4 + grasas * 9), 0.0) / 4, 1)
    return proteina, carbos, grasas


def calcular_1rm(peso, reps):
    """Estima el 1RM con la fórmula de Epley."""
    if reps <= 1:
        return round(float(peso), 1)
    return round(peso * (1 + reps / 30), 1)


def clasificar_fuerza(rm, peso_corporal):
    """Clasifica el nivel de fuerza relativa respecto al peso corporal."""
    if peso_corporal <= 0:
        return "Sin peso registrado (registra tu perfil en Opción 1)"
    ratio = rm / peso_corporal
    if ratio < 0.75:
        return "Principiante"
    elif ratio < 1.25:
        return "Intermedio"
    elif ratio < 1.75:
        return "Avanzado"
    else:
        return "Élite"


def generar_rutina():
    """Genera una rutina mezclando ejercicios con split, shuffle y join."""
    base = "Press de Banca,Sentadilla Libre,Peso Muerto,Dominadas,Press Militar,Remo con Barra"
    ejercicios = [formatear_ejercicio(e) for e in base.split(",")]
    random.shuffle(ejercicios)
    print("\nRutina sugerida para hoy:", " -> ".join(ejercicios[:4]))


def cargar_historial(nombre_archivo=ARCHIVO_HISTORIAL):
    """Lee el historial desde un archivo de texto ('r')."""
    historial = []
    try:
        archivo = open(nombre_archivo, "r", encoding="utf-8")
        for linea in archivo:
            partes = linea.strip().split("|")
            if len(partes) == 5:
                historial.append([
                    formatear_ejercicio(partes[0]),
                    float(partes[1]),
                    int(partes[2]),
                    float(partes[3]),
                    partes[4].strip(),
                ])
        archivo.close()
    except FileNotFoundError:
        pass
    return historial


def guardar_historial(historial, nombre_archivo=ARCHIVO_HISTORIAL):
    """Guarda el historial en un archivo de texto ('w')."""
    archivo = open(nombre_archivo, "w", encoding="utf-8")
    for reg in historial:
        archivo.write(f"{reg[0]}|{reg[1]}|{reg[2]}|{reg[3]}|{reg[4]}\n")
    archivo.close()


def mostrar_historial(historial):
    """Muestra el historial usando enumerate() y ordena por 1RM con sorted()."""
    print("\n--- HISTORIAL DE ENTRENAMIENTOS ---")
    if not historial:
        print("No hay registros guardados.")
        return

    for i, reg in enumerate(historial, start=1):
        print(f"{i}. {reg[0]} | {reg[1]} kg x {reg[2]} reps | 1RM: {reg[3]} kg ({reg[4]})")

    ordenado = sorted(historial, key=lambda x: x[3], reverse=True)
    print(f"\nMejor marca registrada: {ordenado[0][0]} con {ordenado[0][3]} kg de 1RM.")


def mostrar_matriz_progreso(historial):
    """Genera y recorre una matriz 4xN de progresión a partir del historial."""
    print("\n--- MATRIZ DE PROGRESIÓN DE CARGAS (4 SEMANAS) ---")
    print("¿Qué hace esta tabla?")
    print("Toma hasta 3 ejercicios de tu historial y calcula cuánto peso (en kg)")
    print("debes levantar cada semana (subiendo 2.5% semanal) para progresar de forma segura.\n")

    if not historial:
        print("Aún no tienes ejercicios guardados. Registra al menos uno en la Opción 2.")
        return

    ejercicios = []
    for reg in historial:
        if reg[0] not in ejercicios and len(ejercicios) < 3:
            ejercicios.append(reg[0])

    mejor_1rm = max(reg[3] for reg in historial)
    matriz = crear_matriz_plan(ejercicios, round(mejor_1rm * 0.75, 1))

    print("Columnas (Ejercicios):", " | ".join(ejercicios))
    for semana, fila in enumerate(matriz, start=1):
        cargas = " | ".join(f"{peso} kg" for peso in fila)
        print(f"Semana {semana}: {cargas}")

    print("\nPromedio de carga por ejercicio durante el mes:")
    for ej, prom in promedio_por_columna(matriz, ejercicios):
        print(f"  - {ej}: {prom} kg")


def main():
    perfil = []
    historial = cargar_historial()
    actividades = [
        ["Sedentario", 1.2, "Trabajo de escritorio, casi sin ejercicio"],
        ["Ligero", 1.375, "Ejercicio ligero o deporte 1-3 días/semana"],
        ["Moderado", 1.55, "Entrenamiento moderado 3-5 días/semana"],
        ["Alto", 1.725, "Entrenamiento intenso 6-7 días/semana o trabajo físico"],
    ]

    opcion = 0
    while opcion != 6:
        print("\n=== GESTOR DE RENDIMIENTO FÍSICO ===")
        print("1. Perfil y nutrición")
        print("2. Calcular 1RM y guardar")
        print("3. Ver historial / Borrar último")
        print("4. Rutina aleatoria")
        print("5. Matriz de progresión")
        print("6. Salir y guardar")

        opcion = int(input("Elige una opción (1-6): "))

        match opcion:
            case 1:
                print("\n--- REGISTRO DE PERFIL Y NUTRICIÓN ---")
                nombre = input("Nombre: ").strip().title()
                edad = int(input("Edad (años): "))
                peso = float(input("Peso corporal (kg): "))
                estatura = float(input("Estatura (cm): "))
                sexo = input("Sexo biológico (M/F): ").strip().upper()

                print("\nSelecciona tu nivel de actividad diaria:")
                for i, act in enumerate(actividades, start=1):
                    print(f"  {i}. {act[0]} ({act[1]}) -> {act[2]}")
                factor = actividades[int(input("Actividad (1-4): ")) - 1][1]

                print("\nSelecciona tu objetivo físico:")
                print("  1. Definición (bajar grasa / déficit calórico)")
                print("  2. Mantenimiento (conservar peso actual)")
                print("  3. Volumen (ganar masa muscular / superávit)")
                objetivo = int(input("Objetivo (1-3): "))

                bmr = calcular_bmr(peso, estatura, edad, sexo)
                tdee = calcular_tdee(bmr, factor)
                calorias = calcular_calorias_objetivo(tdee, objetivo)
                macros = calcular_macros(peso, calorias)
                perfil = [nombre, peso, calorias, macros]

                print(f"\n{nombre} | BMR: {bmr} kcal | TDEE: {tdee} kcal | Meta: {calorias} kcal/día")
                print(f"Macros -> Proteína: {macros[0]}g | Carbohidratos: {macros[1]}g | Grasas: {macros[2]}g")

            case 2:
                print("\n--- CÁLCULO DE FUERZA MÁXIMA (1RM) ---")
                print("Ingresa un ejercicio que hayas hecho y con cuánto peso/repeticiones lo lograste.")
                print("Ejemplos: Press de banca, Sentadilla libre, Peso muerto, Dominadas.")
                ejercicio = formatear_ejercicio(input("Nombre del ejercicio: "))
                peso = float(input("Peso levantado (kg): "))
                reps = int(input("Repeticiones completadas (1-30): "))

                rm = calcular_1rm(peso, reps)
                peso_corp = perfil[1] if len(perfil) > 1 else 0.0
                nivel = clasificar_fuerza(rm, peso_corp)

                historial.append([ejercicio, peso, reps, rm, nivel])
                guardar_historial(historial)
                print(f"\nGuardado: {ejercicio} -> Tu 1RM estimado es {rm} kg ({nivel}).")

            case 3:
                mostrar_historial(historial)
                if historial and input("\n¿Deseas borrar el último registro? (S/N): ").strip().upper() == "S":
                    eliminado = historial.pop()
                    guardar_historial(historial)
                    print(f"Eliminado: {eliminado[0]}")

            case 4:
                generar_rutina()

            case 5:
                mostrar_matriz_progreso(historial)

            case 6:
                guardar_historial(historial)
                print("Historial guardado en 'historial_entrenamientos.txt'. ¡Hasta luego!")

            case _:
                print("Opción no válida.")


if __name__ == "__main__":
    main()
