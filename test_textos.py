import unittest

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


if __name__ == "__main__":
    unittest.main()
