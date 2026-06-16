# ==========================
# BASIC ARITHMETIC
# ==========================

print("Arithmetic")
print(5 + 3)
print(2.5 + 6)
print(0 - 3.6)
print(5 / 8)
print(4 * 8)
print(5 // 2)
print(5 / 2)
print(9 ** (1/2))
print(2 + 5 * 2)
print()

# ==========================
# LARGE POWERS
# ==========================

print("Powers")
print(2 ** 10)
print(2 ** 100)
print()

# ==========================
# MATH MODULE
# ==========================

import math

print("Math Functions")
print(math.sqrt(20))
print(math.factorial(5))
print(math.gcd(48, 18))
print(math.pi)
print(math.sin(math.pi / 2))
print(math.log(16, 4))
print()

# ==========================
# IF ELSE
# ==========================

num = 28

if num % 4 == 0:
    print("Divisible by 4")
else:
    print("Not divisible by 4")

num = 37

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

print()

# ==========================
# SQUARE
# ==========================

side = 8

area = side * side
perimeter = side * 4

print("Square")
print("Area =", area)
print("Perimeter =", perimeter)
print()

# ==========================
# TRIANGLE
# ==========================

base = 12
height = 9

area = 0.5 * base * height

print("Triangle")
print("Area =", area)
print()

# ==========================
# CIRCLE
# ==========================

r = 7

area = math.pi * r**2
circumference = 2 * math.pi * r

print("Circle")
print("Area =", area)
print("Circumference =", circumference)
print()

# ==========================
# COMPLEX NUMBERS
# ==========================

import cmath

z1 = 3 + 4j
z2 = 5 + 2j

print("Complex Numbers")
print(z1 + z2)
print(z1.real)
print(z1.imag)
print(cmath.sqrt(-1))
print(cmath.exp(1j * cmath.pi))
print()

# ==========================
# DECIMAL
# ==========================

from decimal import Decimal
import decimal

decimal.getcontext().prec = 50

print("Decimal")
print(Decimal("0.1") + Decimal("0.2"))
print(Decimal("1") / Decimal("7"))
print()

# ==========================
# FRACTIONS
# ==========================

from fractions import Fraction

print("Fractions")
print(Fraction(2, 3) + Fraction(1, 4))
print(Fraction("0.125"))
print()

# ==========================
# NUMPY
# ==========================

import numpy as np

arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

print("NumPy Arrays")
print(arr1 + arr2)
print(arr1 * arr2)
print(np.sqrt(arr1))

angles = np.array([0, np.pi/2, np.pi])

print(np.sin(angles))

n = np.array([1, 2, 3, 4, 5])

print("Mean =", n.mean())

b = np.array([6, 7, 8, 9, 10])

print(n * b)
print()

# ==========================
# STRINGS
# ==========================

name = "John"
name = "Peter"

print("Strings")
print(name)

s = "Python"

print(s[0])
print(s[1])
print(s[1:3])
print(s[1:4])
print(len(s))
print()

# ==========================
# RANGE
# ==========================

print("Range")
print(list(range(10)))
print(list(range(3, 15, 2)))
print()

# ==========================
# LISTS
# ==========================

l1 = list(range(1000))

print("Lists")
print(len(l1))
print(len(l1) - 1)
print(l1[999])
print()

# ==========================
# VARIABLES
# ==========================

a = 3
b = 4
c = 5

print("Variables")
print(a, b, c)
print()

print("Program Completed Successfully!")
