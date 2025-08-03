# #Task 1
# # find the factorial
n = int(input("Enter a number: "))


def factorial(n):
    if n<2:
        return 1
    else:
     return n*factorial(n-1)
res= factorial(n)
print("Factorial of ",n," is: ",res)

#Task 2
#Task 2: Using the Math Module for Calculations

import math
from math import *
n=int (input("Enter a Number: "))
print("Square Root: ",math.sqrt(n))
print("Logarithm: ",math.log(n))
print("Sine: ",math.sin(n))


