import unittest
from run import read_prices, hedge

class Tests(unittest.TestCase):
    def test_timing(self):
        p=read_prices()
        r=list(hedge(p))
        p[120]=(p[120][0],-.5,.1,.3,.2)
        b=list(hedge(p))
        self.assertEqual((r[60][5],r[60][11]),(b[60][5],b[60][11]))
        self.assertNotEqual(r[60][9],b[60][9])

    def test_accounting(self):
        r=list(hedge(read_prices()))
        self.assertEqual(len(r),328)
        self.assertAlmostEqual(r[0][8],-.0005*abs(r[0][5]))
        self.assertEqual(min(r,key=lambda v:v[9])[0],'1996-01')
        for i,x in enumerate(r):
            self.assertAlmostEqual(x[9],sum(x[6:9]))
            self.assertEqual(x[11] is None,i<60)
        self.assertEqual(sum(x[-1] for x in r[60:]),17)
