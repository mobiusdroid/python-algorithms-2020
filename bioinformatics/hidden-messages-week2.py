#!/usr/bin/python

"""
This scrappy set of functions was mostly used to solve problems presented in the
Coursera course Finding Hidden Messages in DNA (Bioinformatics I) - course #1
week #2 of the Bioinformatics specialization
"""

import unittest
import datetime

def all_values_of_skew(text):
    """
    Return all values of skew for each symbol in text
    :param text: text to find skew values for, representing a genome
    :return: a list of all skew values for each symbol in text
    """
    skew_vals = [0]
    current = 0
    for i in range(len(text)):
        if text[i] == 'C':
            current -= 1
        elif text[i] == 'G':
            current += 1
        else:
            # this is unnecessary, but including to show that for A or T no
            # value is added or subtracted
            current += 0
        skew_vals.append(current)
    return skew_vals

def minimum_skew(text):
    """
    Locate all skew values for text and return a list of the indexes of minimum
    points.
    A quick and dirty method, probably not efficient for large datasets
    :param text: text representing a genome
    :return: a list of indexes of the locations where skew is the lowest
    """
    skews = all_values_of_skew(text)
    minimum_skew = min(skews)
    min_indexes = []
    for i in range(len(skews)):
        if skews[i] == minimum_skew:
            min_indexes.append(i)
    return min_indexes


class TestMinimumSkew(unittest.TestCase):
    test1_text = 'TAAAGACTGCCGAGAGGCCAACACGAGTGCTAGAACGAGGGGCGTAAACGCGGGTCCGAT'
    ms_test1 = minimum_skew(test1_text)
    ms_test1 = ' '.join([str(i) for i in ms_test1])

    ms_test2 = minimum_skew('ACCG')
    ms_test2 = ' '.join([str(i) for i in ms_test2])

    ms_test3 = minimum_skew('ACCC')
    ms_test3 = ' '.join([str(i) for i in ms_test3])

    ms_test4 = minimum_skew('CCGGGT')
    ms_test4 = ' '.join([str(i) for i in ms_test4])

    ms_test5 = minimum_skew('CCGGCCGG')
    ms_test5 = ' '.join([str(i) for i in ms_test5])

    def test1_minimum_skew(self):
        self.assertEqual(self.ms_test1, '11 24')

    def test2_minimum_skew(self):
        self.assertEqual(self.ms_test2, '3')

    def test3_minimum_skew(self):
        self.assertEqual(self.ms_test3, '4')

    def test4_minimum_skew(self):
        self.assertEqual(self.ms_test4, '2')

    def test5_minimum_skew(self):
        self.assertEqual(self.ms_test5, '2 6')


class TestAllValuesOfSkew(unittest.TestCase):
    test1_text = 'CATGGGCATCGGCCATACGCC'
    avos_test1 = all_values_of_skew(test1_text)
    avos_test1 = ' '.join([str(i) for i in avos_test1])
    test1_expect = '0 -1 -1 -1 0 1 2 1 1 1 0 1 2 1 0 0 0 0 -1 0 -1 -2'

    def test1_all_values_of_skew(self):
        self.assertEqual(self.avos_test1, self.test1_expect)


if __name__ == '__main__':

    ########## begin manual testing area
    # begin_time = datetime.datetime.now()

    # vals = all_values_of_skew('TAAAGACTGCCGAGAGGCCAACACGAGTGCTAGAACGAGGGGCGTAAACGCGGGTCCGAT')
    # print(' '.join(str(i) for i in vals))
    # with open('dataset_7_6.txt', 'r') as f:
    #     data = f.readlines()
    # blah = minimum_skew(data[0].strip())
    # print(' '.join(str(i) for i in blah))

    # print(datetime.datetime.now() - begin_time)
    ########## end manual testing area

    unittest.main()
