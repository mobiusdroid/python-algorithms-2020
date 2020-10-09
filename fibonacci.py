#!/usr/bin/python

import datetime
import unittest

def fibonacci(num):
    """
    Calculate and return Fibonacci numbers up to the nth number
    :param num: the nth number
    :return: a list of Fibonacci numbers
    """
    fib_list = [1]
    for i in range(num):
        if i == 0:
            fib_list.append(1)
        else:
            fib_list.append(fib_list[i] + fib_list[i-1])
    return fib_list

def negafibonacci(num):
    """
    Calculate and return negative Fibonacci numbers down to the nth number
    :param num: the nth number
    :return: a list of negative Fibonacci numbers
    """
    fibneg_list = [-1]
    for i in range(0, num, -1):
        if i == 0:
            fibneg_list.append(-1)
        else:
            fibneg_list.append(fibneg_list[abs(i)] + fibneg_list[abs(i)-1])
    return fibneg_list

begin_time = datetime.datetime.now()

print(fibonacci(20))

print(negafibonacci(-20))

print(datetime.datetime.now() - begin_time)
