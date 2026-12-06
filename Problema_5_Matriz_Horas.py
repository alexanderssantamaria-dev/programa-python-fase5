# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Evaluación Final POA - Fase 5
# Estudiante: Alexander Santamaría Sánchez (CC 79984320)
# Programa: Ingeniería Industrial
# Tutor: Diomar Antonio Pineda Cervantes
# Problema 5: Matriz Horas Trabajadas
# ==============================================================================


def procesar_jornada_recurso(registro_recurso):
    """
    Calcula la suma total de horas semanales trabajadas por un recurso
    y clasifica su jornada laboral según el umbral de 40 horas.

    Parámetros:
        registro_recurso (list): Lista con el formato
            [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]

    Retorna:
        tuple: (nombre, total_horas, clasificacion)
    """
    nombre = registro_recurso[0]
    total_horas = 0

    # Estructura repetitiva para sumar las horas de lunes a viernes (índices 1 a 5)
    for i in range(1, len(registro_recurso)):
        total_horas += registro_recurso[i]

    # Lógica de negocio: umbral de 40 horas semanales
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total_horas, clasificacion


def main():
    # Matriz con 4 recursos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Carlos Mendoza", 8, 9, 8.5, 9, 8],
        ["Laura Gómez", 8, 8, 8, 8, 8],
        ["Andrés Rojas", 9, 9.5, 8, 10, 8.5],
        ["Diana Torres", 7.5, 8, 8, 7.5, 7],
    ]

    print("=" * 72)
    print("       REPORTE SEMANAL DE HORAS TRABAJADAS Y CLASIFICACIÓN DE JORNADA")
    print("=" * 72)
    print(f"{'RECURSO':<22} | {'TOTAL HORAS':<15} | {'CLASIFICACIÓN DE JORNADA'}")
    print("-" * 72)

    # Recorrido de la matriz por cada recurso (fila)
    for fila in matriz_horas:
        nombre, total_horas, clasificacion = procesar_jornada_recurso(fila)
        print(f"{nombre:<22} | {total_horas:<15.1f} | {clasificacion}")

    print("=" * 72)


if __name__ == "__main__":
    main()
