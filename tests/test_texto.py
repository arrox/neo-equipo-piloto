from piloto.texto import capitalizar_palabras, contar_palabras, invertir


def test_contar_palabras():
    assert contar_palabras("hola mundo") == 2
    assert contar_palabras("") == 0


def test_invertir():
    assert invertir("abc") == "cba"


def test_capitalizar_palabras():
    assert capitalizar_palabras("hola mundo") == "Hola Mundo"
    assert capitalizar_palabras("") == ""
    # Solo cambia la primera letra: el resto de la palabra queda como estaba.
    assert capitalizar_palabras("hOLA") == "HOLA"
    assert capitalizar_palabras("hOLA mundo") == "HOLA Mundo"
    # Los espacios se conservan tal cual.
    assert capitalizar_palabras("  hola   mundo ") == "  Hola   Mundo "
    # Ya en mayúscula o sin letra inicial: sin cambios.
    assert capitalizar_palabras("Hola") == "Hola"
    assert capitalizar_palabras("1abc") == "1abc"
    # Tabuladores y saltos de línea también separan palabras.
    assert capitalizar_palabras("a\tb\nc") == "A\tB\nC"
