"""Utilidades de texto."""


def inverter(texto: str) -> str:
    """Devolve o texto de trás para frente, por ponto de código Unicode."""
    if not isinstance(texto, str):
        raise TypeError(f"esperado str, recebido {type(texto).__name__}")
    return texto[::-1]
