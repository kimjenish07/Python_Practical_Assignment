# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 03:22:14 2025

@author: DICT
"""


def first_last_same(numbers):
    if len(numbers)<1:
        return False
    return numbers[0] == numbers[-1]

print("Check if sirst and last number are the same:")
print(first_last_same([10, 20, 30, 40]))
print(first_last_same([1, 2, 1]))
print(first_last_same([]))