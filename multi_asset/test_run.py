import unittest

import numpy as np
from risk import backtest, fake_returns, measures, simulate


class Checks(unittest.TestCase):
    def test_scale(self):
        data = fake_returns()
        a = simulate(data, np.random.default_rng(1))
        b = simulate(data, np.random.default_rng(1), 10)
        np.testing.assert_allclose(a * np.sqrt(10), b, atol=1e-8)
        self.assertEqual(measures(np.arange(10000))[2], 9874.5)

    def test_timing(self):
        r = fake_returns()
        a = backtest(r)
        r[-1] = -0.2
        b = backtest(r)
        np.testing.assert_allclose(a[:, 0], b[:, 0])
        self.assertAlmostEqual(b[-1, 1], 200000)
