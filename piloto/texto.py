"""Utilidades de texto del piloto."""


def contar_palabras(texto: str) -> int:
    """Cuántas palabras separadas por espacios tiene ``texto``."""
    return len(texto.split())


def invertir(texto: str) -> str:
    """El texto al revés."""
    return texto[::-1]


def capitalizar_palabras(texto: str) -> str:
    """El texto con la primera letra de cada palabra en mayúscula; el resto queda igual."""
    resultado = []
    anterior_es_espacio = True
    for c in texto:
        resultado.append(c.upper() if anterior_es_espacio else c)
        anterior_es_espacio = c.isspace()
    return "".join(resultado)
