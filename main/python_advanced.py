"""
==============================================================================
                           PYTHON_ADVANCED.PY
==============================================================================
An advanced-level Python reference file covering:
✔ OOP (encapsulation, inheritance, polymorphism)
✔ Decorators (ufnction & class)
✔ Generators & Iterators
✔ Context Managers
✔ Abstract Classes (ABC)
✔ Type Hints
✔ Comprehensions
✔ Functional Programming (map, filter, reduce)
✔ Exception hierarchy & custom errors
✔ Regex
✔ Async/Await
✔ JSON, File IO
✔ Modules & Packages
✔ OS operations
✔ Pythonic idioms
============================================================================== 
"""

# =============================================================================
# 1. TYPE HINTS (typing module)
# =============================================================================

from typing import List, Dict, Tuple, Optional, Union, Callable, Iterable, Generator

def add(a: int, b: int) -> int:
    return a + b

def greet(name: Optional[str] = None) -> str:
    return f"Hello, {name or 'Guest'}"

print(add(5, 3))
print(greet())


# =============================================================================
# 2. DECORATORS
# =============================================================================

# FUNCTION DECORATOR
def debug(func):
    """Print function call details."""
    def wrapper(*args, **kwargs):
        print(f"[DEBUG] Calling {func.__name__} with", args, kwargs)
        result = func(*args, **kwargs)
        print(f"[DEBUG] {func.__name__} returned {result}")
        return result
    return wrapper

@debug
def multiply(x, y):
    return x * y

multiply(4, 6)


# CLASS DECORATOR
def enforce_positive(cls):
    """Ensures all numeric attributes are positive."""
    orig_init = cls.__init__
    def new_init(self, *args, **kwargs):
        orig_init(self, *args, **kwargs)
        for k, v in vars(self).items():
            if isinstance(v, (int, float)) and v < 0:
                raise ValueError(f"{k} must be positive")
    cls.__init__ = new_init
    return cls

@enforce_positive
class Account:
    def __init__(self, balance):
        self.balance = balance

acc = Account(100)


# =============================================================================
# 3. GENERATORS & ITERATORS
# =============================================================================

def countdown(n: int) -> Generator[int, None, None]:
    while n > 0:
        yield n
        n -= 1

for i in countdown(5):
    print("Countdown:", i)


# Custom Iterator
class Squares:
    def __init__(self, limit):
        self.limit = limit
        self.num = 0

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.num < self.limit:
            self.num += 1
            return self.num ** 2
        raise StopIteration

for s in Squares(5):
    print("Square:", s)


# =============================================================================
# 4. CONTEXT MANAGERS
# =============================================================================

class CustomFile:
    """Context manager for file operations."""
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        self.f = open(self.filename, "w")
        return self.f

    def __exit__(self, exc_type, exc, tb):
        print("Closing File...")
        self.f.close()

with CustomFile("advanced_file.txt") as f:
    f.write("Hello from Custom Context Manager!")


# =============================================================================
# 5. OOP — ENCAPSULATION, INHERITANCE, POLYMORPHISM
# =============================================================================

class Animal:
    def speak(self):
        raise NotImplementedError()

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

animals = [Dog(), Cat()]
for a in animals:
    print(a.speak())  # polymorphism!


# =============================================================================
# 6. ABSTRACT CLASSES (ABC)
# =============================================================================

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return 3.14159 * self.r**2

print("Circle area:", Circle(5).area())


# =============================================================================
# 7. LIST / SET / DICT COMPREHENSIONS
# =============================================================================

nums = [i for i in range(10)]
squares = {x: x*x for x in range(5)}
unique_mod2 = {x % 2 for x in range(10)}

print(nums, squares, unique_mod2)


# =============================================================================
# 8. FUNCTIONAL PROGRAMMING — map, filter, reduce
# =============================================================================

from functools import reduce

nums = [1, 2, 3, 4]

mapped = list(map(lambda x: x*2, nums))
filtered = list(filter(lambda x: x % 2 == 0, nums))
summed = reduce(lambda a, b: a + b, nums)

print(mapped, filtered, summed)


# =============================================================================
# 9. ADVANCED EXCEPTION HANDLING
# =============================================================================

class CustomError(Exception):
    pass

try:
    raise CustomError("Something went wrong!")
except CustomError as e:
    print("Handled:", e)
finally:
    print("Finished error block")


# =============================================================================
# 10. REGEX (re module)
# =============================================================================

import re

text = "Email me at example@test.com"
pattern = r"\b[\w.+-]+@[\w-]+\.\w+\b"

match = re.search(pattern, text)
print("Email found:", match.group())


# =============================================================================
# 11. ASYNC / AWAIT (asyncio)
# =============================================================================

import asyncio

async def download_data():
    print("Downloading...")
    await asyncio.sleep(1)
    print("Download finished!")
    
asyncio.run(download_data())


# =============================================================================
# 12. JSON, FILE HANDLING
# =============================================================================

import json

user = {"name": "Alice", "age": 25}

with open("user.json", "w") as f:
    json.dump(user, f, indent=4)

with open("user.json") as f:
    print("Loaded JSON:", json.load(f))


# =============================================================================
# 13. OS OPERATIONS
# =============================================================================

import os

print("Current Directory:", os.getcwd())
print("Files:", os.listdir("."))


# =============================================================================
# 14. PYTHONIC IDIOMS
# =============================================================================

# swapping variables
a, b = 10, 20
a, b = b, a  

# conditional expression
status = "adult" if a > 18 else "minor"

# unpacking
nums = [1, 2, 3]
x, y, z = nums

print(a, b, status, x, y, z)


# =============================================================================
# END
# =============================================================================

print("\nAll advanced features demonstrated successfully!")
