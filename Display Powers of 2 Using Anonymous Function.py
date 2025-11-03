# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 23:47:17 2025

@author: Metehan GENCER
"""

#------------------------------------------------------------------
# display the power of 2 using anonymous function 

#terms = 10 

# uncomment code below to take input from the user 
terms = int(input("How many terms? "))

# use anonymous function 
result = list(map(lambda x: 2 ** x, range(terms)))
print("New Code********************")
print("The total terms are: ", terms)
for i in range(terms):
    print("2 raised to power", i, "is", result[i])