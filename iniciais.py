"""Iniciais de um nome."""

import unicodedata

# A comparação com estas partículas é feita em minúsculas.
PARTICULAS = frozenset({"da", "de", "do", "das", "dos", "e"})


def iniciais(nome: str) -> str:
    """Junta o primeiro caractere de cada palavra do nome, em maiúscula.

    As palavras em ``PARTICULAS``, em qualquer caixa, ficam de fora.
    Levanta TypeError se ``nome`` não for ``str``.
    """
    if not isinstance(nome, str):
        raise TypeError(f"esperado str, recebido {type(nome).__name__}")
    normalizado = unicodedata.normalize("NFC", nome)
    return "".join(
        palavra[0].upper()
        for palavra in normalizado.split()
        if palavra.lower() not in PARTICULAS
    )
