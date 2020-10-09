#!/usr/bin/python

import datetime
import unittest
import math

def euclids_algorithm(num1, num2):
    """
    Find and return the greatest common factor by using Euclid's algorithm
    :param num1: first number
    :param num2: second number
    :return: greatest common factor of num1 and num2
    """
    assert num1 > 0 and isinstance(num1, int)
    assert num2 > 0 and isinstance(num2, int)
    min_num = min(num1, num2)
    max_num = max(num1, num2)
    multiplier = math.floor(max_num / min_num)
    new_min = max_num - (min_num * multiplier)
    if new_min == 0:
        return min_num
    else:
        return euclids_algorithm(min_num, new_min)


class TestEuclidsAlgorithm(unittest.TestCase):

    def test1_euclids_algorithm(self):
        self.assertEqual(euclids_algorithm(12, 18), 6)

    def test2_euclids_algorithm(self):
        self.assertEqual(euclids_algorithm(1, 1), 1)

    def test3_euclids_algorithm(self):
        self.assertRaises(AssertionError, euclids_algorithm, 0, 9)

    def test4_euclids_algorithm(self):
        self.assertRaises(AssertionError, euclids_algorithm, 5.7, 9)

    def test5_euclids_algorithm(self):
        self.assertEqual(euclids_algorithm(182664, 154875), 177)

    def test6_euclids_algorithm(self):
        self.assertEqual(euclids_algorithm(4296247865323278427654, 892362536257643), 1)

    def test7_euclids_algorithm(self):
        self.assertEqual(euclids_algorithm(177, 137688), 3)


if __name__ == '__main__':

    unittest.main()

    # begin_time = datetime.datetime.now()
    #
    # print(euclids_algorithm(4296247865323278427654, 892362536257643))
    #
    # print(datetime.datetime.now() - begin_time)
