def contar_palavras(texto: str) -> int:
    """Conta as palavras: sequências sem espaço em branco, como em str.split()."""
    if not isinstance(texto, str):
        raise TypeError("texto deve ser str")
    return len(texto.split())
