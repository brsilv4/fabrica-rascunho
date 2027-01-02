import unittest

from numeros import eh_impar, eh_par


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


if __name__ == "__main__":
    unittest.main()
