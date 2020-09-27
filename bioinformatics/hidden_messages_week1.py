#!/usr/bin/python

"""
This scrappy set of functions was mostly used to solve problems presented in the
Coursera course Finding Hidden Messages in DNA (Bioinformatics I) - course #1
week #1 of the Bioinformatics specialization
"""

import unittest
import datetime

def pattern_count(text, pattern):
    """
    Count the number of times pattern appears in text, including overlap. Return
    the count and starting indexes of the pattern.
    :param text: full text of possible patterns
    :param pattern: pattern to search for
    :return: tuple containing the pattern count (tuple[0], an integer) and the
    starting indexes of the pattern (tuple[1], a list)
    """
    pattern_len = len(pattern)
    text_len = len(text)
    count = 0
    indexes = []
    for i in range(text_len):
        if text[i:i+pattern_len] == pattern:
            count += 1
            indexes.append(i)
    return count, indexes

def frequent_words_problem(text, k):
    """
    Find the most frequently occuring patterns of length k in text. Return the
    pattern(s) as a dict. Patterns are considered "most frequently occuring" if
    they occur the same number of times and the number of occurances is greater
    than other patterns.
    :param text: the text to search
    :param k: length of patterns to search for in text
    :return: a dict of most frequently occuring patterns and their counts
    """
    text_len = len(text)
    pattern_counts = {}
    for i in range(text_len):
        pattern = text[i:i+k]
        if pattern in pattern_counts:
            pattern_counts[pattern] += 1
        else:
            if len(pattern) == k:
                pattern_counts[pattern] = 1
    freq_patterns = {}
    if pattern_counts:
        max_count = max(pattern_counts.values())
        for key, val in pattern_counts.items():
            if val == max_count and len(key) == k:
                freq_patterns[key] = val
    return freq_patterns

def find_clumps(text, k, L, t):
    """
    Search text in sections of length L and search for clumps of size k, return
    dict of patterns if their frequency is t
    :param text: the text to search
    :param k: length of the k-mer patterns to find
    :param L: subsection length of text to search at a single time for clumps
    :param t: number of times the pattern must appear in L
    :return: dict of patterns of frequncy t and size k
    """
    counts = {}
    for i in range(len(text)):
        if len(text[i:]) < L:
            # last segment which is smaller than L
            segment = text[i:]
        else:
            segment = text[i:i+L]
        possible_patterns = frequent_words_problem(segment, k)
        if possible_patterns:
            for key, val in possible_patterns.items():
                if val == t:
                    counts[key] = val
    return counts

def find_clumps_efficient(text, k, L, t):
    """
    Same as find_clumps, but hopefully much more efficient with large data sets
    This function was used to solve the following problem:
    Rules: How many different 9-mers form (500,3)-clumps in the E. coli genome?
    (In other words, do not count a 9-mer more than once.)
    :param text: the text to search
    :param k: length of the k-mer patterns to find
    :param L: subsection length of text to search at a single time for clumps
    :param t: number of times the pattern must appear in L
    :return: a list of all the unique patterns in text according to the above rules
    """
    length = len(text)

    all_kmers = {}

    for i in range(0, length):
        # extract each section of text of size k as a possible k-mer
        kmer = text[i:i+k]
        if kmer in all_kmers:
            # append starting and ending point of k-mer to list val if k-mer key
            # in all_kmers
            all_kmers[kmer].append([i, i+k])
        else:
            if len(kmer) == k:
                # if k-mer doesn't already exist in all_kmers, add it and the
                # first starting point / ending point pair. Check to make sure the
                # k-mer is length k to avoid adding ones at the end that are
                # shorter
                all_kmers[kmer] = [[i, i+k]]

    # make a copy of all_kmers to clean out k-mers that don't match the rules
    all_kmers_copy = all_kmers.copy()

    # loop through the keys and val lists and do some cleanup
    for key, val in all_kmers.items():
        # 1. if the length of the list of starting points / ending points is less
        # than t, remove the k-mer from the dict so it's no longer considered
        if len(val) < t:
            del all_kmers_copy[key]
        # 2. if the length of the list of starting points / ending points is
        # exactly k, determine if the difference between the first starting point
        # and the last ending point is less than or equal to L. If not, remove
        # the k-mer from the dict
        if len(val) == t:
            maxnum = val[2][1]
            minnum = val[0][0]
            if maxnum - minnum > L:
                del all_kmers_copy[key]
        # 3. if the length of the list of starting points / ending points is
        # greater than k, find out if set of t pairs follows the rules of #2
        # above (diff between start and end <= L). If so, increment track and
        # remove the k-mer if track remains 0
        if len(val) > t:
            track = 0
            for i in range(len(val)):
                if len(val[i:]) >= t:
                    maxnum = val[i:i+t][2][1]
                    minnum = val[i:i+t][0][0]
                    if maxnum - minnum <= L:
                        track += 1
            if track == 0:
                del all_kmers_copy[key]
    return all_kmers_copy.keys()

