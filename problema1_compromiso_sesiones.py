"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes
Estudiante: Cristhian Eduardo Rodriguez Alfonso
"""

# ---------------------------------------------------------------
# Constantes con los umbrales de la lógica de negocio
# ---------------------------------------------------------------
DURACION_ALTA = 180   # segundos (estrictamente mayor)
CLICS_ALTOS = 8       # clics (estrictamente mayor)
DURACION_BAJA = 60    # segundos (estrictamente menor)
CLICS_BAJOS = 3       # clics (estrictamente menor)


# ---------------------------------------------------------------
# Módulo (función): clasificación del compromiso de una sesión
# ---------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """Recibe la duración (segundos) y los clics de una sesión
    y retorna "Alto", "Bajo" o "Medio"."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    # Matriz de datos: [ID del cliente, Duración (s), Número de clics]
    sesiones = [
        [101, 240, 12],   # Alto
        [102, 45, 10],    # Bajo (duración < 60)
        [103, 120, 5],    # Medio
        [104, 200, 2],    # Bajo (clics < 3)
        [105, 180, 8],    # Medio (caso límite)
        [106, 300, 9],    # Alto
    ]

    print("=" * 40)
    print("  INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<12}{'Compromiso':<12}")
    print("-" * 40)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{nivel:<12}")

    print("=" * 40)


if __name__ == "__main__":
    main()
