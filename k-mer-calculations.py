import collections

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
        except KeyError:
            pass
    return count, indexes

def find_possible_patterns(text, k):
    """
    Find the most frequently occuring patterns of length k in text. Return the
    pattern(s) as a list. Patterns are considered "most frequently occuring" if
    they occur the same number of times and the number of occurances is greater
    than other patterns.
    :param text: the text to search
    :param k: length of patterns to search for in text
    :return: a list of most frequently occuring patterns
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
        except KeyError:
            pass
    max_count = max(pattern_counts.values())
    freq_patterns = []
    for k, v in pattern_counts.items():
        if v == max_count:
            freq_patterns.append(k)
    # debug stuff
    #return ' '.join(sorted(freq_patterns)), collections.OrderedDict(sorted(pattern_counts.items()))
    return sorted(freq_patterns)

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
    Find the complement of text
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
pattern_count_data = pattern_count('GATATATGCATATACTT', 'ATAT')
print(' '.join([str(i) for i in pattern_count_data[1]]))
#print(find_possible_patterns('CGCCTAAATAGCCTCGCGGAGCCTTATGTCATACTCGTCCT', 3))
#print(find_reverse_complement('AAAACCCGGT'))
# print(find_complement('AGCT'))