def find_reverse_complement(pattern):
    """
    Find and return the reverse complement of pattern
    :param pattern: k-mer pattern
    :return: the reverse complement of pattern
    """
    complements = {'A': 'T', 'G': 'C', 'T': 'A', 'C': 'G'}
    text_reversed = pattern[::-1]
    reverse_complement = ''
    for i in text_reversed:
        reverse_complement += complements[i]
    return reverse_complement

def number_to_pattern(num, k):
    """
    Convert a number num to a pattern of length k
    :param num: the number to convert
    :param k: length of the pattern
    :return: the pattern, string
    """
    symbol_key = {0: 'A', 1: 'C', 2: 'G', 3: 'T'}
    if k == 1:
        return symbol_key[num]
    prefix_index = num // 4
    r = num % 4
    symbol = symbol_key[r]
    prefix_pattern = number_to_pattern(prefix_index, k - 1)
    return prefix_pattern+symbol

def pattern_to_number(pattern):
    """
    Convert a pattern to a number and return the number (integer)
    :param pattern: the pattern to convert
    :return: the pattern converted to a number (integer)
    """
    symbol_key = {'A': 0, 'C': 1, 'G': 2, 'T': 3}
    if not pattern:
        return 0
    symbol = symbol_key[pattern[-1]]
    prefix = pattern[0:-1]
    return 4 * pattern_to_number(prefix) + symbol

def computing_frequencies(text, k):
    """
    Search text for all possible k-mers and return a list of their frequencies.
    :param text: the text to search
    :param k: length of the k-mer to search for
    :return: a list of k-mer frequencies in text
    """
    freqs = [0 for i in range(4**k)]
    for i in range(len(text)):
        pattern = text[i:i+k]
        if len(pattern) == k:
            j = pattern_to_number(pattern)
            freqs[j] += 1
    return freqs


class TestNumberToPattern(unittest.TestCase):
    def test1_number_to_pattern(self):
        self.assertEqual(number_to_pattern(45, 4), 'AGTC')


class TestPatternToNumber(unittest.TestCase):
    def test1_pattern_to_number(self):
        self.assertEqual(pattern_to_number('AGT'), 11)

    def test2_pattern_to_number(self):
        self.assertEqual(pattern_to_number('CTTCTCACGTACAACAAAATC'), 2161555804173)


class TestComputingFrequencies(unittest.TestCase):
    test1_result = computing_frequencies('ACGCGGCTCTGAAA', 2)
    test1_result = ' '.join([str(i) for i in test1_result])
    test1_expect = '2 1 0 0 0 0 2 2 1 2 1 0 0 1 1 0'

    test2_result = computing_frequencies('AAAAC', 2)
    test2_result = ' '.join([str(i) for i in test2_result])
    test2_expect = '3 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0'

    test3_result = computing_frequencies('TTAAA', 2)
    test3_result = ' '.join([str(i) for i in test3_result])
    test3_expect = '2 0 0 0 0 0 0 0 0 0 0 0 1 0 0 1'

    test4_result = computing_frequencies('AAA', 2)
    test4_result = ' '.join([str(i) for i in test4_result])
    test4_expect = '2 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0'

    def test1_computing_frequencies(self):
        self.assertEqual(self.test1_result, self.test1_expect)

    def test2_computing_frequencies(self):
        self.assertEqual(self.test2_result, self.test2_expect)

    def test3_computing_frequencies(self):
        self.assertEqual(self.test3_result, self.test3_expect)

    def test4_computing_frequencies(self):
        self.assertEqual(self.test4_result, self.test4_expect)


