import unittest

from temperatura import celsius_para_fahrenheit


class TestCelsiusParaFahrenheit(unittest.TestCase):
    def test_zero(self):
        self.assertAlmostEqual(celsius_para_fahrenheit(0), 32)

    def test_valor_comum(self):
        self.assertAlmostEqual(celsius_para_fahrenheit(100), 212)

    def test_negativo(self):
        self.assertAlmostEqual(celsius_para_fahrenheit(-40), -40)


if __name__ == "__main__":
    unittest.main()
