# -*- coding: utf-8 -*-
# ============================================================
# Estudiante: Henry Mauricio Ramos Gama
# Grupo: 213022_377
# Programa: Ingeniería en Telecomunicaciones
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 5: Horas trabajadas por semana y clasificación de la jornada
# Código fuente: autoría propia
# ============================================================

# Constante: límite de horas para considerar sobretiempo
LIMITE_HORAS = 40

# Matriz con los datos del equipo.
# Cada fila tiene el formato:
# [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
EQUIPO = [
    ["Ana",    8, 8, 8, 8, 8],
    ["Luis",   9, 9, 8, 9, 10],
    ["Marta",  6, 7, 6, 5, 6],
    ["Carlos", 8, 8, 9, 8, 9],
]


def calcular_total_horas(fila):
    """Suma las horas trabajadas de lunes a viernes de un recurso.

    La posición 0 de la fila es el nombre, por eso el recorrido
    empieza en la posición 1 (lunes) y va hasta el final (viernes).
    """
    total = 0
    for i in range(1, len(fila)):
        total = total + fila[i]
    return total


def clasificar_jornada(total_horas):
    """Clasifica la jornada según el total de horas de la semana.

    Devuelve 'Sobretiempo' si supera el límite de 40 horas;
    en caso contrario devuelve 'Horario estándar'.
    """
    if total_horas > LIMITE_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def generar_informe(equipo):
    """Recorre la matriz y muestra, por cada recurso, el total de
    horas de la semana y la clasificación de su jornada."""
    print("------ INFORME SEMANAL DE HORAS ------")
    for fila in equipo:
        nombre = fila[0]
        total = calcular_total_horas(fila)
        clasificacion = clasificar_jornada(total)
        print(f"{nombre}: {total} horas - {clasificacion}")


if __name__ == "__main__":
    generar_informe(EQUIPO)
