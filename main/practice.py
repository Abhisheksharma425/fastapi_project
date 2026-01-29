
# Online Python - IDE, Editor, Compiler, Interpreter

# def sum(a, b):
#     return (a + b)

# a = int(input('Enter 1st number: '))
# b = int(input('Enter 2nd number: '))

# print(f'Sum of {a} and {b} is {sum(a, b)}')


     
###############################

# Given two integer numbers, write a Python program to return their product only if the product is 
# equal to or lower than 1000. Otherwise, return their sum.

def addition( a,  b):
    return a + b

def multiplication( a,  b):
    return a * b 

a = int(input("N1:"))
b = int(input("N2:"))

res = multiplication(a,b)
res_add = addition(a,b)

# if res <= 1000:
#      print(f"{res}")
# else:
#      print(f"{res_add}")
     
     
     
###############################

#Write Python code to iterate through the first 10 numbers and, in each 
#iteration, print the sum of the current and previous number.

previous = 0
num = 10

# len(num) -- to find out the length of array or list

for i in range(num + 1): # Colon was missing
    sum_val = previous + i
    print(f"Sum of current no {i} and previous No {previous} is: {sum_val}")
    previous = i # update previous for next iteration

###############################

# Exercise 3: Print characters present at an even index number

# Orginal String is  rajatchauhan
# Printing only even index chars
# rjthua


text = 'rajatchauhan'

# for i in input:
#     if (i//2 == 0):
#         print(input[i])

for i in range(len(text)):   # loop over indices
    if i % 2 == 0:           # check if index is even
        print(text[i])
        
text = 'rajatchauhan'
print(text[::2])   # step of 2

###############################  ---- By Rajat Self 

# Exercise 4: Remove first n characters from a string

# print("Removing characters from a string")
# print(remove_chars("pynative", 4)) 
# output 'tive' first four characters are removed


input = "pynative"
print(input[4::])

###############################   ---- By Rajat Self 
# Exercise 5: Check if the first and last numbers of a list are the same

# numbers_x = [10, 20, 30, 40, 10]
# output True

# numbers_y = [75, 65, 35, 75, 30]
# Output False


list_ = [75, 65, 35, 75, 30]

first = list_[0]
lst = list_[len(list_) - 1]

if first == lst:
    print("True")
else:
    print("False")


# ✅ Top 20 Python Coding Questions (Only Questions)

# Write a Python program to reverse a string without using slicing.

input1 = "string"
reversedStr = ""
print(len(input1))

for i in range(len(input1)):
    len(input1[i])



# How do you find the second largest element in a list without using built-in functions?

# Write code to remove duplicates from a list while maintaining order.

# How do you check if two strings are anagrams of each other?

# Write a function to check if a number is prime.

# Given numbers from 1 to n with one missing, write code to find the missing number.

# Write a program to count the frequency of each word in a string.

# Write a function to flatten a nested list without using libraries.

# Write Python code to print the FizzBuzz pattern from 1 to 100.

# How do you find the first non-repeating character in a string?

# Write code to implement a Singleton design pattern in Python.

# Write a decorator that logs the execution time of a function.

# Write a function to reverse words in a sentence.

# How do you merge two dictionaries in Python without using update()?

# Write a program to find the longest common prefix among a list of strings.

# Write a function to perform binary search on a sorted list.

# Write Python code to count vowels in a string.

# How do you check if a string is a palindrome ignoring spaces and punctuation?

# Write code to rotate an array/list by k positions.

# Convert a list of lists into a dictionary (e.g., [[“a”,1],[“b”,2]] → {“a”:1,“b”:2}).