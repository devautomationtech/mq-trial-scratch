import unittest
import sub

class T(unittest.TestCase):
    def test_sub(self):
        self.assertEqual(sub.sub(5, 3), 2)
