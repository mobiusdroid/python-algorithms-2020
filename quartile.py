#!/usr/bin/python

import unittest

def median(dlist):
    """
    Find and return the median / middle quartile of a list of integers and/or floats
    :param dlist: a list of integers and/or floats
    :return: median of dlist
    """
    mid = len(dlist)//2
    if len(dlist) % 2 == 0:
        median = (dlist[mid] + dlist[mid-1]) / 2
    else:
        median = dlist[mid]
    return median

def split_list(dlist):
    """
    Split a list into two equal halves and return the two halves as a nested
    list. The middle item is discarded if the list length is odd.
    :param dlist: a list of integers and/or floats
    :return: a list of two lists, dlist split in half
    """
    mid = len(dlist)//2
    if len(dlist) % 2 == 0:
        first = dlist[0:mid]
        second = dlist[mid:]
    else:
        first = dlist[0:mid]
        second = dlist[mid+1:]
    return [first, second]

def quartile(dlist):
    """
    Calculate the first quartile (q1), second quartile (q2), and median of a
    list of integers and/or floats. Return a list containing q1, median, and q2.
    :param dlist: a list of integers and/or floats
    :return: a list of integers and/or floats for q1, median, and q2
    """
    dlist = sorted(dlist)
    q1 = median(split_list(dlist)[0])
    mid = median(dlist)
    q2 = median(split_list(dlist)[1])
    return [q1, mid, q2]


class TestQuartile(unittest.TestCase):
    test1 = quartile([3, 7, 8, 5, 12, 14, 21, 13, 18])
    test2 = quartile([3, 7, 8, 5, 12, 14, 21, 15, 18, 14])
    test3 = quartile([4, 17, 7, 14, 18, 12, 3, 16, 10, 4, 4, 12])

    def test1a_quartile(self):
        self.assertEqual(self.test1[0], 6.0)

    def test1b_quartile(self):
        self.assertEqual(self.test1[1], 12)

    def test1c_quartile(self):
        self.assertEqual(self.test1[2], 16.0)

    def test2a_quartile(self):
        self.assertEqual(self.test2[0], 7)

    def test2b_quartile(self):
        self.assertEqual(self.test2[1], 13.0)

    def test2c_quartile(self):
        self.assertEqual(self.test2[2], 15)

    def test3a_quartile(self):
        self.assertEqual(self.test3[0], 4.0)

    def test3b_quartile(self):
        self.assertEqual(self.test3[1], 11.0)

    def test3c_quartile(self):
        self.assertEqual(self.test3[2], 15.0)

if __name__ == '__main__':
    unittest.main()
