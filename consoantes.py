"""Contagem de consoantes; a letra ``y`` não conta."""

import unicodedata

_CONSOANTES = frozenset("bcdfghjklmnpqrstvwxzBCDFGHJKLMNPQRSTVWXZ")


def contar_consoantes(texto: str) -> int:
    """Conta as consoantes sem sinal de a a z, maiúsculas ou minúsculas.

    A letra ``y`` não conta. Levanta TypeError se ``texto`` não for ``str``.
    """
    if not isinstance(texto, str):
        raise TypeError("texto deve ser str")
    normalizado = unicodedata.normalize("NFC", texto)
    return sum(caractere in _CONSOANTES for caractere in normalizado)
