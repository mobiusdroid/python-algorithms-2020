#!/usr/bin/python

"""
this is crazy slow, need to find a way to improve
"""

import datetime
import math
import unittest

def get_factorial(num):
    """
    Find and return the facorial of num. Finding a factorial can also be
    accomplished with math.factorial().
    :param num: integer, number to get the facorial of
    :return: the factorial of num
    ex
    num = 6
    6 * 5 * 4 * 3 * 2 * 1 = 720
    """
    assert isinstance(num, int)
    if num >= -1 and num <= 2:
        return num
    if num > 0:
        f = math.prod([i for i in range(1, num+1)])
    else:
        f = math.prod([i for i in range(-1, num-1, -1)])
    return f


class TestGetFactorial(unittest.TestCase):

    def test1_get_factorial(self):
        self.assertEqual(get_factorial(6), 720)

    def test2_get_factorial(self):
        self.assertEqual(get_factorial(-2), 2)

    def test3_get_factorial(self):
        self.assertRaises(AssertionError, get_factorial, 4.5)

    def test4_get_factorial(self):
        self.assertRaises(AssertionError, get_factorial, -6.2)

    def test5_get_factorial(self):
        self.assertRaises(AssertionError, get_factorial, '6.7')

    def test6_get_factorial(self):
        self.assertEqual(get_factorial(-4), 24)

    def test7_get_factorial(self):
        self.assertEqual(get_factorial(5), 120)


if __name__ == '__main__':

    unittest.main()

    # begin_time = datetime.datetime.now()
    #
    # #slow
    # print(get_factorial(38624397645697655))
    #
    # print(datetime.datetime.now() - begin_time)
