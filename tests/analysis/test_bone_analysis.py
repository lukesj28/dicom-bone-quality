import unittest
import os
from src.analysis.bone_analysis import (
    load_dicom, segment_hard_tissue, segment_bone,
    get_average_cortical_bmd, get_avg_trbclr_bmd
)
from src.analysis.property_extraction import (
    get_pash, get_pwet, get_compMod, get_ultiCompStr,
    get_compYieldSTR, get_tensYieldStr, get_yieldStrain
)

DICOM_PATH = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'patient_spine', 'patient_1', 'c6')


class TestPropertiesWithAveragedVBMDCortical(unittest.TestCase):
    def test_cortical_vBMD(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_average_cortical_bmd(HU_slices, segmented_slices)
        self.assertIsNotNone(vBMD, 'vBMD (cortical) is %.3f (0.815-0.953)' % vBMD)

    def test_compMod(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_average_cortical_bmd(HU_slices, segmented_slices)
        comp_mod = get_compMod(get_pwet(get_pash(vBMD)))
        self.assertIsNotNone(comp_mod, 'compMod is %.2f (130-508)' % comp_mod)

    def test_ultiCompStr(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_average_cortical_bmd(HU_slices, segmented_slices)
        self.assertIsNotNone(get_ultiCompStr(vBMD), 'ultiCompStr is %.2f (1.28-3.18)' % get_ultiCompStr(vBMD))

    def test_compYieldStr(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_average_cortical_bmd(HU_slices, segmented_slices)
        self.assertIsNotNone(get_compYieldSTR(vBMD), 'compYieldStr is %.2f (0.56-3.71)' % get_compYieldSTR(vBMD))

    def test_tensYieldStr(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_average_cortical_bmd(HU_slices, segmented_slices)
        tens_yield_str = get_tensYieldStr(get_pwet(get_pash(vBMD)))
        self.assertIsNotNone(tens_yield_str, 'tensYieldStr is %.2f (0.77-2.75)' % tens_yield_str)

    def test_yieldStrain(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_average_cortical_bmd(HU_slices, segmented_slices)
        self.assertIsNotNone(get_yieldStrain(vBMD), 'yieldStrain is %.2f (0.77-2.75)' % get_yieldStrain(vBMD))


class TestPropertiesWithAveragedVBMDTrabecular(unittest.TestCase):
    def test_trabecular_vBMD(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_avg_trbclr_bmd(HU_slices, segmented_slices)
        self.assertTrue(0.168 <= vBMD <= 0.182, 'vBMD (trabecular) is %.3f (0.168-0.182)' % vBMD)

    def test_compMod(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_avg_trbclr_bmd(HU_slices, segmented_slices)
        comp_mod = get_compMod(get_pwet(get_pash(vBMD)))
        self.assertTrue(130 <= comp_mod <= 508, 'compMod is %.2f (130-508)' % comp_mod)

    def test_ultiCompStr(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_avg_trbclr_bmd(HU_slices, segmented_slices)
        self.assertTrue(1.28 <= get_ultiCompStr(vBMD) <= 3.18, 'ultiCompStr is %.2f (1.28-3.18)' % get_ultiCompStr(vBMD))

    def test_compYieldStr(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_avg_trbclr_bmd(HU_slices, segmented_slices)
        self.assertTrue(0.56 <= get_compYieldSTR(vBMD) <= 3.71, 'compYieldStr is %.2f (0.56-3.71)' % get_compYieldSTR(vBMD))

    def test_tensYieldStr(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_avg_trbclr_bmd(HU_slices, segmented_slices)
        tens_yield_str = get_tensYieldStr(get_pwet(get_pash(vBMD)))
        self.assertTrue(0.77 <= tens_yield_str <= 2.75, 'tensYieldStr is %.2f (0.77-2.75)' % tens_yield_str)

    def test_yieldStrain(self):
        HU_slices = load_dicom(DICOM_PATH)
        segmented_slices = segment_bone(segment_hard_tissue(HU_slices))
        vBMD = get_avg_trbclr_bmd(HU_slices, segmented_slices)
        self.assertTrue(0.65 <= get_yieldStrain(vBMD) <= 0.87, 'yieldStrain is %.2f (0.65-0.87)' % get_yieldStrain(vBMD))


if __name__ == '__main__':
    unittest.main()
