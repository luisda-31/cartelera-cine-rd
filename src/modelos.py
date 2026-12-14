FILAS = ["A", "B", "C", "D", "E"]
COLUMNAS = [1, 2, 3, 4, 5, 6]
LIBRE = "."
OCUPADO = "X"


def crear_matriz_asientos() -> list[list[str]]:
    """Crea una matriz de 5 filas x 6 columnas (30 asientos) libres ('.')."""
    return [[LIBRE for _ in COLUMNAS] for _ in FILAS]


def parsear_asiento(codigo: str) -> tuple[int, int] | None:
    """Valida y convierte un asiento tipo 'C3' a (fila_idx, col_idx)."""
    limpio = codigo.strip().upper()
    if len(limpio) < 2 or len(limpio) > 3:
        return None

    fila_letra = limpio[0]
    col_texto = limpio[1:]

    if fila_letra not in FILAS or not col_texto.isdigit():
        return None

    col_num = int(col_texto)
    if col_num not in COLUMNAS:
        return None

    return FILAS.index(fila_letra), COLUMNAS.index(col_num)


def formatear_asiento(fila_idx: int, col_idx: int) -> str:
    """Formatea (fila_idx, col_idx) como 'C3'."""
    return f"{FILAS[fila_idx]}{COLUMNAS[col_idx]}"