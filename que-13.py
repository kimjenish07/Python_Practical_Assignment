# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 04:09:05 2025

@author: DICT
"""


def display_divisible_by_5(lst):
    for num in lst:
        if num > 150:
            break
        if num % 5 == 0:
            print(num)

# Example usage:
numbers = [12, 25, 40, 75, 160, 50, 30]
display_divisible_by_5(numbers)
