import unittest

from run import hedge, read_prices


class Tests(unittest.TestCase):
    def test_timing(self):
        p = read_prices()
        r = list(hedge(p))
        p[120] = (p[120][0], -0.5, 0.1, 0.3, 0.2)
        b = list(hedge(p))
        self.assertEqual((r[60].beta, r[60].var), (b[60].beta, b[60].var))
        self.assertNotEqual(r[60].net, b[60].net)

    def test_accounting(self):
        r = list(hedge(read_prices()))
        self.assertEqual(len(r), 328)
        self.assertAlmostEqual(r[0].cost, -0.0005 * abs(r[0].beta))
        self.assertEqual(min(r, key=lambda v: v.net)[0], "1996-01")
        for i, x in enumerate(r):
            self.assertAlmostEqual(x.net, x.basket + x.short + x.cost)
            self.assertEqual(x.var is None, i < 60)
        self.assertEqual(sum(x.exception for x in r[60:]), 17)

    def test_rising_market(self):
        from model import pnl

        month = pnl(("demo", -0.03, 0.01, -0.01, 0.02), 1.5, 1, 0.035)
        self.assertAlmostEqual(month.short, -0.03)
        self.assertAlmostEqual(month.cost, -0.00025)
        self.assertAlmostEqual(month.net, -0.04025)
        self.assertEqual(month.exception, 1)