class TestFindClumps(unittest.TestCase):
    test1_text = ('CGGACTCGACAGATGTGAAGAACGACAATGTGAAGACTCGACACGACAGAGTGAAGAGAA'
                  'GAGGAAACATTGTAA')
    fc_test1 = find_clumps(test1_text, 5, 50, 4)
    fc_test1 = ' '.join(sorted(fc_test1.keys()))

    fc_test2 = find_clumps('AAAACGTCGAAAAA', 2, 4, 2)
    fc_test2 = ' '.join(sorted(fc_test2.keys()))

    fc_test3 = find_clumps('ACGTACGT', 1, 5, 2)
    fc_test3 = ' '.join(sorted(fc_test3.keys()))

    test4_text = ('CCACGCGGTGTACGCTGCAAAAAGCCTTGCTGAATCAAATAAGGTTCCAGCACATCCTCA'
                  'ATGGTTTCACGTTCTTCGCCAATGGCTGCCGCCAGGTTATCCAGACCTACAGGTCCACCA'
                  'AAGAACTTATCGATTACCGCCAGCAACAATTTGCGGTCCATATAATCGAAACCTTCAGCA'
                  'TCGACATTCAACATATCCAGCG')
    fc_test4 = find_clumps(test4_text, 3, 25, 3)
    fc_test4 = ' '.join(sorted(fc_test4.keys()))

    def test1_find_clumps(self):
        self.assertEqual(self.fc_test1, 'CGACA GAAGA')

    def test2_find_clumps(self):
        self.assertEqual(self.fc_test2, 'AA')

    def test3_find_clumps(self):
        self.assertEqual(self.fc_test3, 'A C G T')

    def test4_find_clumps(self):
        self.assertEqual(self.fc_test4, 'AAA CAG CAT CCA GCC TTC')


class TestFindReverseComplement(unittest.TestCase):

    def test1_find_reverse_complement(self):
        self.assertEqual(find_reverse_complement('AAAACCCGGT'), 'ACCGGGTTTT')

    def test2_find_reverse_complement(self):
        self.assertEqual(find_reverse_complement('ACACAC'), 'GTGTGT')

class TestPatternCount(unittest.TestCase):
    pc_test1 = pattern_count('GCGCG', 'GCG')

    pc_test2 = pattern_count('ACGTACGTACGT', 'CG')

    test3_text = ('AAAGAGTGTCTGATAGCAGCTTCTGAACTGGTTACCTGCCGTGAGTAAATTAAATTTTAT'
                  'TGACTTAGGTCACTAAATACTTTAACCAATATAGGCATAGCGCACAGACAGATAATAATT'
                  'ACAGAGTACACAACATCCAT')
    pc_test3 = pattern_count(test3_text, 'AAA')

    test4_text = ('AGCGTGCCGAAATATGCCGCCAGACCTGCTGCGGTGGCCTCGCCGACTTCACGGATGCCA'
                  'AGTGCATAGAGGAAGCGAGCAAAGGTGGTTTCTTTCGCTTTATCCAGCGCGTTAACCACG'
                  'TTCTGTGCCGACTTT')
    pc_test4 = pattern_count(test4_text, 'TTT')

    pc_test5 = pattern_count('GGACTTACTGACGTACG', 'ACT')

    pc_test6 = pattern_count('ATCCGATCCCATGCCCATG', 'CC')

    def test1_pattern_count(self):
        self.assertEqual(self.pc_test1[0], 2)

    def test2_pattern_count(self):
        self.assertEqual(self.pc_test2[0], 3)

    def test3_pattern_count(self):
        self.assertEqual(self.pc_test3[0], 4)

    def test4_pattern_count(self):
        self.assertEqual(self.pc_test4[0], 4)

    def test5_pattern_count(self):
        self.assertEqual(self.pc_test5[0], 2)

    def test6_pattern_count(self):
        self.assertEqual(self.pc_test6[0], 5)


