import unittest

from iniciais import iniciais


class IniciaisTest(unittest.TestCase):
    def test_nome_comum(self):
        self.assertEqual(iniciais("ana maria silva"), "AMS")

    def test_nome_vazio_ou_so_com_espacos(self):
        self.assertEqual(iniciais(""), "")
        self.assertEqual(iniciais("   "), "")

    def test_espacos_variados(self):
        self.assertEqual(iniciais("  ana \t maria\n silva  "), "AMS")

    def test_particula_conta_como_palavra(self):
        self.assertEqual(iniciais("maria da silva"), "MDS")

    def test_hifen_nao_separa_palavras(self):
        self.assertEqual(iniciais("ana-maria silva"), "AS")

    def test_inicial_acentuada(self):
        self.assertEqual(iniciais("ágata souza"), "ÁS")

    def test_acento_decomposto(self):
        self.assertEqual(iniciais("a\u0301gata"), "\u00c1")

    def test_tipo_invalido(self):
        for entrada in (None, 123, b"ana", ["ana"]):
            with self.subTest(entrada=entrada):
                with self.assertRaises(TypeError):
                    iniciais(entrada)


if __name__ == "__main__":
    unittest.main()
