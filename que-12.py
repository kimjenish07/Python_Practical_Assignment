# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 04:03:37 2025

@author: DICT
"""


def sum_upto_n(n):
    if n < 1:
        return 0
    return n * (n + 1) // 2
               
num = 10
print(f"Sum of numbers from 1 to {num} is:", sum_upto_n(num))