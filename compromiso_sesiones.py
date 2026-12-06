# Nombre del estudiante: Juan Esteban Martínez
# Grupo: 104
# Programa: Ingeniería Electrónica
# Tutor: Javier Mauricio López Moreno
# Código Fuente: autoría propia
#
# Fase 5 - Evaluación Final POA
# Problema 1: Nivel de compromiso de sesiones de clientes en una plataforma digital
#
# Cada fila de la matriz tiene el formato:
# [ID del cliente, Duración de la sesión (segundos), Número de clics]

# Umbrales de la lógica de negocio (constantes)
DURACION_ALTA = 180   # segundos
CLICS_ALTOS = 8
DURACION_BAJA = 60    # segundos
CLICS_BAJOS = 3


def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Bajo' o 'Medio' según la duración y los clics de una sesión.

    Alto:  duración > 180 segundos y clics > 8
    Bajo:  duración < 60 segundos o clics < 3
    Medio: cualquier otro caso
    """
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


def crear_matriz_sesiones():
    """Crea la matriz inicial con 8 sesiones: [ID, duración (s), clics]."""
    return [
        [101, 240, 12],   # Alto
        [102, 45, 10],    # Bajo (duración < 60)
        [103, 120, 5],    # Medio
        [104, 300, 2],    # Bajo (clics < 3)
        [105, 180, 9],    # Medio (duración = 180, no es > 180)
        [106, 200, 8],    # Medio (clics = 8, no es > 8)
        [107, 60, 3],     # Medio (límites: 60 y 3 no son Bajo)
        [108, 400, 20],   # Alto
    ]


def mostrar_informe(matriz):
    """Imprime el ID de cada cliente con su clasificación y un resumen por nivel."""
    print("=== Informe de compromiso de sesiones ===")
    print(f"{'ID del cliente':<16}{'Clasificación':<14}")
    print("-" * 30)

    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}
    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        nivel = clasificar_compromiso(duracion, clics)
        conteo[nivel] += 1
        print(f"{id_cliente:<16}{nivel:<14}")

    print("-" * 30)
    print(f"Total de sesiones: {len(matriz)}")
    print(f"Alto: {conteo['Alto']} | Medio: {conteo['Medio']} | Bajo: {conteo['Bajo']}")


def main():
    sesiones = crear_matriz_sesiones()
    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()
