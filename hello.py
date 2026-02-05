#python => interpreted lang \\ dynamic lang = set datatype by self
# print('4')
# print('3')
# print(4/0) #run time error
#ctrl+ z = undo code


for i in range(5):
    print(i)

for ch in "python":
    print(ch)

# Use while loop when you DON’T know how many times loop will run.
# Question type:
# Keep running until condition becomes false
i = 1
while i <= 5:
    print(i)
    i += 1

password = ""
while password != "1234":
    password = input("Enter password: ")
# Situation	Use
# Decision making	if-else
# Fixed number of repetitions	for
# Unknown number of repetitions	while

# Real-life analogy
# if–else → If it rains → take umbrella
# for loop → Climb 10 steps
# while loop → Study until exam is over

a = 345
print(a)
print(type(a)) #return data type

A = 345
print(A)

name = "Madhu"
age = 20

name = "Arush"
age = 11

is_adult = True



# print(name)
# print(age)
# print("Hello!")

# name = "Tony Stark"
# age = 51
# print(name)

# name = input("What is your name? ")
# print(name)

# new_age = age + 2
# print(new_age)

# Type conversion
# old_age = input("Enter your age: ")
# new_age = int(old_age) + 5
# print(new_age)

# number = 23
# print(float(number))
# float()
# str()
# bool()
# int()

# first = input("Enter first number: ")
# second = input("Enter second number: ")
# sum1 = first + second
# print(sum1)

# sum2 = int(first) + int(second)
# print(sum2)
# print("The sum is: " + sum2) // error
# print("The sum is: " + str(sum2))

# string
# name = "Tony stark"

# print(name.upper())
# print(name.lower())

# print(name.find('n')) #to find idx
# print(name.find('stark'))
# print(name.find('Stark')) # -1

# print(name.replace("Tony stark", "Ironman"))
# print(name.replace("T", "M"))

# print('T' in name) # True
# print('p' in name) # False

# Operator
# print(7+5)
# print(7/5)
# print(7//5) # // to remove decimal
# print(7%5)
# print(5 ** 3) #125

# res = 2 + 3 * 5
# print(res) # 25

# print(4>5)
# print(4 == 5)
# print(4 > 3)
# print(4 != 3)

# print(3>4 or 5>4)
# print(3>4 and 5>4)
# print(not 3 > 4)
#comments

#if-else
# age = 3
# if age >= 18:
#     print("You are an adult")
#     print("You can vote")
# elif age < 18 and age > 3:
#     print("You arein school")
# else:
#     print("You are a child")
# print("ThankYou")

# calculator
# first = input("Enter 1st number: ")
# operator = input("Enter operator (+, -, *, /, %): ")
# second = input("Enter 2nd number: ")

# first = int(first)
# second = int(second)

# if operator == "+":
#     print(first + second)
# elif operator == "/":
#     print(first / second)
# elif operator == "*":
#     print(first * second)
# elif operator == "%":
#     print(first % second)
# else:
#     print("Invalid Operator")


# Range 
# numbers = range(5) # range(0, 5) 0,1,2,3,4 (5 -> exclude)
# print(numbers)

# # loops
# i = 1
# while i<=5:
#     print(i)
#     i = i+1

# print()

# i = 1
# while i<=5:
#     print(i * "*")
#     i = i+1

# print()
# i = 5
# while i>=0:
#     print(i * "*")
#     i = i-1


# for item in range(10):
#     print(item)

# marks = [97, 95,98,99] #list
# print(marks)
# print(marks[1]) # 95
# print(marks[-1]) # 98

# print(marks[0:2])  #97, 95

# marks.append(99)
# print(marks)
# marks.insert(0, 100)
# print(marks)

# print(99 in marks) #true
# print(len(marks))

# for score in marks:
#     print(score)

# i = 0
# while i<len(marks):
#     print(marks[i])
#     i = i+1

# marks.clear()
# print(marks) #[]

# marks[0] = 87 # Tuples are immutable
# print(marks) # error

# print(marks.count(99))
# print(marks.index(99))

#list[]
#tuples()

# Sets{} // undered //store unique value //index not exist in set
marks = {97, 95,98,99}
print(marks)

#dictinary = key: val
marks = {"english" : 89, "chemistry": 98}
print(marks["chemistry"])
print(marks)

#in-built f^n
#module f^n
# import math
# print(dir(math))

# from math import sqrt
from math import * # select all
print(sqrt(25))


#user define f^ns 
def print_sum(first, second=4):
    print(first+second)

print_sum(5, 7)
print_sum(1)


#OPERATORS
# Arithmetic Operators
a = 10
b = 3
print(a + b)     # +  Addition → 13
print(a - b)     # -  Subtraction → 7
print(a * b)     # *  Multiplication → 30
print(a / b)     # /  Division → 3.333...
print(a // b)    # // Floor division → 3
print(a % b)     # %  Modulus → 1
print(a ** b)    # ** Power → 1000

# Comparison Operators
print(a == b)    # == Equal → False
print(a != b)    # != Not equal → True
print(a > b)     # >  Greater than → True
print(a < b)     # <  Less than → False
print(a >= b)    # >= Greater or equal → True
print(a <= b)    # <= Less or equal → False

# Logical Operators
x = True
y = False
print(x and y)   # and → False
print(x or y)    # or  → True
print(not x)     # not → False

# Assignment Operators
c = 5
c += 2           # +=
print(c)         # 7
c -= 1           # -=
print(c)         # 6
c *= 2           # *=
print(c)         # 12
c /= 3           # /=
print(c)         # 4.0

# Bitwise Operators
p = 5   # 101
q = 3   # 011
print(p & q)     # & AND → 1
print(p | q)     # | OR  → 7
print(p ^ q)     # ^ XOR → 6
print(~p)        # ~ NOT → -6
print(p << 1)    # << Left shift → 10
print(p >> 1)    # >> Right shift → 2

# Membership Operators
nums = [1, 2, 3]
print(2 in nums)        # in → True
print(5 not in nums)    # not in → True

# Identity Operators
m = 10
n = 10
print(m is n)           # is → True
print(m is not n)       # is not → False


# 1️⃣ print(~p) → Bitwise NOT
# Step 1: Binary of 5
# 5 = 00000101
# Step 2: Flip all bits (NOT ~)
# ~5 = 11111010
# Step 3: Why result is -6?
# Python uses 2’s complement for negative numbers.

# 👉 Rule to remember:
# ~x = -(x + 1)
# So:
# ~5 = -(5 + 1) = -6

# ✅ Output
# print(~p)
# -6

# 2️⃣ print(p << 1) → Left Shift

# Left shift means:
# 👉 Shift bits to the left
# 👉 Add 0 on the right
# 👉 Multiply by 2

# Binary:
# 5  = 00000101
# <<1 = 00001010

# Decimal:
# 00001010 = 10

# Math shortcut:
# p << 1 = p × 2 = 5 × 2 = 10

# ✅ Output
# print(p << 1)

# 10

# 3️⃣ print(p >> 1) → Right Shift

# Right shift means:
# 👉 Shift bits to the right
# 👉 Remove last bit
# 👉 Divide by 2

# Binary:
# 5  = 00000101
# >>1 = 00000010

# Decimal:
# 00000010 = 2

# Math shortcut:
# p >> 1 = p ÷ 2 = 5 ÷ 2 = 2


# (integer division)

# ✅ Output
# print(p >> 1)
# 2