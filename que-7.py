# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 03:40:23 2025

@author: DICT
"""


def count_occurences(lst):
    counts = {}
    
    for item in lst:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1
        return counts
    
my_list = [1, 2, 2, 3, 4, 4, 4, 5]
result = count_occurences(my_list)
print("Element counts:", result)
        
