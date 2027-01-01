import string
import unittest

from consoantes import contar_consoantes


class ContarConsoantesTest(unittest.TestCase):
    def test_texto_comum(self):
        self.assertEqual(contar_consoantes("banana"), 3)

    def test_texto_vazio(self):
        self.assertEqual(contar_consoantes(""), 0)

    def test_so_vogais(self):
        self.assertEqual(contar_consoantes("aeiouAEIOU"), 0)

    def test_maiusculas(self):
        self.assertEqual(contar_consoantes("BRASIL"), 4)

    def test_alfabeto(self):
        self.assertEqual(contar_consoantes(string.ascii_lowercase), 20)
        self.assertEqual(contar_consoantes(string.ascii_uppercase), 20)

    def test_y_nao_conta(self):
        self.assertEqual(contar_consoantes("yY"), 0)
        self.assertEqual(contar_consoantes("Yoyo"), 0)

    def test_cedilha(self):
        self.assertEqual(contar_consoantes("çÇ"), 0)
        self.assertEqual(contar_consoantes("c\u0327"), 0)
        self.assertEqual(contar_consoantes("caça"), 1)

    def test_acentos_digitos_espacos_e_pontuacao(self):
        self.assertEqual(contar_consoantes("áéíóúâêôãõàüñ"), 0)
        self.assertEqual(contar_consoantes("0123456789 \t\n.,;:!?-_()"), 0)

    def test_tipo_invalido(self):
        for entrada in (None, 123, b"abc", ["a"]):
            with self.subTest(entrada=entrada):
                with self.assertRaisesRegex(TypeError, "^texto deve ser str$"):
                    contar_consoantes(entrada)


if __name__ == "__main__":
    unittest.main()
