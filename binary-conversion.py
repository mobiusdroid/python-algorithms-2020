#!/usr/bin/python

import unittest

def binary_to_decimal(binary_num):
    """
    Convert a binary number to decimal, return the decimal number as an integer
    :param binary_num: a string of 0s and 1s representing a binary number
    :return: the decimal conversion as an integer
    """
    assert len(binary_num) == 8, 'Binary number must be 8 units long'
    binary_num = list(binary_num)
    assert all(x == '1' or x == '0' for x in binary_num), 'Binary number must only contain 0s and 1s'
    powers = [2**7, 2**6, 2**5, 2**4, 2**3, 2**2, 2**1, 2**0]
    combined = list(zip(binary_num, powers))
    total = 0
    for i in combined:
        if i[0] == '1':
            total += i[1]
    return total

def decimal_to_binary(decimal_num, binary_num=["0" for i in range(8)]):
    """
    Convert a decimal number to binary and return the binday number as a string
    :param decimal_num: the decimal number to convert, an integer
    :return: binary number, a string
    """
    assert isinstance(decimal_num, int), 'Decimal number must be an integer'
    assert decimal_num <= 255, 'Decimal number must be less than or equal to 255'
    powers = [2**7, 2**6, 2**5, 2**4, 2**3, 2**2, 2**1, 2**0]
    binary_num_cp = binary_num.copy()
    if decimal_num == 0:
        return ''.join(binary_num_cp)
    for i in range(len(powers)):
        if decimal_num == powers[i]:
            binary_num_cp[i] = '1'
            return ''.join(binary_num_cp)
        elif decimal_num > powers[i]:
            binary_num_cp[i] = '1'
            return decimal_to_binary(decimal_num % powers[i], binary_num_cp)


class TestBinaryConversion(unittest.TestCase):

    def test1_bin2dec(self):
        self.assertEqual(binary_to_decimal('10011010'), 154)

    def test2_bin2dec(self):
        self.assertEqual(binary_to_decimal('00000001'), 1)

    def test3_bin2dec(self):
        self.assertEqual(binary_to_decimal('00000000'), 0)

    def test1_dec2bin(self):
        self.assertEqual(decimal_to_binary(154), '10011010')

    def test2_dec2bin(self):
        self.assertEqual(decimal_to_binary(11), '00001011')

    def test3_dec2bin(self):
        self.assertEqual(decimal_to_binary(1), '00000001')

    def test4_dec2bin(self):
        self.assertEqual(decimal_to_binary(0), '00000000')

    def test5_dec2bin(self):
        self.assertRaises(AssertionError, decimal_to_binary, 256)

    def test6_dec2bin(self):
        self.assertRaises(AssertionError, decimal_to_binary, 5.0)

    def test7_dec2bin(self):
        self.assertRaises(AssertionError, decimal_to_binary, 'blah')


if __name__ == '__main__':
    unittest.main()
