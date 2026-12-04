"""
Fase 5 - Evaluación Final POA
Problema 1: Evaluación del nivel de compromiso de sesiones de clientes
a partir de una matriz [ID del Cliente, Duración (s), Número de clics].
"""

# Matriz inicial con al menos 5 sesiones de clientes:
# [id_cliente, duracion_segundos, numero_clics]
SESIONES_CLIENTES = [
    ["CLI-001", 240, 12],   # Alto: duracion > 180 y clics > 8
    ["CLI-002", 45, 6],     # Bajo: duracion < 60
    ["CLI-003", 120, 2],    # Bajo: clics < 3
    ["CLI-004", 150, 6],    # Medio: ni alto ni bajo
    ["CLI-005", 200, 5],    # Medio: duracion > 180, pero clics <= 8
    ["CLI-006", 90, 10],    # Medio: clics > 8, pero duracion <= 180
]


def clasificar_compromiso(duracion_segundos: float, numero_clics: int) -> str:
    """
    Calcula la clasificación de compromiso de una sesión según su duración y clics.

    Reglas:
    - "Alto": duracion_segundos > 180 y numero_clics > 8
    - "Bajo": duracion_segundos < 60 o numero_clics < 3
    - "Medio": cualquier otro caso
    """
    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(matriz_sesiones: list[list]) -> None:
    """
    Recorre la matriz de sesiones e imprime el informe con el ID del cliente
    y su clasificación final de compromiso.
    """
    print("=" * 45)
    print("INFORME DE COMPROMISO DE SESIONES")
    print("=" * 45)
    print(f"{'ID Cliente':<15} | {'Nivel de Compromiso':<20}")
    print("-" * 45)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} | {nivel:<20}")

    print("=" * 45)


if __name__ == "__main__":
    generar_informe_compromiso(SESIONES_CLIENTES)