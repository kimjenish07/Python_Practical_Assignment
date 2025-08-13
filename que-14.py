# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 04:10:02 2025

@author: DICT
"""


List1 = [10, 20, 30, 40]
reversed_list = []

for i in range(len(List1) - 1, -1, -1):
    reversed_list.append(List1[i])

print("Reversed list:", reversed_list)
