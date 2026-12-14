from src.modelos import COLUMNAS, FILAS
from src.taquilla import (
    CineMaxError,
    GestorCineMax,
)


def leer_entero(mensaje: str) -> int:
    """Lee un número entero con manejo de ValueError."""
    while True:
        raw = input(mensaje).strip()
        try:
            return int(raw)
        except ValueError:
            print("Entrada inválida: debes ingresar un número entero.")


def seleccionar_dia(gestor: GestorCineMax) -> int:
    """Muestra los días numerados (1-7) y devuelve el índice elegido."""
    dias = gestor.listar_dias()
    print("\n--- DÍAS DE LA SEMANA ---")
    for idx, dia in enumerate(dias, start=1):
        print(f"{idx}. {dia}")
    return leer_entero(f"Selecciona un día (1-{len(dias)}): ")


def seleccionar_funcion_del_dia(gestor: GestorCineMax, indice_dia: int) -> tuple[str, int]:
    """Muestra las funciones del día elegido y devuelve (dia, indice_funcion)."""
    dia, funciones = gestor.obtener_funciones_dia(indice_dia)
    print(f"\n--- FUNCIONES DEL {dia.upper()} ---")
    for idx, f in enumerate(funciones, start=1):
        print(f"{idx}. {f['pelicula']} | Sala {f['sala']} | {f['horario']} | Formato: {f['formato']}")
    indice_funcion = leer_entero(f"Selecciona una función (1-{len(funciones)}): ")
    return dia, indice_funcion


def imprimir_matriz(dia: str, funcion: dict, matriz: list[list[str]]) -> None:
    """Imprime la matriz 5x6 de asientos con encabezados A-E y 1-6."""
    print("\n=== MAPA DE ASIENTOS CINEMAX ===")
    print(f"Día      : {dia}")
    print(f"Película : {funcion['pelicula']}")
    print(f"Sala     : {funcion['sala']} | Horario: {funcion['horario']} | Formato: {funcion['formato']}")
    print("Leyenda  : '.' = Libre | 'X' = Ocupado\n")

    print("    " + "  ".join(str(c) for c in COLUMNAS))
    print("   " + "-" * 19)
    for idx_fila, letra in enumerate(FILAS):
        print(f" {letra} | " + "  ".join(matriz[idx_fila]))


def opcion_ver_cartelera(gestor: GestorCineMax) -> None:
    indice_dia = seleccionar_dia(gestor)
    dia, funciones = gestor.obtener_funciones_dia(indice_dia)
    print(f"\n=== CARTELERA CINEMAX - {dia.upper()} ===")
    for idx, f in enumerate(funciones, start=1):
        print(f"{idx}. {f['pelicula']} | Sala {f['sala']} | {f['horario']} | Formato: {f['formato']}")


def opcion_mostrar_asientos(gestor: GestorCineMax) -> None:
    indice_dia = seleccionar_dia(gestor)
    _, indice_funcion = seleccionar_funcion_del_dia(gestor, indice_dia)
    dia, funcion, matriz = gestor.obtener_funcion_por_indice(indice_dia, indice_funcion)
    imprimir_matriz(dia, funcion, matriz)


def opcion_reservar_asiento(gestor: GestorCineMax) -> None:
    indice_dia = seleccionar_dia(gestor)
    _, indice_funcion = seleccionar_funcion_del_dia(gestor, indice_dia)

    _, funcion_previa, matriz_previa = gestor.obtener_funcion_por_indice(indice_dia, indice_funcion)
    imprimir_matriz(gestor.obtener_dia_por_indice(indice_dia), funcion_previa, matriz_previa)

    codigo_asiento = input("\nAsiento a reservar (ej. A1, C3, E6): ").strip()
    nombre_cliente = input("Nombre de quien reserva: ").strip()

    dia, funcion, asiento_fmt = gestor.reservar_asiento(
        indice_dia, indice_funcion, codigo_asiento, nombre_cliente
    )
    print("\n¡Reserva confirmada!")
    print(f"Cliente  : {nombre_cliente}")
    print(f"Día      : {dia}")
    print(f"Película : {funcion['pelicula']} ({funcion['formato']})")
    print(f"Sala/Hora: Sala {funcion['sala']} - {funcion['horario']}")
    print(f"Asiento  : {asiento_fmt}")


def opcion_cancelar_reserva(gestor: GestorCineMax) -> None:
    indice_dia = seleccionar_dia(gestor)
    _, indice_funcion = seleccionar_funcion_del_dia(gestor, indice_dia)

    _, funcion_previa, matriz_previa = gestor.obtener_funcion_por_indice(indice_dia, indice_funcion)
    imprimir_matriz(gestor.obtener_dia_por_indice(indice_dia), funcion_previa, matriz_previa)

    codigo_asiento = input("\nAsiento a cancelar (ej. C3): ").strip()
    dia, funcion, asiento_fmt = gestor.cancelar_reserva(indice_dia, indice_funcion, codigo_asiento)
    print("\n¡Reserva cancelada!")
    print(f"Día      : {dia}")
    print(f"Película : {funcion['pelicula']} ({funcion['formato']})")
    print(f"Sala/Hora: Sala {funcion['sala']} - {funcion['horario']}")
    print(f"Asiento  : {asiento_fmt} ahora está LIBRE ('.').")


def opcion_ver_disponibilidad(gestor: GestorCineMax) -> None:
    indice_dia = seleccionar_dia(gestor)
    dia, detalle = gestor.disponibilidad_dia(indice_dia)

    print(f"\n=== DISPONIBILIDAD DE ASIENTOS - {dia.upper()} ===")
    libres_total = 0
    ocupados_total = 0
    capacidad_total = 0

    for item in detalle:
        libres_total += item["libres"]
        ocupados_total += item["ocupados"]
        capacidad_total += item["total"]
        print(
            f"- Sala {item['sala']} | {item['horario']} | {item['formato']} | {item['pelicula']} -> "
            f"Libres: {item['libres']} | Ocupados: {item['ocupados']} ({item['porcentaje']:.1f}%)"
        )

    pct_dia = (ocupados_total / capacidad_total) * 100 if capacidad_total else 0
    print(
        f"\nResumen {dia}: {libres_total} libres / {ocupados_total} ocupados "
        f"de {capacidad_total} asientos ({pct_dia:.1f}% de ocupación)."
    )


def main() -> None:
    gestor = GestorCineMax()

    acciones = {
        "1": opcion_ver_cartelera,
        "2": opcion_mostrar_asientos,
        "3": opcion_reservar_asiento,
        "4": opcion_cancelar_reserva,
        "5": opcion_ver_disponibilidad,
    }

    while True:
        try:
            print("\n===============================")
            print("    CINEMAX - SISTEMA DE RESERVAS")
            print("===============================")
            print("1. Ver cartelera de un día")
            print("2. Mostrar asientos")
            print("3. Reservar asiento")
            print("4. Cancelar reserva")
            print("5. Ver disponibilidad")
            print("6. Salir")

            opcion = input("\nElige una opción (1-6): ").strip()

            if opcion == "6":
                print("¡Gracias por usar CineMax! Que disfrutes la función.")
                break

            accion = acciones.get(opcion)
            if accion is None:
                print("Opción inválida: elige un número del 1 al 6.")
                continue

            accion(gestor)

        except CineMaxError as err:
            print(f"\n[Aviso] {err}")
        except KeyboardInterrupt:
            print("\n\nEjecución interrumpida por el usuario. ¡Hasta luego!")
            break
        except Exception as err:
            print(f"\n[Error inesperado] Ocurrió un problema: {err}")


if __name__ == "__main__":
    main()