import unittest

<<<<<<< cd6a26fe4a52a3bfe5ca6c9bdde3f8c0b4623e17
from textos import contar_vogais


class ContarVogaisTest(unittest.TestCase):
    def test_texto_comum(self):
        self.assertEqual(contar_vogais("banana"), 3)

    def test_texto_vazio(self):
        self.assertEqual(contar_vogais(""), 0)

    def test_texto_sem_vogal(self):
        self.assertEqual(contar_vogais("rhythm"), 0)

    def test_maiusculas_e_minusculas(self):
        self.assertEqual(contar_vogais("AEIOUaeiou"), 10)

    def test_vogal_acentuada(self):
        self.assertEqual(contar_vogais("áàâãéêíóôõúü"), 0)
        self.assertEqual(contar_vogais("ação"), 2)

    def test_acento_decomposto(self):
        self.assertEqual(contar_vogais("a\u0301"), 0)

    def test_tipo_invalido(self):
        for entrada in (None, 123, b"abc", ["a"]):
            with self.subTest(entrada=entrada):
                with self.assertRaises(TypeError):
                    contar_vogais(entrada)
||||||| d2f07be
=======
from textos import inverter


class TestInverter(unittest.TestCase):
    def test_texto_comum(self):
        self.assertEqual(inverter("abc"), "cba")

    def test_texto_vazio(self):
        self.assertEqual(inverter(""), "")

    def test_palindromo(self):
        self.assertEqual(inverter("arara"), "arara")

    def test_tipo_invalido(self):
        for entrada in (123, None, b"abc", ["a", "b"]):
            with self.subTest(entrada=entrada):
                with self.assertRaises(TypeError):
                    inverter(entrada)
>>>>>>> e1dca33dfe9d336058b3910819b126b6f9533e26


if __name__ == "__main__":
    unittest.main()
