EX 1 a.swap
num1 = eval(input("Enter First Number: "))
num2 = eval(input("Enter Second Number: "))

print("Before Swapping:")
print("num1 =", num1)
print("num2 =", num2)

temp = num1
num1 = num2
num2 = temp

print("After Swapping:")
print("num1 =", num1)
print("num2 =", num2)

=======================
EX 1 b.Circulate
n = int(input("Enter n: "))

list1 = []

for i in range(n):
    list1.append(int(input("Enter value: ")))

for i in range(n):
    x = list1.pop(0)
    list1.append(x)
    print(list1)

====================================================
EX 1 c.distance
import math

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))

x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

d = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

print("Distance =", d)
====================================================
2.a oddoreven
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")
===================
2.b largest3
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Greatest =", a)

elif b >= a and b >= c:
    print("Greatest =", b)

else:
    print("Greatest =", c)
=========================================
2.c leap year
year = int(input("Enter year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not a Leap Year")
==================
2.d. Using a for loop, write a program that prints the decimal equivalents of 1/2, 1/3, 1/4 ,....... 1/10 

for i in range(2, 11):
    print("1/", i, "=", 1/i)
================
2.e.Reverse
s = input("Enter a string: ")

print("Reversed string:", s[::-1])

—---
num = input("Enter a string: ")
reverse = ""
for i in num:
    reverse = i + reverse
print("Reverse =", reverse)

====================
3a.linear search 
list1 = [10, 20, 30, 40]

key = int(input("Enter value to search: "))

for i in range(len(list1)):
    if list1[i] == key:
        print("Found at position", i + 1)
        break
else:
    print("Not Found")
========
3b.binary search 

list1 = [10, 20, 30, 40, 50]

key = int(input("Enter value: "))

low = 0
high = 4

while low <= high:

    mid = (low + high) // 2

    if list1[mid] == key:
        print("Found")
        break

    elif key < list1[mid]:
        high = mid - 1

    else:
        low = mid + 1

else:
    print("Not Found")
=================
4a. selection SORT
a = [64, 25, 12, 22, 11]

for i in range(len(a)):

    small = i

    for j in range(i + 1, len(a)):

        if a[j] < a[small]:
            small = j

    a[i], a[small] = a[small], a[i]k8
print(a)
================
4b. INSERTION SORT
a = [5, 2, 4, 1, 3]

for i in range(1, len(a)):

    key = a[i]
    j = i - 1

    while j >= 0 and key < a[j]:
        a[j + 1] = a[j]
        j = j - 1

    a[j + 1] = key

print(a)
=============================
5b. mergersort
def merge_sort(a):

    if len(a) > 1:

        mid = len(a) // 2

        left = merge_sort(a[:mid])
        right = merge_sort(a[mid:])

        return sorted(left + right)

    return a


a = [5, 2, 4, 1, 3]

print(merge_sort(a))
=============================
5b. Quick sort 
def quick_sort(a):

    if len(a) <= 1:
        return a

    pivot = a[0]

    left = [x for x in a[1:] if x < pivot]
    right = [x for x in a[1:] if x >= pivot]

    return quick_sort(left) + [pivot] + quick_sort(right)


a = [5, 2, 4, 1, 3]

print(quick_sort(a))
================================
6b AIM: Implementing applications using list
title = []
author = []
price = []

while True:
    print("\n1.Add 2.Search 3.Display 4.Exit")
    ch = int(input("Enter Choice: "))

    if ch == 1:
        title.append(input("Book Name: "))
        author.append(input("Author: "))
        price.append(input("Price: "))

    elif ch == 2:
        name = input("Enter Book Name: ")
        if name in title:
            i = title.index(name)
            print(title[i], author[i], price[i])
        else:
            print("Not Found")

    elif ch == 3:
        for i in range(len(title)):
            print(title[i], author[i], price[i])

    elif ch == 4:
        break
====================================
6b AIM: Implementing applications using Tuple 
book = ("FULL STACK", "CLOUD COMPUTING",
        "PYTHON PROGRAMMING", "MOBILE APPLICATION",
        "OPERATION RESEARCH", "PYTHON PROGRAMMING")

book2 = ("E LEARNING", "BDA")

print("Type :", type(book))
print("Books :", book)

# Indexing
print("First Book :", book[0])
print("Second Book :", book[1])

# Slicing
print("Slice :", book[:4])

# Concatenation
print("Joined Tuple :", book + book2)

# Length
print("Length of book :", len(book))
print("Length of book2 :", len(book2))

# Membership
print("HARRY POTTER" in book)

# Count
print("PYTHON PROGRAMMING Count :", 
      book.count("PYTHON PROGRAMMING"))

print("FULL STACK Count :", 
      book.count("FULL STACK"))
======================================
7a.Implementing applications using sets 
s1 = {"a", "b", "c"}
s2 = {1, 2, 3}

print(s1)
print(s2)

print("a" in s1)
print(len(s1))

s1.add("d")
print(s1)

s1.remove("b")
print(s1)

a = {1, 2, 3}
b = {2, 3, 4}

print(a == b)
print(a != b)

print(a <= b)
print(a >= b)

print(a | b)   # Union
print(a & b)   # Intersection
print(a ^ b)   # Symmetric Difference
print(a - b)   # Difference
=======================================
7b. Implementing applications using dictionaries 
# Create Dictionary
d = {"brand":"Ford","model":"Mustang","year":1964}
print(d)

# clear()
d.clear()
print(d)

# copy()
d = {"brand":"Ford","model":"Mustang","year":1964}
print(d.copy())

# fromkeys()
print(dict.fromkeys(("key1","key2","key3"), 0))

# get()
print(d.get("model"))

# items()
print(d.items())

# keys()
print(d.keys())

# pop()
d.pop("model")
print(d)

# popitem()
d = {"brand":"Ford","model":"Mustang","year":1964}
d.popitem()
print(d)

# setdefault()
d = {"brand":"Ford","model":"Mustang","year":1964}
print(d.setdefault("model","Bronco"))

# update()
d.update({"color":"White"})
print(d)

# values()
print(d.values())

==================================================
8.Implementing programs using function 
# Factorial
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

# Swap
def swap(a, b):
    return b, a

# Area
def area(shape):
    if shape == "square":
        s = int(input("Enter Side: "))
        print("Area =", s*s)

    elif shape == "rectangle":
        l = int(input("Enter Length: "))
        b = int(input("Enter Breadth: "))
        print("Area =", l*b)

    elif shape == "circle":
        r = int(input("Enter Radius: "))
        print("Area =", 3.14*r*r)

# Maximum
def max_num(lst):
    m = lst[0]
    for i in lst:
        if i > m:
            m = i
    return m

# Main Program
n = int(input("Enter Number: "))
print("Factorial =", factorial(n))

shape = input("Enter Shape: ")
area(shape)

a = input("Enter a: ")
b = input("Enter b: ")

print("Before Swap:", a, b)

a, b = swap(a, b)

print("After Swap:", a, b)

lst = [10, 65, 32, 78, 90]

print("Maximum =", max_num(lst))
—--

# Factorial
def fact(n):
    if n == 0:
        return 1
    return n * fact(n-1)

# Swap
def swap(a, b):
    return b, a

# Area of Circle
def area(r):
    return 3.14 * r * r

# Maximum
def maximum(lst):
    return max(lst)

print("Factorial =", fact(5))

a, b = swap(10, 20)
print("After Swap:", a, b)

print("Area =", area(5))

print("Maximum =", maximum([10, 65, 32, 78, 90]))

==================================
9.a STRING BUILT IN FUNCTION 
# Reverse
txt = "PYTHON"
print(txt[::-1])

# Palindrome
s = "malayalam"
print(s == s[::-1])

# Count
str1 = "python programming"
print(str1.count('p'))

# Replace
string = "Dhoni Sachin Kohli"
print(string.replace("Sachin", "Dhoni"))

=====================================
9.b STRING USER DEFINED FUNCTIONS 
def fact(n):
    if n <= 1:
        return 1
    return n * fact(n-1)

n = int(input("Enter Number: "))

if n < 0:
    print("No factorial")
else:
    print("Factorial =", fact(n))

=================================



10 a. COPY FROM ONE FILE TO ANOTHER 


f1 = open("sam.txt", "r")
f2 = open("tam.txt", "w")

f2.write(f1.read())

f1.close()
f2.close()

print("File Copied Successfully!")

=======================================
1 0 b. WORD COUNT
file = open("data.txt", "r")

data = file.read()

words = data.split()

print("Number of words in text file:", len(words))

file.close()

====================================
EX 10 longest word
f = open("name.txt", "r")
words = f.read().split()

longest = words[0]

for w in words:
    if len(w) > len(longest):
        longest = w

print(longest)
f.close()
----------
f = open("name.txt")
print(max(f.read().split(), key=len))
f.close()

======================================
EX 11 valueerror
try:
    x = int(input("Enter Number: "))

    if x > 100:
        raise ValueError

except ValueError:
    print("Out of Range")

else:
    print("Within Range")
======================================
EX 11 zerodivisionerror
try:
    x = int(input("Enter x: "))
    y = int(input("Enter y: "))

    print("Division =", x / y)

except ZeroDivisionError:
    print("Division by 0 not allowed")

finally:
    print("Finally Block")

print("Program End")
======================================