class TestFrequentWordsProblem(unittest.TestCase):
    fwp_test1 = frequent_words_problem('ACGTTGCATGTCGCATGATGCATGAGAGCT', 4)
    fwp_test1 = ' '.join(sorted(fwp_test1.keys()))

    test2_text = ('TGGTAGCGACGTTGGTCCCGCCGCTTGAGAATCTGGATGAACATAAGCTCCCACTTGGCTT'
                 'ATTCAGAGAACTGGTCAACACTTGTCTCTCCCAGCCAGGTCTGACCACCGGGCAACTTTTA'
                 'GAGCACTATCGTGGTACAAATAATGCTGCCA')
    fwp_test2 = frequent_words_problem(test2_text, 3)
    fwp_test2 = ' '.join(sorted(fwp_test2.keys()))

    test3_text = ('CAGTGGCAGATGACATTTTGCTGGTCGACTGGTTACAACAACGCCTGGGGCTTTTGAGCA'
                  'ACGAGACTTTTCAATGTTGCACCGTTTGCTGCATGATATTGAAAACAATATCACCAAATA'
                  'AATAACGCCTTAGTAAGTAGCTTTT')
    fwp_test3 = frequent_words_problem(test3_text, 4)
    fwp_test3 = ' '.join(sorted(fwp_test3.keys()))

    test4_text = ('ATACAATTACAGTCTGGAACCGGATGAACTGGCCGCAGGTTAACAACAGAGTTGCCAGGC'
                  'ACTGCCGCTGACCAGCAACAACAACAATGACTTTGACGCGAAGGGGATGGCATGAGCGAA'
                  'CTGATCGTCAGCCGTCAGCAACGAGTATTGTTGCTGACCCTTAACAATCCCGCCGCACGT'
                  'AATGCGCTAACTAATGCCCTGCTG')
    fwp_test4 = frequent_words_problem(test4_text, 5)
    fwp_test4 = ' '.join(sorted(fwp_test4.keys()))

    test5_text = ('CCAGCGGGGGTTGATGCTCTGGGGGTCACAAGATTGCATTTTTATGGGGTTGCAAAAATG'
                  'TTTTTTACGGCAGATTCATTTAAAATGCCCACTGGCTGGAGACATAGCCCGGATGCGCGT'
                  'CTTTTACAACGTATTGCGGGGTAAAATCGTAGATGTTTTAAAATAGGCGTAAC')
    fwp_test5 = frequent_words_problem(test5_text, 5)
    fwp_test5 = ' '.join(sorted(fwp_test5.keys()))

    def test1_frequent_words_problem(self):
        self.assertEqual(self.fwp_test1, 'CATG GCAT')

    def test2_frequent_words_problem(self):
        self.assertEqual(self.fwp_test2, 'TGG')

    def test3_frequent_words_problem(self):
        self.assertEqual(self.fwp_test3, 'TTTT')

    def test4_frequent_words_problem(self):
        self.assertEqual(self.fwp_test4, 'AACAA')

    def test5_frequent_words_problem(self):
        self.assertEqual(self.fwp_test5, 'AAAAT GGGGT TTTTA')


if __name__ == '__main__':

    ########## begin manual testing area
    # begin_time = datetime.datetime.now()

    # print(pattern_to_number('CTGGCGCGAATCAGA'))
    # print(number_to_pattern(6010, 7))
    #print(computing_frequencies('ACGCGGCTCTGAAA', 2))

    ########## begin test the find_clumps_efficient on the E coli genome text
    # with open('E_coli.txt', 'r') as file:
    #     data = file.readlines()
    #
    # data = data[0].strip()
    # # correct answer is 1904
    # print(len(find_clumps_efficient(data, 9, 500, 3)))
    ########## end test the find_clumps_efficient on the E coli genome text

    # print(datetime.datetime.now() - begin_time)
    ########## end manual testing area

    unittest.main()
