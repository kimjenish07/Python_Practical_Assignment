# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 03:20:29 2025

@author: DICT
"""


# 3. Display characters at even index
def chars_at_even_index(s):
    print("\n3. Characters at Even Index:")
    for i in range(0, len(s), 2):
        print(s[i], end=' ')
    print()

# Example usage:
chars_at_even_index("Anneyong Haseyo!!")
