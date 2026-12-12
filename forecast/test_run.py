import unittest
from run import blocks,example,predict,evaluate

class Checks(unittest.TestCase):
    def test_blocks(self):
        p = example()
        self.assertEqual(len(blocks(p)),200)
        self.assertAlmostEqual(blocks(p)[0],p[10,0]/p[0,0]-p[10,1]/p[0,1])

    def test_constant(self):
        x = blocks(example())*0
        self.assertEqual(predict(x),(0,0))
        self.assertEqual(evaluate(x)[0].sum(),0)
