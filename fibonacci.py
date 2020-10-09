#!/usr/bin/python

import datetime
import unittest

def fibonacci(num):
    """
    Calculate and return Fibonacci numbers up to the nth number
    :param num: the nth number
    :return: a list of Fibonacci numbers
    """
    assert num >= 0 and isinstance(num, int)
    if num <= 1:
        return [num]
    fib_list = []
    for i in range(0, num):
        if i <= 1:
            fib_list.append(i)
        else:
            fib_list.append(fib_list[i-1] + fib_list[i-2])
    return fib_list

def negafibonacci(num):
    """
    Calculate and return negative Fibonacci numbers down to the nth number
    :param num: the nth number
    :return: a list of negative Fibonacci numbers
    """
    assert num <= 0 and isinstance(num, int)
    if num >= -1:
        return [num]
    fibneg_list = []
    for i in range(0, num, -1):
        if i >= -1:
            fibneg_list.append(i)
        else:
            fibneg_list.append(fibneg_list[abs(i)-1] + fibneg_list[abs(i)-2])
    return fibneg_list


class TestFibonacci(unittest.TestCase):

    def test1_fibonacci(self):
        self.assertEqual(fibonacci(7), [0, 1, 1, 2, 3, 5, 8])

    def test2_fibonacci(self):
        self.assertEqual(fibonacci(0), [0])

    def test3_fibonacci(self):
        self.assertEqual(fibonacci(1), [1])

    def test4_fibonacci(self):
        self.assertRaises(AssertionError, fibonacci, -3)

    def test5_fibonacci(self):
        self.assertRaises(AssertionError, fibonacci, 3.7)


class TestNegaFibonacci(unittest.TestCase):

    def test1_negafibonacci(self):
        self.assertEqual(negafibonacci(-7), [0, -1, -1, -2, -3, -5, -8])

    def test2_negafibonacci(self):
        self.assertEqual(negafibonacci(0), [0])

    def test3_negafibonacci(self):
        self.assertEqual(negafibonacci(-1), [-1])

    def test4_negafibonacci(self):
        self.assertRaises(AssertionError, negafibonacci, 3)

    def test5_negafibonacci(self):
        self.assertRaises(AssertionError, negafibonacci, -3.7)


if __name__ == '__main__':

    unittest.main()

    # begin_time = datetime.datetime.now()
    #
    # print(fibonacci(0))
    #
    # print(negafibonacci(0))
    #
    # print(datetime.datetime.now() - begin_time)
