import unittest
import mul

class T(unittest.TestCase):
    def test_mul(self):
        self.assertEqual(mul.mul(2, 3), 6)
