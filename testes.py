import unittest

from main import calcular_ataques


class TestAtaques(unittest.TestCase):
    def test_solucao_valida(self):
        self.assertEqual(calcular_ataques([0, 4, 7, 5, 2, 6, 1, 3]), 0)

    def test_mesma_linha(self):
        self.assertEqual(calcular_ataques([1, 1, 2, 3, 4, 5, 6, 7]), 1)

if __name__ == '__main__':
    unittest.main()