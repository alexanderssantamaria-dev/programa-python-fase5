# Evaluación Final POA – Fase 5: Problema 5 (Matriz Horas Trabajadas)

Repositorio público correspondiente a la actividad de **Evaluación Final POA – Fase 5** del curso **Fundamentos de Programación (213022)** de la **Universidad Nacional Abierta y a Distancia (UNAD)**, Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI).

## Descripción del problema
El programa procesa una matriz con los registros de horas trabajadas de lunes a viernes por un equipo de **4 recursos**, siguiendo el formato:

`[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]`

A partir de estos datos, calcula el total de horas semanales por cada recurso y clasifica su jornada laboral según el umbral de **40 horas**:
* **Sobretiempo:** si el total de horas semanales es mayor a `40`.
* **Horario estándar:** si el total de horas semanales no supera las `40` horas (`<= 40`).

## Estructura del programa (`problema5_matriz_horas.py`)
* **`procesar_jornada_recurso(registro_recurso)`:** función modular que recibe la fila de un recurso, suma las horas trabajadas de lunes a viernes mediante una estructura repetitiva (`for`) y clasifica la jornada laboral mediante una estructura condicional (`if-else`).
* **`main()`:** define la matriz con los cuatro recursos, muestra el encabezado del reporte en consola y recorre cada fila para imprimir el nombre del recurso, el total de horas semanales y su clasificación.

## Ejecución
Desde la terminal (por ejemplo, en Visual Studio Code), ejecute:

```bash
python problema5_matriz_horas.py
