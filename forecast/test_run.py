import unittest

from run import blocks, evaluate, example, predict


class Checks(unittest.TestCase):
    def test_blocks(self):
        p = example()
        self.assertEqual(len(blocks(p)), 200)
        self.assertAlmostEqual(blocks(p)[0], p[10, 0] / p[0, 0] - p[10, 1] / p[0, 1])

    def test_constant(self):
        x = blocks(example()) * 0
        self.assertEqual(predict(x), (0, 0))
        self.assertEqual(evaluate(x)[0].sum(), 0)

    def test_final_block(self):
        # Changing the next realisation must not change today's forecast.
        p = example()
        forecast = predict(blocks(p)[:-1])
        p[-1, 0] *= 2
        self.assertEqual(forecast, predict(blocks(p)[:-1]))
