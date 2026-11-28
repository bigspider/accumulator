from accumulator.common import (
    hook_index,
    floor_lg,
    ceil_lg,
    is_power_of_2,
    largest_power_of_2_less_than,
    highest_divisor_power_of_2,
    zeros,
    pred,
    rpred,
    iroot,
    iroot_ceil,
)

import unittest


class CommonTestSuite(unittest.TestCase):
    """Tests for functions in common."""

    def test_hook_index(self):
        self.assertEqual(hook_index(0b11000101010100101001000, 0), 0b11000101010100101000111)
        self.assertEqual(hook_index(0b11000101010100101001000, 1), 0b11000101010100101000110)
        self.assertEqual(hook_index(0b11000101010100101001000, 2), 0b11000101010100101000100)
        self.assertEqual(hook_index(0b11000101010100101001000, 3), 0b11000101010100101001000)
        self.assertEqual(hook_index(0b11000101010100101001000, 4), 0b11000101010100100110000)
        self.assertEqual(hook_index(0b11000101010100101001000, 5), 0b11000101010100100100000)
        self.assertEqual(hook_index(0b11000101010100101001000, 6), 0b11000101010100101000000)
        self.assertEqual(hook_index(0b11000101010100101001000, 7), 0b11000101010100010000000)

    def test_floor_lg(self):
        self.assertEqual(floor_lg(1), 0)
        self.assertEqual(floor_lg(2), 1)
        self.assertEqual(floor_lg(3), 1)
        self.assertEqual(floor_lg(4), 2)
        self.assertEqual(floor_lg(5), 2)
        self.assertEqual(floor_lg(6), 2)
        self.assertEqual(floor_lg(7), 2)
        self.assertEqual(floor_lg(8), 3)
        self.assertEqual(floor_lg(9), 3)
        self.assertEqual(floor_lg(10), 3)
        self.assertEqual(floor_lg(11), 3)
        self.assertEqual(floor_lg(12), 3)
        self.assertEqual(floor_lg(13), 3)
        self.assertEqual(floor_lg(14), 3)
        self.assertEqual(floor_lg(15), 3)
        self.assertEqual(floor_lg(16), 4)
        self.assertEqual(floor_lg(17), 4)

    def test_ceil_lg(self):
        self.assertEqual(ceil_lg(1), 0)
        self.assertEqual(ceil_lg(2), 1)
        self.assertEqual(ceil_lg(3), 2)
        self.assertEqual(ceil_lg(4), 2)
        self.assertEqual(ceil_lg(5), 3)
        self.assertEqual(ceil_lg(6), 3)
        self.assertEqual(ceil_lg(7), 3)
        self.assertEqual(ceil_lg(8), 3)
        self.assertEqual(ceil_lg(9), 4)
        self.assertEqual(ceil_lg(10), 4)
        self.assertEqual(ceil_lg(11), 4)
        self.assertEqual(ceil_lg(12), 4)
        self.assertEqual(ceil_lg(13), 4)
        self.assertEqual(ceil_lg(14), 4)
        self.assertEqual(ceil_lg(15), 4)
        self.assertEqual(ceil_lg(16), 4)
        self.assertEqual(ceil_lg(17), 5)

    def test_highest_divisor_power_of_2(self):
        self.assertEqual(highest_divisor_power_of_2(0), 0)
        self.assertEqual(highest_divisor_power_of_2(1), 1)
        self.assertEqual(highest_divisor_power_of_2(2), 2)
        self.assertEqual(highest_divisor_power_of_2(3), 1)
        self.assertEqual(highest_divisor_power_of_2(4), 4)
        self.assertEqual(highest_divisor_power_of_2(5), 1)
        self.assertEqual(highest_divisor_power_of_2(6), 2)
        self.assertEqual(highest_divisor_power_of_2(7), 1)
        self.assertEqual(highest_divisor_power_of_2(8), 8)
        self.assertEqual(highest_divisor_power_of_2(9), 1)
        self.assertEqual(highest_divisor_power_of_2(10), 2)
        self.assertEqual(highest_divisor_power_of_2(11), 1)
        self.assertEqual(highest_divisor_power_of_2(12), 4)
        self.assertEqual(highest_divisor_power_of_2(13), 1)
        self.assertEqual(highest_divisor_power_of_2(14), 2)
        self.assertEqual(highest_divisor_power_of_2(15), 1)
        self.assertEqual(highest_divisor_power_of_2(16), 16)

    def test_largest_power_of_2_less_than(self):
        self.assertEqual(largest_power_of_2_less_than(2), 1)
        self.assertEqual(largest_power_of_2_less_than(3), 2)
        self.assertEqual(largest_power_of_2_less_than(4), 2)
        self.assertEqual(largest_power_of_2_less_than(5), 4)
        self.assertEqual(largest_power_of_2_less_than(6), 4)
        self.assertEqual(largest_power_of_2_less_than(7), 4)
        self.assertEqual(largest_power_of_2_less_than(8), 4)
        self.assertEqual(largest_power_of_2_less_than(9), 8)
        self.assertEqual(largest_power_of_2_less_than(10), 8)
        self.assertEqual(largest_power_of_2_less_than(11), 8)
        self.assertEqual(largest_power_of_2_less_than(12), 8)
        self.assertEqual(largest_power_of_2_less_than(13), 8)
        self.assertEqual(largest_power_of_2_less_than(14), 8)
        self.assertEqual(largest_power_of_2_less_than(15), 8)
        self.assertEqual(largest_power_of_2_less_than(16), 8)
        self.assertEqual(largest_power_of_2_less_than(17), 16)

    def test_iroot(self):
        for i in range(0, 10):
            self.assertEqual(iroot(1, i), i)

        self.assertEqual(iroot(2, 0), 0)
        self.assertEqual(iroot(2, 1), 1)
        self.assertEqual(iroot(2, 2), 1)
        self.assertEqual(iroot(2, 3), 1)
        self.assertEqual(iroot(2, 4), 2)
        self.assertEqual(iroot(2, 5), 2)
        self.assertEqual(iroot(2, 8), 2)
        self.assertEqual(iroot(2, 9), 3)
        self.assertEqual(iroot(2, 10), 3)
        self.assertEqual(iroot(3, 63), 3)
        self.assertEqual(iroot(3, 64), 4)
        self.assertEqual(iroot(3, 65), 4)

    def test_iroot_ceil(self):
        for i in range(0, 10):
            self.assertEqual(iroot_ceil(1, i), i)

        self.assertEqual(iroot_ceil(2, 0), 0)
        self.assertEqual(iroot_ceil(2, 1), 1)
        self.assertEqual(iroot_ceil(2, 2), 2)
        self.assertEqual(iroot_ceil(2, 3), 2)
        self.assertEqual(iroot_ceil(2, 4), 2)
        self.assertEqual(iroot_ceil(2, 5), 3)
        self.assertEqual(iroot_ceil(2, 8), 3)
        self.assertEqual(iroot_ceil(2, 9), 3)
        self.assertEqual(iroot_ceil(2, 10), 4)
        self.assertEqual(iroot_ceil(3, 63), 4)
        self.assertEqual(iroot_ceil(3, 64), 4)
        self.assertEqual(iroot_ceil(3, 65), 5)

    def test_is_power_of_2(self):
        self.assertFalse(is_power_of_2(-2))
        self.assertFalse(is_power_of_2(-1))
        self.assertFalse(is_power_of_2(0))
        self.assertTrue(is_power_of_2(1))
        self.assertTrue(is_power_of_2(2))
        self.assertFalse(is_power_of_2(3))
        self.assertTrue(is_power_of_2(4))
        self.assertFalse(is_power_of_2(6))
        self.assertTrue(is_power_of_2(8))

    def test_zeros(self):
        self.assertEqual(zeros(0), 0)
        self.assertEqual(zeros(1), 0)
        self.assertEqual(zeros(2), 1)
        self.assertEqual(zeros(3), 0)
        self.assertEqual(zeros(4), 2)
        self.assertEqual(zeros(6), 1)
        self.assertEqual(zeros(24), 3)
        self.assertEqual(zeros(88), 3)

    def test_rpred(self):
        for n in range(1, 129):
            for m in range(1, n + 1):
                expected = n
                while pred(expected) >= m:
                    expected = pred(expected)
                self.assertEqual(rpred(n, m), expected)


if __name__ == '__main__':
    unittest.main()
