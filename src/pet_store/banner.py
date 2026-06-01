import math
import unicodedata


def _ancho_visual(texto: str) -> int:
    ancho = 0
    for caracter in texto:
        if unicodedata.combining(caracter) or unicodedata.category(caracter) == "Cf":
            continue
        if unicodedata.east_asian_width(caracter) in {"W", "F"}:
            ancho += 2
        else:
            ancho += 1
    return ancho


def _centrar_visual(texto: str, ancho: int) -> str:
    ancho_texto = _ancho_visual(texto)
    if ancho_texto >= ancho:
        return texto

    espacio_total = ancho - ancho_texto
    espacio_izquierdo = espacio_total // 2
    espacio_derecho = espacio_total - espacio_izquierdo
    return f"{' ' * espacio_izquierdo}{texto}{' ' * espacio_derecho}"


def _calcular_marco(
    lines: list[str] | None, ancho: int, deco: str
) -> tuple[str, int]:
    if not deco:
        raise ValueError("deco no puede estar vacío")

    ancho_deco = _ancho_visual(deco)
    if ancho_deco <= 0:
        raise ValueError("deco debe ocupar al menos una columna visible")

    ancho_maximo_linea = max((_ancho_visual(linea) for linea in (lines or [])), default=0)
    contenido_base = max(ancho - (ancho_deco * 2), ancho_maximo_linea + 4)
    ancho_total = math.ceil((contenido_base + (ancho_deco * 2)) / ancho_deco) * ancho_deco
    contenido_ancho = ancho_total - (ancho_deco * 2)
    borde = deco * (ancho_total // ancho_deco)
    return borde, contenido_ancho


def banner(lines: list[str], ancho: int = 80, deco: str = "🐶🐾🐱❣🐰✦🐹✨") -> None:
    borde, contenido_ancho = _calcular_marco(lines, ancho, deco)
    linea_vacia = f"{deco}{' ' * contenido_ancho}{deco}"

    print(borde)
    print(linea_vacia)
    for linea in lines:
        print(f"{deco}{_centrar_visual(linea, contenido_ancho)}{deco}")
    print(linea_vacia)
    print(borde)

def linea(
    lines: list[str] | None = None, ancho: int = 80, deco: str = "🐶🐾🐱❣🐰✦🐹✨"
) -> None:
    borde, _ = _calcular_marco(lines, ancho, deco)
    print()
    print(borde)
    print()

