import unittest
from biaya import bunga_dengan_biaya


class TesBiaya(unittest.TestCase):
    def test_biaya_menaikkan_bunga(self):
        diterima, r = bunga_dengan_biaya(12_000_000, 0.01, 12, 240_000)
        self.assertEqual(diterima, 11_760_000)
        self.assertAlmostEqual(r, 0.02117, places=4)

    def test_tanpa_biaya(self):
        _, r = bunga_dengan_biaya(12_000_000, 0.01, 12, 0)
        self.assertAlmostEqual(r, 0.01788, places=4)
