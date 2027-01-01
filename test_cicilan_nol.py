import unittest
from cicilan_nol import bunga_cicilan_nol


class TesCicilanNol(unittest.TestCase):
    def test_ada_diskon_dan_admin(self):
        r = bunga_cicilan_nol(12_000_000, 600_000, 12, 200_000)
        self.assertAlmostEqual(r, 0.01078, places=4)

    def test_benar_benar_nol(self):
        r = bunga_cicilan_nol(12_000_000, 0, 12, 0)
        self.assertAlmostEqual(r, 0.0)
