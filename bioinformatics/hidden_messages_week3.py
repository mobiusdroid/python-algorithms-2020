#!/usr/bin/python

"""
This scrappy set of functions was mostly used to solve problems presented in the
Coursera course Finding Hidden Messages in DNA (Bioinformatics I) - course #1
week #3 of the Bioinformatics specialization
"""

import unittest
import datetime
from hidden_messages_week2 import neighbors

def motif_enumeration(dna, k, d):
    """
    Search a series of strings (dna) for possible motifs of size k with no more
    than d number of mismatches. Return the possible motifs.
    :param dna: the series of dna strings to search
    :param k: length of motifs
    :param d: maximum allowed mismatches
    :return: a list of possible motifs
    """
    dna_list = [i.strip() for i in dna.splitlines()]
    patterns = [set([]) for i in range(len(dna_list))]
    for index, line in enumerate(dna_list):
        for i in range(len(line)):
            pattern = line[i:i+k]
            if len(pattern) == k:
                n = neighbors(pattern, d)
                patterns[index].update(n)
    pattern_counts = {}
    for i in patterns:
        for x in i:
            if x in pattern_counts:
                pattern_counts[x] += 1
            else:
                pattern_counts[x] = 1
    pattern_counts_copy = pattern_counts.copy()
    for k, v in pattern_counts.items():
        if v != len(dna_list):
            del pattern_counts_copy[k]
    return pattern_counts_copy.keys()


class TestMotifEnumeration(unittest.TestCase):
    test1_text = """ATTTGGC
    TGCCTTA
    CGGTATC
    GAAAATT"""
    test1_result = ' '.join(sorted(motif_enumeration(test1_text, 3, 1)))

    test2_text = """ACGT
    ACGT
    ACGT"""
    test2_result = ' '.join(sorted(motif_enumeration(test2_text, 3, 0)))

    test3_text = """AAAAA
    AAAAA
    AAAAA"""
    test3_result = ' '.join(sorted(motif_enumeration(test3_text, 3, 1)))

    test4_text = """AAAAA
    AAAAA
    AACAA"""
    test4_result = ' '.join(sorted(motif_enumeration(test4_text, 3, 0)))

    test5_text = """AACAA
    AAAAA
    AAAAA"""
    test5_result = ' '.join(sorted(motif_enumeration(test5_text, 3, 0)))

    def test1_motif_enumeration(self):
        self.assertEqual(self.test1_result, 'ATA ATT GTT TTT')

    def test2_motif_enumeration(self):
        self.assertEqual(self.test2_result, 'ACG CGT')

    def test3_motif_enumeration(self):
        self.assertEqual(self.test3_result, 'AAA AAC AAG AAT ACA AGA ATA CAA GAA TAA')

    def test4_motif_enumeration(self):
        self.assertEqual(self.test4_result, '')

    def test5_motif_enumeration(self):
        self.assertEqual(self.test5_result, '')


if __name__ == '__main__':

    ########## begin manual testing area
    begin_time = datetime.datetime.now()

    print(datetime.datetime.now() - begin_time)
    ########## end manual testing area

    unittest.main()
