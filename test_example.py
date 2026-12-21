import unittest
from example import increment


class TestIncrement(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(increment(0), 1)

    def test_negative(self):
        self.assertEqual(increment(-2), -1)
