"""Utilidades de texto del piloto."""


def contar_palabras(texto: str) -> int:
    """Cuántas palabras separadas por espacios tiene ``texto``."""
    return len(texto.split())


def invertir(texto: str) -> str:
    """El texto al revés."""
    return texto[::-1]
