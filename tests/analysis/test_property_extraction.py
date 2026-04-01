import unittest
from src.analysis.property_extraction import (
    get_pash, get_pwet, get_compMod, get_ultiCompStr,
    get_compYieldSTR, get_tensYieldStr
)


class TestPropertiesWithManualVBMD(unittest.TestCase):
    def test_vBMD(self):
        vBMD = 0.181
        self.assertTrue(0.168 <= vBMD <= 0.182, 'vBMD is %.3f (0.168-0.182)' % vBMD)

    def test_compMod(self):
        vBMD = 0.181
        pWet = get_pwet(get_pash(vBMD))
        self.assertTrue(130 <= get_compMod(pWet) <= 508, 'compMod is %.2f (130-508)' % get_compMod(pWet))

    def test_ultiCompStr(self):
        vBMD = 0.181
        self.assertTrue(1.28 <= get_ultiCompStr(vBMD) <= 3.18, 'ultiCompStr is %.2f (1.28-3.18)' % get_ultiCompStr(vBMD))

    def test_compYieldStr(self):
        vBMD = 0.181
        self.assertTrue(0.56 <= get_compYieldSTR(vBMD) <= 3.71, 'compYieldStr is %.2f (0.56-3.71)' % get_compYieldSTR(vBMD))

    def test_tensYieldStr(self):
        vBMD = 0.181
        pWet = get_pwet(get_pash(vBMD))
        self.assertTrue(0.77 <= get_tensYieldStr(pWet) <= 2.75, 'tensYieldStr is %.2f (0.77-2.75)' % get_tensYieldStr(pWet))


if __name__ == '__main__':
    unittest.main()
