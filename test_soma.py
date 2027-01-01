import unittest
from pathlib import Path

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

    def test_marcacao_da_revisao(self):
        fonte = Path(__file__).with_name("soma.py").read_text(encoding="utf-8")
        self.assertIn("# revisão simulada 1", fonte.splitlines())

    def test_marcacao_da_segunda_revisao(self):
        fonte = Path(__file__).with_name("soma.py").read_text(encoding="utf-8")
        linhas = fonte.splitlines()
        self.assertIn("# revisão simulada 2", linhas)
        self.assertGreater(
            linhas.index("# revisão simulada 2"),
            linhas.index("# revisão simulada 1"),
        )


if __name__ == "__main__":
    unittest.main()
