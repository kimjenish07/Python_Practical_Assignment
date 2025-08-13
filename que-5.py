# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 03:27:54 2025

@author: DICT
"""


def create_third_list(list1, list2):
    
    odd_from_list1 = [list1[i] for i in range(1, len(list1), 2)]
    even_from_list2 = [list2[i] for i in range(0, len(list2), 2)]
    
    third_list = odd_from_list1 + even_from_list2
    return third_list

list1 = [10, 20, 30, 40 ,50, 60]
list2 = [7, 14, 21, 28, 35, 42]

result = create_third_list(list1, list2)
print("Third list:", result)