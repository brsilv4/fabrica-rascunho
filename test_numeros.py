import unittest

from numeros import eh_impar, eh_multiplo, eh_par


class TestEhPar(unittest.TestCase):
    def test_par(self):
        self.assertIs(eh_par(4), True)

    def test_impar(self):
        self.assertIs(eh_par(3), False)

    def test_zero(self):
        self.assertIs(eh_par(0), True)

    def test_negativos(self):
        self.assertIs(eh_par(-2), True)
        self.assertIs(eh_par(-3), False)

    def test_bool_levanta_type_error(self):
        for valor in (True, False):
            with self.subTest(valor=valor):
                with self.assertRaises(TypeError):
                    eh_par(valor)

    def test_outros_tipos_levantam_type_error(self):
        for valor in (2.0, "2", None):
            with self.subTest(valor=valor):
                with self.assertRaises(TypeError):
                    eh_par(valor)


class TestEhImpar(unittest.TestCase):
    def test_impar(self):
        self.assertIs(eh_impar(3), True)

    def test_par_e_zero(self):
        self.assertIs(eh_impar(4), False)
        self.assertIs(eh_impar(0), False)

    def test_negativos(self):
        self.assertIs(eh_impar(-3), True)
        self.assertIs(eh_impar(-2), False)

    def test_bool_levanta_type_error(self):
        for valor in (True, False):
            with self.subTest(valor=valor):
                with self.assertRaises(TypeError):
                    eh_impar(valor)

    def test_outros_tipos_levantam_type_error(self):
        for valor in (3.0, "3", None):
            with self.subTest(valor=valor):
                with self.assertRaises(TypeError):
                    eh_impar(valor)


class TestEhMultiplo(unittest.TestCase):
    def test_multiplo(self):
        self.assertIs(eh_multiplo(6, 3), True)
        self.assertIs(eh_multiplo(0, 5), True)

    def test_nao_multiplo(self):
        self.assertIs(eh_multiplo(7, 3), False)
        self.assertIs(eh_multiplo(3, 6), False)

    def test_negativos(self):
        self.assertIs(eh_multiplo(-6, 3), True)
        self.assertIs(eh_multiplo(6, -3), True)
        self.assertIs(eh_multiplo(-7, 3), False)
        self.assertIs(eh_multiplo(7, -3), False)

    def test_divisor_zero_levanta_value_error(self):
        for numero in (6, 0):
            with self.subTest(numero=numero):
                with self.assertRaises(ValueError):
                    eh_multiplo(numero, 0)

    def test_tipos_invalidos_levantam_type_error(self):
        for valor in (True, False, 2.0, "2", None):
            with self.subTest(numero=valor):
                with self.assertRaisesRegex(TypeError, "^numero "):
                    eh_multiplo(valor, 3)
            with self.subTest(divisor=valor):
                with self.assertRaisesRegex(TypeError, "^divisor "):
                    eh_multiplo(6, valor)

    def test_tipo_e_verificado_antes_do_divisor_zero(self):
        for numero, divisor in ((6, 0.0), (6, False), ("6", 0)):
            with self.subTest(numero=numero, divisor=divisor):
                with self.assertRaises(TypeError):
                    eh_multiplo(numero, divisor)


if __name__ == "__main__":
    unittest.main()
