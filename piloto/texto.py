"""Utilidades de texto del piloto."""


def contar_palabras(texto: str) -> int:
    """Cuántas palabras separadas por espacios tiene ``texto``."""
    return len(texto.split())


def invertir(texto: str) -> str:
    """El texto al revés."""
    return texto[::-1]


_VOCALES = frozenset("aeiouáéíóúAEIOUÁÉÍÓÚ")


def contar_vocales(texto: str) -> int:
    """Cuántas vocales (con o sin tilde, en mayúscula o minúscula) tiene ``texto``."""
    return sum(1 for c in texto if c in _VOCALES)
