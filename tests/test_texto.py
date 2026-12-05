from piloto.texto import contar_palabras, invertir


def test_contar_palabras():
    assert contar_palabras("hola mundo") == 2
    assert contar_palabras("") == 0


def test_invertir():
    assert invertir("abc") == "cba"
