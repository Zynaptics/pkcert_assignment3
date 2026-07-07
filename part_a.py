# ============================================
# PART A - PYTHON FUNDAMENTALS
# ============================================

# --------------------------------------------
# 1. Python Data Types
# --------------------------------------------
print("---- 1. Data Types ----")

integer_num = 25                  # int: whole numbers, e.g. counting items
float_num = 3.14                  # float: numbers with decimals, e.g. prices, measurements
string_val = "PKCERT Internship"  # str: text data
boolean_val = True                # bool: True/False, used in conditions
list_val = [1, 2, 3, 4]            # list: ordered, changeable collection
tuple_val = (10, 20, 30)          # tuple: ordered, unchangeable collection
dict_val = {"name": "Ali", "age": 21}  # dict: key-value pairs
set_val = {1, 2, 2, 3}            # set: unordered collection of unique items

print("Integer:", integer_num, type(integer_num))
print("Float:", float_num, type(float_num))
print("String:", string_val, type(string_val))
print("Boolean:", boolean_val, type(boolean_val))
print("List:", list_val, type(list_val))
print("Tuple:", tuple_val, type(tuple_val))
print("Dictionary:", dict_val, type(dict_val))
print("Set:", set_val, type(set_val))

print("""
Uses:
- int/float are used for calculations (math, statistics, counters).
- str is used for storing and processing text (names, messages).
- bool is used in conditions and control flow (if/else checks).
- list is used when we need an ordered, editable collection (e.g. shopping list).
- tuple is used when data should not change (e.g. fixed coordinates).
- dict is used to store related data as key-value pairs (e.g. a student record).
- set is used to store unique items and remove duplicates automatically.
""")


# --------------------------------------------
# 2. User-defined functions with parameters and return values
# --------------------------------------------
print("---- 2. Functions ----")

def add_numbers(a, b):
    """Returns the sum of two numbers."""
    return a + b

def is_even(number):
    """Returns True if number is even, else False."""
    return number % 2 == 0

def greet(name="Student"):
    """Returns a greeting message. Has a default parameter."""
    return f"Hello, {name}! Welcome to PKCERT."

print("Sum of 5 and 7:", add_numbers(5, 7))
print("Is 10 even?", is_even(10))
print("Is 7 even?", is_even(7))
print(greet())
print(greet("Ayesha"))


# --------------------------------------------
# 3. List and Dictionary Comprehensions
# --------------------------------------------
print("---- 3. Comprehensions ----")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# List comprehension: squares of even numbers
even_squares = [n**2 for n in numbers if n % 2 == 0]
print("Squares of even numbers:", even_squares)

# List comprehension: convert list of words to uppercase
words = ["python", "ai", "machine", "learning"]
upper_words = [w.upper() for w in words]
print("Uppercase words:", upper_words)

# Dictionary comprehension: number -> its square
squares_dict = {n: n**2 for n in numbers if n <= 5}
print("Number-square dictionary:", squares_dict)

print("""
Benefits of comprehensions:
- Shorter and more readable than writing a for-loop with .append().
- Faster in execution because they are optimized internally by Python.
- Combine looping, filtering, and transformation in a single line.
""")


# --------------------------------------------
# 4. OOP: Classes, Objects, Constructors, Inheritance
# --------------------------------------------
print("---- 4. OOP ----")

class Person:
    def __init__(self, name, age):   # constructor
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")


class Student(Person):   # Student inherits from Person
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)   # call parent constructor
        self.student_id = student_id
        self.course = course

    def display_info(self):   # method overriding
        super().display_info()
        print(f"Student ID: {self.student_id}, Course: {self.course}")


# Creating objects
person1 = Person("Bilal", 30)
student1 = Student("Sara", 21, "PK-2025-101", "AI & Software Development")

person1.display_info()
print("-")
student1.display_info()
