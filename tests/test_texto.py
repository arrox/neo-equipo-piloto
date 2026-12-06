from piloto.texto import contar_palabras, contar_vocales, invertir


def test_contar_palabras():
    assert contar_palabras("hola mundo") == 2
    assert contar_palabras("") == 0


def test_invertir():
    assert invertir("abc") == "cba"


def test_contar_vocales():
    assert contar_vocales("Árbol") == 2
    assert contar_vocales("") == 0
    assert contar_vocales("xyz 123") == 0
    assert contar_vocales("aeiouAEIOU") == 10
    assert contar_vocales("áéíóúÁÉÍÓÚ") == 10
