"""
======================================================================
                    PYTHONBASIC.PY — COMPLETE BASICS
======================================================================
This file covers ALL major Python fundamentals with:
✔ Key Points
✔ Short Explanation
✔ Detailed Explanation
✔ Code Examples
======================================================================
"""

# -------------------------------------------------------------------
# 1. PRINTING & COMMENTS
# -------------------------------------------------------------------

# Key Points:
# - print() outputs data to the console.
# - Comments use # for single-line, triple quotes for multi-line.

# Short Explanation:
# print() displays text; comments annotate your code.

# Detailed Explanation:
# Python executes everything except comments.
# Comments help explain logic, making code more maintainable.

print("Hello, Python!")  # This prints text


"""
This is a multi-line comment.
It is not executed by Python but useful for documentation.
"""


# -------------------------------------------------------------------
# 2. VARIABLES & DATA TYPES
# -------------------------------------------------------------------

# Key Points:
# - Python variables are dynamically typed.
# - Common data types: int, float, str, bool, list, tuple, dict, set.

# Short Explanation:
# Variables store values; Python infers type automatically.

# Detailed Explanation:
# You don't need to declare variable types.
# A variable can store any type and change type later.

x = 10          # int
pi = 3.14       # float
name = "Alice"  # string
is_active = True  # boolean

print(x, pi, name, is_active)


# -------------------------------------------------------------------
# 3. TYPE CASTING
# -------------------------------------------------------------------

# Key Points:
# - Convert one data type to another using int(), float(), str(), etc.

# Example:
age_str = "25"
age = int(age_str)    # string → int
print(age + 5)


# -------------------------------------------------------------------
# 4. INPUT FROM USER
# -------------------------------------------------------------------

# Key Points:
# - input() reads user input as a string.
# int a = int(input("Enter a number"))

# name = input("Enter your name: ")
# print("Hello,", name)


# -------------------------------------------------------------------
# 5. BASIC OPERATORS
# -------------------------------------------------------------------

# Arithmetic Operators:
a = 10
b = 3
print(a + b, a - b, a * b, a / b, a // b, a % b, a ** b)

# Comparison Operators:
print(a > b, a == b, a != b)

# Logical Operators:
print(True and False, True or False, not True)


# -------------------------------------------------------------------
# 6. STRINGS
# -------------------------------------------------------------------

text = "Python"

print(text.upper())   # PYTHON
print(text.lower())   # python
print(text[0])        # P
print(text[-1])       # n
print(text[0:3])      # Pyt  -> slicing


# -------------------------------------------------------------------
# 7. LISTS (Ordered, Mutable)
# -------------------------------------------------------------------

fruits = ["apple", "banana", "mango"]

print(fruits)
fruits.append("orange")  # add item
print(fruits)
fruits.remove("banana")  # remove item
print(fruits)


# -------------------------------------------------------------------
# 8. TUPLES (Ordered, Immutable)
# -------------------------------------------------------------------

colors = ("red", "green", "blue")
print(colors)


# -------------------------------------------------------------------
# 9. SETS (Unordered, Unique Values)
# -------------------------------------------------------------------

s = {1, 2, 3, 2}
print(s)  # duplicates removed


# -------------------------------------------------------------------
# 10. DICTIONARIES (Key-Value Pairs)
# -------------------------------------------------------------------

student = {
    "name": "John",
    "age": 20,
    "grade": "A"
}

print(student["name"])
student["age"] = 21  # update value
print(student)


# -------------------------------------------------------------------
# 11. CONDITIONAL STATEMENTS
# -------------------------------------------------------------------

num = 15

if num > 10:
    print("Greater than 10")
elif num == 10:
    print("Equal to 10")
else:
    print("Less than 10")


# -------------------------------------------------------------------
# 12. LOOPS
# -------------------------------------------------------------------

# For loop
for i in range(5):
    print(i)

# While loop
count = 0
while count < 3:
    print("Counting:", count)
    count += 1


# -------------------------------------------------------------------
# 13. FUNCTIONS
# -------------------------------------------------------------------

def greet(name):
    """Function to greet a user."""
    return f"Hello, {name}!"

print(greet("Alice"))


# -------------------------------------------------------------------
# 14. LAMBDA FUNCTIONS (Anonymous Functions)
# -------------------------------------------------------------------

square = lambda x: x * x
print(square(5))


# -------------------------------------------------------------------
# 15. EXCEPTION HANDLING
# -------------------------------------------------------------------

try:
    print(10 / 0)
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
finally:
    print("This always runs.")


# -------------------------------------------------------------------
# 16. FILE HANDLING
# -------------------------------------------------------------------

# Writing to file
with open("sample.txt", "w") as f:
    f.write("Hello File!")

# Reading from file
with open("sample.txt", "r") as f:
    print(f.read())


# -------------------------------------------------------------------
# 17. CLASSES & OBJECTS (OOP BASICS)
# -------------------------------------------------------------------

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(f"Name: {self.name}, Age: {self.age}")

p1 = Person("Alice", 25)
p1.show()


# -------------------------------------------------------------------
# 18. MODULES & IMPORTS
# -------------------------------------------------------------------

import math
print(math.sqrt(16))  # 4.0


# -------------------------------------------------------------------
# 19. LIST COMPREHENSIONS
# -------------------------------------------------------------------

squares = [i * i for i in range(1, 6)]
print(squares)


# -------------------------------------------------------------------
# 20. BASIC PACKAGES TO KNOW
# -------------------------------------------------------------------

# - NumPy: numerical computing
# - Pandas: data handling
# - Matplotlib: plotting
# - Requests: web requests
# - Flask/Django: web development

print("PythonBasics Complete!")
