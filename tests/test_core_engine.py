import unittest
from core_engine import calculate_spatial_audio

class TestAudio3D(unittest.TestCase):
    def test_center(self):
        res = calculate_spatial_audio((0, 2, 0))
        self.assertEqual(res["pan"], 0.0)
        self.assertAlmostEqual(res["distance"], 2.0)

    def test_right_side(self):
        res = calculate_spatial_audio((3, 0, 0))
        self.assertEqual(res["pan"], 1.0)
        self.assertGreater(res["itd_ms"], 0)

if __name__ == "__main__":
    unittest.main()
