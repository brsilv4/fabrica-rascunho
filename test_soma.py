import unittest

from soma import soma


class TestSoma(unittest.TestCase):
    def test_inteiros_positivos(self):
        self.assertEqual(soma(2, 3), 5)

    def test_negativos(self):
        self.assertEqual(soma(-2, -3), -5)

    def test_sinais_mistos(self):
        self.assertEqual(soma(-2, 5), 3)

    def test_zero(self):
        self.assertEqual(soma(0, 0), 0)
        self.assertEqual(soma(0, 7), 7)


if __name__ == "__main__":
    unittest.main()
