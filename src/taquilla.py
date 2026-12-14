from src.cartelera import CARTELERA, DIAS_SEMANA
from src.modelos import (
    COLUMNAS,
    FILAS,
    LIBRE,
    OCUPADO,
    crear_matriz_asientos,
    formatear_asiento,
    parsear_asiento,
)


class CineMaxError(Exception):
    """Error base controlado del dominio de CineMax."""


class EntradaInvalidaError(CineMaxError):
    """Se lanza cuando un índice, nombre o dato de entrada no es válido."""


class FuncionNoEncontradaError(CineMaxError):
    """Se lanza cuando no existe la función solicitada."""


class AsientoError(CineMaxError):
    """Se lanza cuando el asiento está fuera de rango o en un estado inválido."""


class GestorCineMax:
    """Gestiona funciones, matrices de asientos, reservas y disponibilidad en CineMax."""

    def __init__(self, cartelera: dict[str, list[dict]] = CARTELERA) -> None:
        self._cartelera = cartelera
        self._matrices: dict[tuple[str, int, str], list[list[str]]] = {}
        self._reservas_nombre: dict[tuple[str, int, str, str], str] = {}

        for dia, funciones in self._cartelera.items():
            for funcion in funciones:
                clave = (dia, int(funcion["sala"]), str(funcion["horario"]))
                self._matrices[clave] = crear_matriz_asientos()

    def listar_dias(self) -> list[str]:
        """Devuelve la lista ordenada de días de la semana."""
        return list(DIAS_SEMANA)

    def obtener_dia_por_indice(self, indice: int) -> str:
        """Retorna el nombre del día dado un índice base 1 (1..7)."""
        if indice < 1 or indice > len(DIAS_SEMANA):
            raise EntradaInvalidaError(f"El índice de día debe estar entre 1 y {len(DIAS_SEMANA)}.")
        return DIAS_SEMANA[indice - 1]

    def obtener_funciones_dia(self, indice_dia: int) -> tuple[str, list[dict]]:
        """Retorna (dia, funciones) para el índice de día indicado."""
        dia = self.obtener_dia_por_indice(indice_dia)
        return dia, list(self._cartelera[dia])

    def obtener_funcion_por_indice(self, indice_dia: int, indice_funcion: int) -> tuple[str, dict, list[list[str]]]:
        """Retorna (dia, funcion, matriz) dado el índice de día (1..7) y de función (1..N)."""
        dia, funciones = self.obtener_funciones_dia(indice_dia)
        if indice_funcion < 1 or indice_funcion > len(funciones):
            raise FuncionNoEncontradaError(
                f"El número de función debe estar entre 1 y {len(funciones)} para el {dia}."
            )
        funcion = funciones[indice_funcion - 1]
        clave = (dia, int(funcion["sala"]), str(funcion["horario"]))
        matriz = self._matrices.get(clave)
        if matriz is None:
            raise FuncionNoEncontradaError("No se encontró la matriz de asientos para esa función.")
        return dia, funcion, matriz

    def reservar_asiento(
        self,
        indice_dia: int,
        indice_funcion: int,
        codigo_asiento: str,
        nombre_cliente: str,
    ) -> tuple[str, dict, str]:
        """Reserva un asiento validando función, formato del asiento y disponibilidad."""
        nombre_limpio = nombre_cliente.strip()
        if not nombre_limpio:
            raise EntradaInvalidaError("El nombre de quien reserva no puede estar vacío.")

        dia, funcion, matriz = self.obtener_funcion_por_indice(indice_dia, indice_funcion)

        indices = parsear_asiento(codigo_asiento)
        if indices is None:
            raise AsientoError("Asiento inválido. Usa un código de A1 a E6 (ejemplo: C3).")

        fila_idx, col_idx = indices
        if matriz[fila_idx][col_idx] == OCUPADO:
            asiento_fmt = formatear_asiento(fila_idx, col_idx)
            raise AsientoError(f"El asiento {asiento_fmt} ya está ocupado en esta función.")

        asiento_fmt = formatear_asiento(fila_idx, col_idx)
        matriz[fila_idx][col_idx] = OCUPADO
        self._reservas_nombre[(dia, int(funcion["sala"]), str(funcion["horario"]), asiento_fmt)] = nombre_limpio

        return dia, funcion, asiento_fmt

    def cancelar_reserva(
        self,
        indice_dia: int,
        indice_funcion: int,
        codigo_asiento: str,
    ) -> tuple[str, dict, str]:
        """Cancela una reserva validando que el asiento esté ocupado."""
        dia, funcion, matriz = self.obtener_funcion_por_indice(indice_dia, indice_funcion)

        indices = parsear_asiento(codigo_asiento)
        if indices is None:
            raise AsientoError("Asiento inválido. Usa un código de A1 a E6 (ejemplo: C3).")

        fila_idx, col_idx = indices
        if matriz[fila_idx][col_idx] == LIBRE:
            asiento_fmt = formatear_asiento(fila_idx, col_idx)
            raise AsientoError(f"El asiento {asiento_fmt} está libre; no tiene ninguna reserva activa.")

        asiento_fmt = formatear_asiento(fila_idx, col_idx)
        matriz[fila_idx][col_idx] = LIBRE
        self._reservas_nombre.pop((dia, int(funcion["sala"]), str(funcion["horario"]), asiento_fmt), None)

        return dia, funcion, asiento_fmt

    def disponibilidad_dia(self, indice_dia: int) -> tuple[str, list[dict]]:
        """Calcula libres, ocupados y porcentaje de ocupación de las funciones del día."""
        dia, funciones = self.obtener_funciones_dia(indice_dia)
        total_sala = len(FILAS) * len(COLUMNAS)
        detalle: list[dict] = []

        for funcion in funciones:
            clave = (dia, int(funcion["sala"]), str(funcion["horario"]))
            matriz = self._matrices[clave]
            ocupados = sum(1 for fila in matriz for celda in fila if celda == OCUPADO)
            libres = total_sala - ocupados
            porcentaje = (ocupados / total_sala) * 100

            detalle.append(
                {
                    "pelicula": funcion["pelicula"],
                    "sala": funcion["sala"],
                    "horario": funcion["horario"],
                    "formato": funcion["formato"],
                    "libres": libres,
                    "ocupados": ocupados,
                    "total": total_sala,
                    "porcentaje": porcentaje,
                }
            )

        return dia, detalle