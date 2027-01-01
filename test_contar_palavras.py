import unittest

from contar_palavras import contar_palavras


class TestContarPalavras(unittest.TestCase):
    def test_frase_simples(self):
        self.assertEqual(contar_palavras("o rato roeu a roupa"), 5)

    def test_vazio_e_somente_espacos(self):
        self.assertEqual(contar_palavras(""), 0)
        self.assertEqual(contar_palavras("   \n\t "), 0)

    def test_espacos_variados(self):
        self.assertEqual(contar_palavras("  um\t\tdois \n três  "), 3)

    def test_pontuacao_e_numeros(self):
        casos = {
            "olá, mundo!": 2,
            "guarda-chuva": 1,
            "a - b": 3,
            "tem 2 gatos": 3,
        }
        for texto, esperado in casos.items():
            with self.subTest(texto=texto):
                self.assertEqual(contar_palavras(texto), esperado)

    def test_tipo_invalido(self):
        for entrada in (None, 123, b"a b"):
            with self.subTest(entrada=entrada):
                with self.assertRaises(TypeError):
                    contar_palavras(entrada)


if __name__ == "__main__":
    unittest.main()
