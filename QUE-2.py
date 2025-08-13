# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 03:19:56 2025

@author: DICT
"""


# 2. Sum of current and previous numbers in range 10
def sum_current_previous():
    print("\n2. Sum of Current and Previous Numbers:")
    previous_num = 0
    for current_num in range(10):
        total = current_num + previous_num
        print(f"Current Number: {current_num}, Previous Number: {previous_num}, Sum: {total}")
        previous_num = current_num

sum_current_previous()