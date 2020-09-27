#!/usr/bin/python

"""
This scrappy set of functions was mostly used to solve problems presented in the
Coursera course Finding Hidden Messages in DNA (Bioinformatics I) - course #1
week #2 of the Bioinformatics specialization
"""

import unittest
import datetime
from hidden_messages_week1 import find_reverse_complement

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

def hamming_distance(text1, text2):
    """
    Find and return the number of mismatches between two texts representing two
    genomes.
    :param text1: first text for comparison
    :param text2: second text for comparison
    :return: the number of mismatches between text1 and text2, an integer
    """
    count = 0
    for i in range(len(text1)):
        if text1[i] != text2[i]:
            count += 1
    return count

def approx_pattern_matching(pattern, text, dist):
    """
    Find and return starting indexes in text of patterns that have no more than
    dist number of mismatches with pattern
    :param pattern: the pattern for comparison
    :param text: the text to search, representing a genome
    :param dist: maximum number of mismatches
    :return: a list of indexes of patterns matching the above rules
    """
    indexes = []
    for i in range(len(text)):
        test_pattern = text[i:i+len(pattern)]
        if len(test_pattern) == len(pattern):
            mismatches = hamming_distance(pattern, test_pattern)
            if mismatches <= dist:
                indexes.append(i)
    return indexes

def neighbors(pattern, dist):
    """
    Find and return all neighboring mismatch patterns of pattern where dist is
    the maximum number of mismatches allowed
    :param pattern: the original pattern for computing the mismatches
    :param dist: maximum number of mismatches allowed
    :return: a set of mismatches (should also include the original pattern)
    """
    letters = ['A', 'C', 'G', 'T']
    neighborhood = set([])
    if dist == 0:
        return [pattern]
    if len(pattern) == 1:
        return letters
    suffix_neighbors = neighbors(pattern[1:], dist)
    for i in suffix_neighbors:
        if hamming_distance(pattern[1:], i) < dist:
            neighborhood.update([x+i for x in letters])
        else:
            neighborhood.add(pattern[0]+i)
    return neighborhood

def frequent_words_problem_mismatches(text, k, dist):
    """
    Find the most frequently occuring patterns of length k in text, including no
    more than dist mismatches as matches. Return the pattern(s) as a dict.
    Patterns are considered "most frequently occuring" if they occur the same
    number of times and the number of occurances is greater than other patterns.
    :param text: the text to search
    :param k: length of patterns to search for in text
    :param dist: maximum number of mismatches
    :return: a list of the most frequent patterns
    """
    pattern_counts = {}
    for i in range(len(text)):
        pattern = text[i:i+k]
        if len(pattern) == k:
            n = neighbors(pattern, dist)
            for x in n:
                if x in pattern_counts:
                    pattern_counts[x] += 1
                else:
                    pattern_counts[x] = 1

    max_val = max(pattern_counts.values())
    patterns = []

    for key, val in pattern_counts.items():
        if val == max_val:
            patterns.append(key)

    return patterns

def frequent_words_problem_mismatches_wrc(text, k, dist):
    """
    Find the most frequently occuring patterns of length k in text, including no
    more than dist mismatches as matches. Also include the reverse complements of
    the mismatches. Return the pattern(s) as a dict.
    Patterns are considered "most frequently occuring" if they occur the same
    number of times and the number of occurances is greater than other patterns.
    :param text: the text to search
    :param k: length of patterns to search for in text
    :param dist: maximum number of mismatches
    :return: a list of the most frequent patterns
    """
    pattern_counts = {}
    for i in range(len(text)):
        pattern = text[i:i+k]
        if len(pattern) == k:
            n = neighbors(pattern, dist)
            for x in n:
                rc = find_reverse_complement(x)
                if x in pattern_counts:
                    pattern_counts[x] += 1
                else:
                    pattern_counts[x] = 1
                if rc in pattern_counts:
                    pattern_counts[rc] += 1
                else:
                    pattern_counts[rc] = 1

    max_val = max(pattern_counts.values())
    patterns = []

    for key, val in pattern_counts.items():
        if val == max_val:
            patterns.append(key)

    return patterns


class TestFrequentWordsProblemMismatchesWRC(unittest.TestCase):
    fqpmwrc_test1 = frequent_words_problem_mismatches_wrc('ACGTTGCATGTCGCATGATGCATGAGAGCT', 4, 1)
    fqpmwrc_test1 = ' '.join(sorted(fqpmwrc_test1))
    test1_expect = ' '.join(sorted(['ATGT', 'ACAT']))

    fqpmwrc_test2 = frequent_words_problem_mismatches_wrc('AAAAAAAAAA', 2, 1)
    fqpmwrc_test2 = ' '.join(sorted(fqpmwrc_test2))
    test2_expect = ' '.join(sorted(['AT', 'TA']))

    fqpmwrc_test3 = frequent_words_problem_mismatches_wrc('AAT', 3, 0)
    fqpmwrc_test3 = ' '.join(sorted(fqpmwrc_test3))
    test3_expect = ' '.join(sorted(['AAT', 'ATT']))

    def test1_frequent_words_problem_mismatches_wrc(self):
        self.assertEqual(self.fqpmwrc_test1, self.test1_expect)

    def test2_frequent_words_problem_mismatches_wrc(self):
        self.assertEqual(self.fqpmwrc_test2, self.test2_expect)

    def test3_frequent_words_problem_mismatches_wrc(self):
        self.assertEqual(self.fqpmwrc_test3, self.test3_expect)


