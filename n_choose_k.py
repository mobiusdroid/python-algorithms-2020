#!/usr/bin/python

import datetime
import math
import unittest

def nCk(n, k):
    """
    Solve and return n choose k (nCk)
    How many combinations of k elements can be chosen from n items?
    :param n: number of items to choose from
    :param k: combinations of length k
    :return: number of combinations
    """
    # 5 choose 3
    # (5 * 5-1 * 5-2) / (3!)
    top = math.prod([i for i in range(n, n-k, -1)])
    bottom = math.factorial(k)
    c = top / bottom
    return c


print(nCk(1000, 3)) # 166167000.0
print(nCk(100, 3)) # 161700.0
print(nCk(10, 3)) # 120.0
print(nCk(5, 4)) # 5.0
print(nCk(5, 3)) # 10.0
