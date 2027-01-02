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


def eh_multiplo(numero: int, divisor: int) -> bool:
    """Informa se ``numero`` é múltiplo de ``divisor``.

    Levanta ``TypeError`` para ``bool`` e para qualquer valor que não seja ``int``,
    e ``ValueError`` se ``divisor`` for zero.
    """
    if isinstance(numero, bool) or not isinstance(numero, int):
        raise TypeError("numero deve ser um int (bool não é aceito)")
    if isinstance(divisor, bool) or not isinstance(divisor, int):
        raise TypeError("divisor deve ser um int (bool não é aceito)")
    if divisor == 0:
        raise ValueError("divisor não pode ser zero")
    return numero % divisor == 0

# commit do operador.
