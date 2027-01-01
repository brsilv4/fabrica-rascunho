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
