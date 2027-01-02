"""Utilitários para números."""


def eh_par(numero: int) -> bool:
    """Informa se ``numero`` é par.

    Levanta ``TypeError`` para ``bool`` e para qualquer valor que não seja ``int``.
    """
    if isinstance(numero, bool) or not isinstance(numero, int):
        raise TypeError("numero deve ser um int (bool não é aceito)")
    return numero % 2 == 0


def eh_impar(numero: int) -> bool:
    """Informa se ``numero`` é ímpar.

    Levanta ``TypeError`` para ``bool`` e para qualquer valor que não seja ``int``.
    """
    if isinstance(numero, bool) or not isinstance(numero, int):
        raise TypeError("numero deve ser um int (bool não é aceito)")
    return numero % 2 != 0

# commit do operador.
