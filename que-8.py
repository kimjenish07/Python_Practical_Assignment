# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 03:46:35 2025

@author: DICT
"""


def slice_and_reverse(lst):
    length = len(lst)
    if length % 3 != 0:
        print("list length is not divisible by 3.")
        return []
    
    chunk_size = length // 3
    chunks = []
    
    for i in range(0, length, chunk_size):
        chunk = lst[i:i+chunk_size]
        chunks.append(chunk[::-1])
        
    return chunks

my_list = [1,2,3,4,5,6,7,8,9]
result = slice_and_reverse(my_list)
print("Reversed chunks: ", result)