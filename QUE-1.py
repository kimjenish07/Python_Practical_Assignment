# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 03:19:01 2025

@author: DICT
"""


# 1. Product or Sum based on value
def product_or_sum(a, b):
    product = a * b
    if product > 1000:
        return a + b
    else:
        return product

# Example usage:
print("1. Product or Sum Output:")
print(product_or_sum(20, 30))   # Should return 50 (because 600 > 1000 is False)
print(product_or_sum(1000, 30))   # Should return 70 (because 1200 > 1000 is True)
