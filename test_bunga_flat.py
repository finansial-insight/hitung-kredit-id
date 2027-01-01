import unittest
from bunga_flat import bunga_efektif


class TesBungaFlat(unittest.TestCase):
    def test_contoh_12_juta(self):
        cicilan, r = bunga_efektif(12_000_000, 0.01, 12)
        self.assertAlmostEqual(cicilan, 1_120_000)
        self.assertAlmostEqual(r, 0.01788, places=4)

    def test_tenor_satu_bulan(self):
        # Untuk 1 bulan, bunga flat sama dengan bunga efektif
        _, r = bunga_efektif(1_000_000, 0.02, 1)
        self.assertAlmostEqual(r, 0.02)


if __name__ == "__main__":
    unittest.main()
