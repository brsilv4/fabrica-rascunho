import unittest

from distancia import km_para_milhas, milhas_para_km


class TestKmParaMilhas(unittest.TestCase):
    def test_zero(self):
        self.assertAlmostEqual(km_para_milhas(0), 0)

    def test_valor_comum(self):
        self.assertAlmostEqual(km_para_milhas(1.609344), 1)

    def test_negativo(self):
        self.assertAlmostEqual(km_para_milhas(-16.09344), -10)


class TestMilhasParaKm(unittest.TestCase):
    def test_zero(self):
        self.assertAlmostEqual(milhas_para_km(0), 0)

    def test_valor_comum(self):
        self.assertAlmostEqual(milhas_para_km(1), 1.609344)

    def test_negativo(self):
        self.assertAlmostEqual(milhas_para_km(-10), -16.09344)


if __name__ == "__main__":
    unittest.main()
