# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 03:34:02 2025

@author: DICT
"""


def rearrange_list(lst):
    if len(lst) <= 4:
        print("List too short....")
        return lst
    
    elem = lst.pop(4)
    
    lst.insert(2, elem)
    
    lst.append(elem)
    
    return lst

my_list = [10, 20, 30, 40, 50 ,60, 70]
print("Original list:", my_list)

modified_list = rearrange_list(my_list)
print("Modified list:", modified_list)