class TestFrequentWordsProblemMismatches(unittest.TestCase):
    fqpm_test1 = frequent_words_problem_mismatches('ACGTTGCATGTCGCATGATGCATGAGAGCT', 4, 1)
    fqpm_test1 = ' '.join(sorted(fqpm_test1))
    test1_expect = ' '.join(sorted(['ATGC', 'ATGT', 'GATG']))

    fqpm_test2 = frequent_words_problem_mismatches('AAAAAAAAAA', 2, 1)
    fqpm_test2 = ' '.join(sorted(fqpm_test2))
    test2_expect = ' '.join(sorted(['AA', 'AC', 'AG', 'CA', 'AT', 'GA', 'TA']))

    fqpm_test3 = frequent_words_problem_mismatches('AAT', 3, 0)
    fqpm_test3 = ' '.join(sorted(fqpm_test3))
    test3_expect = ' '.join(sorted(['AAT']))

    def test1_frequent_words_problem_mismatches(self):
        self.assertEqual(self.fqpm_test1, self.test1_expect)

    def test2_frequent_words_problem_mismatches(self):
        self.assertEqual(self.fqpm_test2, self.test2_expect)

    def test3_frequent_words_problem_mismatches(self):
        self.assertEqual(self.fqpm_test3, self.test3_expect)


class TestApproxPatternMatching(unittest.TestCase):
    test1_text = ('CGCCCGAATCCAGAACGCATTCCCATATTTCGGGACCACTGGCCTCCACGGTACGGACGT'
                  'CAATCAAAT')
    apm_test1 = approx_pattern_matching('ATTCTGGA', test1_text, 3)
    apm_test1 = ' '.join([str(i) for i in apm_test1])

    test2_text = 'TTTTTTAAATTTTAAATTTTTT'
    apm_test2 = approx_pattern_matching('AAA', test2_text, 2)
    apm_test2 = ' '.join([str(i) for i in apm_test2])

    test3_text = ('GAGCGCTGGGTTAACTCGCTACTTCCCGACGAGCGCTGTGGCGCAAATTGGCGATGAAAC'
                  'TGCAGAGAGAACTGGTCATCCAACTGAATTCTCCCCGCTATCGCATTTTGATGCGCGCCG'
                  'CGTCGATT')
    apm_test3 = approx_pattern_matching('GAGCGCTGG', test3_text, 2)
    apm_test3 = ' '.join([str(i) for i in apm_test3])

    test4_text = ('CCAAATCCCCTCATGGCATGCATTCCCGCAGTATTTAATCCTTTCATTCTGCATATAAGT'
                  'AGTGAAGGTATAGAAACCCGTTCAAGCCCGCAGCGGTAAAACCGAGAACCATGATGAATG'
                  'CACGGCGATTGCGCCATAATCCAAACA')
    apm_test4 = approx_pattern_matching('AATCCTTTCA', test4_text, 3)
    apm_test4 = ' '.join([str(i) for i in apm_test4])

    test5_text = ('CCGTCATCCGTCATCCTCGCCACGTTGGCATGCATTCCGTCATCCCGTCAGGCATACTTC'
                  'TGCATATAAGTACAAACATCCGTCATGTCAAAGGGAGCCCGCAGCGGTAAAACCGAGAAC'
                  'CATGATGAATGCACGGCGATTGC')
    apm_test5 = approx_pattern_matching('CCGTCATCC', test5_text, 3)
    apm_test5 = ' '.join([str(i) for i in apm_test5])

    apm_test6 = approx_pattern_matching('TTT', 'AAAAAA', 3)
    apm_test6 = ' '.join([str(i) for i in apm_test6])

    apm_test7 = approx_pattern_matching('CCA', 'CCACCT', 0)
    apm_test7 = ' '.join([str(i) for i in apm_test7])

    def test1_approx_pattern_matching(self):
        self.assertEqual(self.apm_test1, '6 7 26 27')

    def test2_approx_pattern_matching(self):
        self.assertEqual(self.apm_test2, '4 5 6 7 8 11 12 13 14 15')

    def test3_approx_pattern_matching(self):
        self.assertEqual(self.apm_test3, '0 30 66')

    def test4_approx_pattern_matching(self):
        self.assertEqual(self.apm_test4, '3 36 74 137')

    def test5_approx_pattern_matching(self):
        self.assertEqual(self.apm_test5, '0 7 36 44 48 72 79 112')

    def test6_approx_pattern_matching(self):
        self.assertEqual(self.apm_test6, '0 1 2 3')

    def test7_approx_pattern_matching(self):
        self.assertEqual(self.apm_test7, '0')


class TestHammingDistance(unittest.TestCase):
    def test1_hamming_distance(self):
        self.assertEqual(hamming_distance('GGGCCGTTGGT', 'GGACCGTTGAC'), 3)

    def test2_hamming_distance(self):
        self.assertEqual(hamming_distance('AAAA', 'TTTT'), 4)

    def test3_hamming_distance(self):
        self.assertEqual(hamming_distance('ACGTACGT', 'TACGTACG'), 8)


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
    begin_time = datetime.datetime.now()

    # vals = all_values_of_skew('TAAAGACTGCCGAGAGGCCAACACGAGTGCTAGAACGAGGGGCGTAAACGCGGGTCCGAT')
    # print(' '.join(str(i) for i in vals))
    # with open('dataset_7_6.txt', 'r') as f:
    #     data = f.readlines()
    # blah = minimum_skew(data[0].strip())
    # print(' '.join(str(i) for i in blah))

    #print(frequent_words_problem_mismatches('ACGTTGCATGTCGCATGATGCATGAGAGCT', 4, 1))

    #print(frequent_words_problem_mismatches_wrc('ACGTTGCATGTCGCATGATGCATGAGAGCT', 4, 1))

    print(datetime.datetime.now() - begin_time)
    ########## end manual testing area

    unittest.main()
