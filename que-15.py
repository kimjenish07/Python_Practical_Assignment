# -*- coding: utf-8 -*-
"""
Created on Thu Aug 14 04:10:20 2025

@author: DICT
"""

def is_prime(num):
    if num <= 1:
        return False
    if num <= 3:
        return True
    if num % 2 == 0 or num % 3 == 0:
        return False
    i = 5
    while i * i <= num:
        if num % i == 0 or num % (i + 2) == 0:
            return False
        i += 6
    return True

def primes_in_range(start, end):
    for number in range(start, end + 1):
        if is_prime(number):
            print(number, end=' ')
    print()

# Example usage:
start_range = 10
end_range = 50
print(f"Prime numbers between {start_range} and {end_range}:")
primes_in_range(start_range, end_range)

