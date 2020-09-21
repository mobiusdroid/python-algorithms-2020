"""
This scrappy set of functions was mostly used to solve problems presented in the
Coursera course Finding Hidden Messages in DNA (Bioinformatics I) - course #1
of the Bioinformatics specialization
"""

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
        try:
            if text[i:i+pattern_len] == pattern:
                count += 1
                indexes.append(i)
        except IndexError:
            pass
    return count, indexes

def find_possible_patterns(text, k):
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
        try:
            pattern = text[i:i+k]
            if pattern in pattern_counts:
                pattern_counts[pattern] += 1
            else:
                pattern_counts[pattern] = 1
        except IndexError:
            pass
    freq_patterns = {}
    try:
        max_count = max(pattern_counts.values())
        for key, val in pattern_counts.items():
            if val == max_count and len(key) == k:
                #freq_patterns.append(key)
                freq_patterns[key] = val
    except ValueError:
        # likely raised if pattern_counts is empty
        pass
    return freq_patterns

def find_clumps(text, k, L, t):
    """
    Search text in sections of length L and search for clumps of size k, return
    dict of patterns if their frequency is t
    :param text: the test to search
    :param k: length of the k-mer patterns to find
    :param L: subsection length of text to search at a single time for clumps
    :param t: number of times the pattern must appear in L
    :return: dict of patterns of frequncy t and size k
    """
    counts = {}
    for i in range(len(text)):
        if len(text[i:-1]) < L:
            # last segment which is smaller than L
            segment = text[i:-1]
        else:
            segment = text[i:i+51]
        possible_patterns = find_possible_patterns(segment, k)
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
        # greater than k, find out if set of t pairs follows the rules as #2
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

def find_reverse_complement(text):
    """
    Find the reverse complement of text
    """
    complements = {'A': 'T', 'G': 'C', 'T': 'A', 'C': 'G'}
    text_reversed = text[::-1]
    reverse_complement = ''
    for i in text_reversed:
        reverse_complement += complements[i]
    return reverse_complement

def find_complement(text):
    """
    Find the direct complement of text
    """
    complements = {'A': 'T', 'G': 'C', 'T': 'A', 'C': 'G'}
    complement = ''
    for i in text:
        complement += complements[i]
    return complement

def number_to_pattern(num, k):
    """
    Convert a number num to a pattern of length k
    """
    remainders = []
    blah = len(str(num))
    pattern_key = {0: 'A', 1: 'C', 2: 'G', 3: 'T'}
    for i in range(k):
        remainders.append(num%blah)
        num = num//blah
    pattern = ''
    remainders.reverse()
    for i in remainders:
        pattern += pattern_key[i]
    return pattern

def PatternToNumber(Pattern):
    pattern_key = {'A': 0, 'C': 1, 'G': 2, 'T': 3}
    pass


#print(number_to_pattern(5437, 8))
#print(find_possible_patterns('ACGCGGCTCTGAAA', 2))
#print(pattern_count('GATATATGCATATACTT', 'ATAT'))
#pattern_count_data = pattern_count('GATATATGCATATACTT', 'ATAT')
#print(' '.join([str(i) for i in pattern_count_data[1]]))
#print(find_possible_patterns('CGCCTAAATAGCCTCGCGGAGCCTTATGTCATACTCGTCCT', 3))
#print(find_reverse_complement('AAAACCCGGT'))
# print(find_complement('AGCT'))
# clumps = find_clumps('TTCCTTTTGG', 8, 29, 3)
# print(clumps)
# clumps_str = ' '.join(clumps.keys())
# print(clumps_str)

begin_time = datetime.datetime.now()

with open('E_coli.txt', 'r') as file:
    data = file.readlines()

data = data[0].strip()
# correct answer is 1904
print(len(find_clumps_efficient(data, 9, 500, 3)))

# data = 'jfhsdfjksdhjkfskhuwheifueuiwvbwuieagefguykgawkefyguyawgfuygewygfuyegfygauwgefygwfgygwaefgagwefggfgaewf'
# print(data)
#
# find_clumps_efficient(data, 9, 20, 1)

print(datetime.datetime.now() - begin_time)
