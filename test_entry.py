import unittest

from main import sigma


class EntryTest(unittest.TestCase):
    def test_examples(self):
        cases = {
            2: 3,
            12: 28,
            999999937: 999999938,
            1000000016000000063: 1000000018000000080,
            2**61: 4611686018427387903,
            720720: 3249792,
            2**62 - 1: 6148914702689763328,
            561: 864,
            2047: 2160,
            3215031751: 3240747008,
        }
        for x, expected in cases.items():
            self.assertEqual(sigma(x), expected, x)


if __name__ == "__main__":
    unittest.main()
