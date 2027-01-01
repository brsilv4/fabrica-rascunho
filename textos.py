<<<<<<< cd6a26fe4a52a3bfe5ca6c9bdde3f8c0b4623e17
"""Funções utilitárias de texto."""

import unicodedata

_VOGAIS = frozenset("aeiouAEIOU")


def contar_vogais(texto: str) -> int:
    """Conta as vogais sem sinal (a, e, i, o, u), maiúsculas ou minúsculas.

    Levanta TypeError se ``texto`` não for ``str``.
    """
    if not isinstance(texto, str):
        raise TypeError("texto deve ser str")
    normalizado = unicodedata.normalize("NFC", texto)
    return sum(caractere in _VOGAIS for caractere in normalizado)
||||||| d2f07be
=======
"""Utilidades de texto."""


def inverter(texto: str) -> str:
    """Devolve o texto de trás para frente, por ponto de código Unicode."""
    if not isinstance(texto, str):
        raise TypeError(f"esperado str, recebido {type(texto).__name__}")
    return texto[::-1]
>>>>>>> e1dca33dfe9d336058b3910819b126b6f9533e26
