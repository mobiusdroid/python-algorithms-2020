#!/usr/bin/python

import random
import datetime

def binary_search(l, i, start, end):

    mid = (start + end) // 2

    if i == l[mid]:
        return mid
    if i == l[start]:
        return start
    if i == l[end]:
        return end
    if end - start == 1:
        return -1

    if i < l[mid]:
        return binary_search(l, i, start, mid)
    else:
        return binary_search(l, i, mid, end)

begin_time = datetime.datetime.now()

stuff = 3 * 10**4
blah = [i for i in range(stuff)]

bleh = [i for i in range(stuff)]
random.shuffle(bleh)
bleh.append(923453)

for num in bleh:
    binary_search(blah, num, 0, len(blah)-1)

print(datetime.datetime.now() - begin_time)
