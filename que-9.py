# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 03:55:32 2025

@author: DICT
"""


def count_occurences(lst):
    counts = {}
    
    for item in lst:
        counts[item] = counts.get(item, 0) + 1
    return counts

my_list = [1,2,3,4,4,4,5]
result = count_occurences(my_list)
print("Element counts:", result)