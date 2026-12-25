# =============================================================================
#                              PYTHON MASTERY
# =============================================================================
#                 PART 1 OF 8 — EVERYDAY PYTHON FUNDAMENTALS
# =============================================================================
#
# Python 3.14 | Learn by example
#
# No previous programming experience required.
#
# Read the examples individually, from top to bottom.
#
# => indicates the resulting value of an expression.
#
# Examples that intentionally produce errors are commented out.
# Interactive examples are also commented out.
#
# Examples occasionally reuse variable and function names to demonstrate
# different approaches.
#
# The course introduces concepts progressively. Many subjects introduced
# here will return in considerably greater depth in subsequent parts.
#
# =============================================================================
# THE EIGHT-PART CURRICULUM
# =============================================================================
#
# PART 1 — Everyday Python fundamentals
# PART 2 — Working effectively with data and functions
# PART 3 — Practical Python programming
# PART 4 — Building maintainable applications
# PART 5 — Advanced functions, iteration and reusable code
# PART 6 — Algorithms, specialized data and performance
# PART 7 — Concurrency, packaging and professional development
# PART 8 — Python internals and advanced language features
#
# =============================================================================
# PART 1 — CONTENTS
# =============================================================================
#
# 01. How a Python program works
# 02. Running Python 3.14
# 03. Expressions, statements and output
# 04. Variables and assignment
# 05. Objects, values and types
# 06. Integers, floating-point numbers and conversions
# 07. Arithmetic and updating numbers
# 08. Writing and combining text
# 09. Indexing and slicing
# 10. Cleaning, searching and splitting text
# 11. F-strings and formatted results
# 12. Booleans, None, comparisons and truthiness
# 13. Logical operators, short-circuiting and identity
# 14. Decisions with if, elif and else
# 15. Reading, cleaning and validating input
# 16. Lists and changing data in place
# 17. Tuples, packing and unpacking
# 18. Dictionaries and records
# 19. Sets, uniqueness and membership
# 20. Choosing a collection
# 21. Repeating work with for, range and while
# 22. Nested loops, break, continue and pass
# 23. Numbering and pairing items
# 24. Counting, totaling and checking groups of values
# 25. Building lists with comprehensions
# 26. Lists of dictionaries and nested data
# 27. Defining functions and returning values
# 28. Arguments, local names and early returns
# 29. Functions, methods and attributes
# 30. Importing standard-library modules
# 31. Reading errors and tracebacks
# 32. Handling expected failures with try and except
# 33. Reading and writing text files
# 34. Saving and loading data with JSON
# 35. Checking results and debugging a program
# 36. Putting the pieces together
#
# =============================================================================


# =============================================================================
# 1. HOW A PYTHON PROGRAM WORKS
# =============================================================================

# Programming is the process of describing instructions that a computer
# can execute.
#
# Python is a programming language that provides a way to express those
# instructions.
#
# A Python program can be as simple as one line.

print("Hello, world!")

# Hello, world!


# A program can also perform calculations.

print(10 + 5)

# 15


# Suppose an observatory sells adult tickets for $12.50 each.
# A visitor purchases two tickets.

print(2 * 12.50)

# 25.0


# There are three pieces of information in this calculation.
#
# 2       Number of tickets
# *       Multiplication
# 12.50   Price per ticket
#
# Python evaluates the calculation and passes its result to print().


# -----------------------------------------------------------------------------
# 1.1 Input, processing and output
# -----------------------------------------------------------------------------

# A typical program receives some information, performs operations
# on that information and produces a result.
#
# Input       Two tickets costing $12.50 each
# Processing  Multiply the quantity by the price
# Output      $25.00

print(2 * 1250)

# 2500

# Here we represent the price using integer cents.
#
# 1250 cents = $12.50
# 2500 cents = $25.00
#
# Integer cents allow us to perform exact calculations for prices
# expressed in whole cents.


# -----------------------------------------------------------------------------
# 1.2 Source code and the Python interpreter
# -----------------------------------------------------------------------------

# Source code is the text containing the instructions we write.
#
# The Python interpreter is the program responsible for executing
# Python source code.
#
# Python normally executes instructions from top to bottom.

print("Starting")
print("Processing")
print("Finished")

# Starting
# Processing
# Finished


# Changing the order changes the result.

print("Finished")
print("Processing")
print("Starting")

# Finished
# Processing
# Starting


# -----------------------------------------------------------------------------
# 1.3 Interactive execution
# -----------------------------------------------------------------------------

# The interactive Python interpreter allows you to enter instructions
# individually and immediately inspect their results.
#
# This is commonly called the REPL.
#
# REPL means Read, Evaluate, Print, Loop.
#
# An interactive Python session might look like this.
#
# >>> 2 + 3
# 5
#
# >>> 10 * 5
# 50
#
# >>> "Python"
# 'Python'
#
# The >>> symbols are displayed by the interpreter.


# -----------------------------------------------------------------------------
# 1.4 Python scripts
# -----------------------------------------------------------------------------

# A Python script is a text file containing Python source code.
#
# Python files generally use the .py extension.
#
# Examples of filenames
#
# hello.py
# calculator.py
# sales_report.py
# application.py


# An interactive interpreter normally displays expression results.

2 + 3                       # => 5


# When executing a script, the following expression produces a value
# without displaying it.

2 + 3


# Use print() to display the result.

print(2 + 3)                # 5


# =============================================================================
# 2. RUNNING PYTHON 3.14
# =============================================================================

# Python can be downloaded from the official Python website.
#
# https://www.python.org/downloads/
#
# The examples in this course target Python 3.14.
#
# Some features introduced in later sections require Python 3.14.


# -----------------------------------------------------------------------------
# 2.1 Checking the installed Python version
# -----------------------------------------------------------------------------

# These are terminal commands.
#
# macOS and Linux
#
# python3 --version
# python3.14 --version
#
# Windows
#
# py --version
# py -3.14 --version
#
# Example output
#
# Python 3.14.10


# -----------------------------------------------------------------------------
# 2.2 Starting the interactive interpreter
# -----------------------------------------------------------------------------

# macOS and Linux
#
# python3.14
#
# Windows
#
# py -3.14


# To leave the interactive interpreter
#
# exit()


# -----------------------------------------------------------------------------
# 2.3 Running a Python file
# -----------------------------------------------------------------------------

# Suppose the following instructions are stored in hello.py.

print("Welcome to Python!")


# Open a terminal in the directory containing the file.
#
# macOS and Linux
#
# python3.14 hello.py
#
# Windows
#
# py -3.14 hello.py


# The -c option executes a short piece of Python code directly.
#
# python3.14 -c "print(10 + 20)"
#
# 30


# -----------------------------------------------------------------------------
# 2.4 Inspecting the running interpreter
# -----------------------------------------------------------------------------

# Python includes reusable collections of code called modules.
#
# The sys module provides information about the running interpreter.

import sys

sys.version
sys.executable
sys.version_info

sys.version_info.major             # => 3
sys.version_info.minor             # => 14 on Python 3.14

# sys.executable contains the path to the running Python executable.
#
# This becomes particularly useful when multiple Python installations
# exist on the same computer.


# -----------------------------------------------------------------------------
# 2.5 Virtual environments
# -----------------------------------------------------------------------------

# A virtual environment gives a Python project its own installation
# location for external packages.
#
# Imagine two projects that require different versions of a library.
#
# Project A requires version 1.
# Project B requires version 2.
#
# Separate virtual environments allow both projects to install their
# required versions independently.


# Create a virtual environment.
#
# macOS and Linux
#
# python3.14 -m venv .venv
#
# Windows
#
# py -3.14 -m venv .venv


# Activate the environment.
#
# macOS and Linux
#
# source .venv/bin/activate
#
# Windows PowerShell
#
# .\\.venv\\Scripts\\Activate.ps1


# After activation
#
# python --version
# python -m pip --version
# python hello.py


# Deactivate the environment.
#
# deactivate


# Activation is optional. The environment's Python executable can
# also be called directly.
#
# .venv/bin/python hello.py
#
# .venv\\Scripts\\python.exe hello.py


sys.prefix # Directory of the currently active Python environment.
sys.base_prefix # Directory of the original Python installation used to create the environment.

sys.prefix != sys.base_prefix

# Example Output:
# /Users/anthony/project/.venv
# /opt/homebrew/opt/python@3.13

# This is normally True inside a standard virtual environment.
#
# Part 7 covers dependency management, installation and distribution
# in considerably greater detail.


# =============================================================================
# 3. EXPRESSIONS, STATEMENTS AND OUTPUT
# =============================================================================

# An expression is a piece of code that evaluates to a value.

42                          # => 42
3.14                        # => 3.14
"Hello"                     # => 'Hello'

1 + 2                       # => 3
10 - 4                      # => 6
3 * 5                       # => 15
10 / 2                      # => 5.0 When dividing built-in int, float, or bool values, / always returns a float

"Hello" + " World"          # => 'Hello World'
"Hi" * 3                    # => 'HiHiHi'


# An expression can contain other expressions.

(2 + 3) * (4 + 1)           # => 25


# -----------------------------------------------------------------------------
# 3.1 Statements
# -----------------------------------------------------------------------------

# A statement is an instruction that Python executes.

price = 10

# This is an assignment statement.
# It gives the name price a reference to the integer 10.


# Statements can contain expressions.

total = 10 * 3

total                       # => 30


# -----------------------------------------------------------------------------
# 3.2 Displaying results with print()
# -----------------------------------------------------------------------------

print("Hello")              # Hello
print(42)                   # 42
print(3.14)                 # 3.14
print(10 + 20)              # 30


# Quotation marks create text.

print("10 + 20")            # 10 + 20
print(10 + 20)              # 30


# print() accepts several values.

print("Alice", 25, "London")

# Alice 25 London


# By default, print() places a space between values.

print("A", "B", "C")                    # A B C

print("A", "B", "C", sep="-")           # A-B-C

print("A", "B", "C", sep="")            # ABC

print("A", "B", "C", sep=", ")          # A, B, C


# sep specifies the separator.

print(2026, 1, 15, sep="/")             # 2026/1/15


# end specifies what follows the final value.
# The default is a newline.

print("Hello", end=" ")
print("World")

# Hello World


print("Loading", end="")
print("...")

# Loading...


# A call with no arguments prints a blank line.

print()


# Python uses an output buffer to improve performance.
# Instead of sending every piece of text individually to the operating
# system, Python can temporarily store text in memory and send it in batches.
#
# Flushing empties the buffer by sending its contents to the destination.
#
# Normal interactive terminals use line buffering, meaning a newline (\n)
# automatically triggers a flush.

# ✅ Immediately visible because the default end="\n"
# automatically triggers a flush in a line-buffered terminal.
print("Starting...")

# ✅ Immediately visible for the same reason.
# flush=False is the default and allows automatic flushing.
print("Starting...", flush=False)

# ✅ Immediately visible because flush=True forces a flush.
# The default newline would already trigger one in a terminal.
print("Starting...", flush=True)

# ❌ Usually not immediately visible.
# end="" removes the newline that normally triggers a flush.
# The text remains in the buffer until another flush occurs.
print("Starting...", end="")

# ✅ Immediately visible despite having no newline.
# flush=True explicitly forces the buffer to empty,
# including any previously buffered text.
print("Starting...", end="", flush=True)


# -----------------------------------------------------------------------------
# 3.3 Comments
# -----------------------------------------------------------------------------

# A comment provides information to someone reading the program.
# Python ignores comments during execution.

# This entire line is a comment.

price = 1250                # Price in cents


# A # character inside a string belongs to that string.

print("# Python")

# # Python


# A useful comment can explain why a decision was made.

# Keep prices in cents to preserve exact monetary amounts.

ticket_price = 1250


# -----------------------------------------------------------------------------
# 3.4 Writing statements across multiple lines
# -----------------------------------------------------------------------------

# Statements usually occupy one line.

subtotal = 2500
discount = 200
total = subtotal - discount


# A backslash (\) at the end of a line continues the statement on the next line.
# The backslash must be the last character on the line.

total = subtotal \
    - discount

total                       # => 2300


# Parentheses allow expressions to continue across multiple lines.

total = (
    1250
    + 1250
    + 750
    - 200
)

total                       # => 3050


# Function calls can also span multiple lines.

print(
    "Python",
    "Programming",
    "Fundamentals",
    sep=" | ",
)

# Python | Programming | Fundamentals


# A trailing comma is permitted in a function call.


# -----------------------------------------------------------------------------
# 3.5 Indentation
# -----------------------------------------------------------------------------

# Python uses indentation to group instructions together.
#
# Four spaces per indentation level is the standard convention.

if True:
    print("First instruction")
    print("Second instruction")

print("Outside the block")


# First instruction
# Second instruction
# Outside the block


# The two indented instructions belong to the if statement.
# The final instruction is outside that block.


# Incorrect indentation

# if True:
# print("Hello")

# IndentationError


# Unexpected indentation

#     print("Hello")

# IndentationError


# Avoid mixing tabs and spaces for indentation.
# Inconsistent indentation can produce TabError.


# =============================================================================
# 4. VARIABLES AND ASSIGNMENT
# =============================================================================

# A variable is a name that refers to an object.
#
# Variables allow us to reuse information without repeatedly writing
# the original value.

name = "Alice"
age = 25
height = 1.75
is_active = True

name                        # => 'Alice'
age                         # => 25
height                      # => 1.75
is_active                   # => True


# The assignment operator is =.
#
# Python first evaluates the expression on the right.
# It then associates the name on the left with the resulting object.

price = 20
quantity = 3

total = price * quantity

total                       # => 60


# -----------------------------------------------------------------------------
# 4.1 Reassignment
# -----------------------------------------------------------------------------

score = 10

score                       # => 10

score = 20

score                       # => 20


# The previous value can participate in calculating its replacement.

score = score + 5

score                       # => 25


# Python evaluates the expression on the right first.
#
# Retrieve the existing score.
# Calculate 20 + 5.
# Associate score with the result 25.


# Previously calculated values remain unchanged until recalculated.

price = 10
quantity = 3

total = price * quantity

total                       # => 30

quantity = 5

total                       # => 30

total = price * quantity

total                       # => 50


# -----------------------------------------------------------------------------
# 4.2 Dynamic typing
# -----------------------------------------------------------------------------

# Python allows a name to refer to different types of objects
# throughout a program.

value = 100

type(value)                 # => <class 'int'>

value = "Hello"

type(value)                 # => <class 'str'>

value = False

type(value)                 # => <class 'bool'>


# Frequently changing the meaning of a variable can make a program
# difficult to understand.
#
# Descriptive, consistent variable names help prevent confusion.


# -----------------------------------------------------------------------------
# 4.3 Naming variables
# -----------------------------------------------------------------------------

# Ordinary Python identifiers can contain letters, digits and
# underscores. They cannot begin with a digit.

name = "Ada"
first_name = "Ada"
name2 = "Ada"
_name = "Ada"
NAME = "Ada"

user_count = 10
total_price = 1250
customer_email = "ada@example.com"


# Invalid identifiers

# 2name = "Ada"              # SyntaxError
# first-name = "Ada"         # SyntaxError
# first name = "Ada"         # SyntaxError
# class = "Ada"              # SyntaxError


# Unicode identifiers are supported.

π = 3.14159
café = "Coffee"

π                           # => 3.14159


# Python normalizes identifiers using Unicode NFKC.
# For example, these two spellings identify the same name.

K = 100

K                           # => 100


# -----------------------------------------------------------------------------
# 4.4 Case sensitivity
# -----------------------------------------------------------------------------

name = "Alice"
Name = "Bob"
NAME = "Charlie"

name                        # => 'Alice'
Name                        # => 'Bob'
NAME                        # => 'Charlie'


# Python treats these as three separate identifiers.


# -----------------------------------------------------------------------------
# 4.5 Naming conventions
# -----------------------------------------------------------------------------

# snake_case is conventional for ordinary variables and functions.

first_name = "Ada"
total_order_price = 2500
number_of_customers = 42


# Uppercase names conventionally represent constants.

MAX_USERS = 100
TICKET_PRICE = 1250
DEFAULT_TIMEOUT = 30


# Python still permits reassignment of these names.
# The uppercase spelling communicates the programmer's intention.


# -----------------------------------------------------------------------------
# 4.6 Reserved words
# -----------------------------------------------------------------------------

# Python reserves certain words for language features.
#
# Examples include
#
# if
# else
# for
# while
# def
# return
# class
# import
# True
# False
# None


import keyword

keyword.iskeyword("if")             # => True
keyword.iskeyword("return")         # => True
keyword.iskeyword("name")           # => False

keyword.kwlist


# Python also supports soft keywords.
# These have special meanings in particular grammatical contexts.

keyword.issoftkeyword("match")      # => True
keyword.issoftkeyword("case")       # => True


# Avoid using built-in function names as ordinary variables.

# print = "Hello"
# print("Hello")                    # TypeError


# Assigning a string to print hides the built-in print() function
# in the current namespace.


# -----------------------------------------------------------------------------
# 4.7 Assigning multiple values
# -----------------------------------------------------------------------------

x, y = 10, 20

x                           # => 10
y                           # => 20


name, age, city = "Ada", 25, "London"

name                        # => 'Ada'
age                         # => 25
city                        # => 'London'


# Swapping values

a = 10
b = 20

a, b = b, a

a                           # => 20
b                           # => 10


# Chained assignment

x = y = z = 0

x                           # => 0
y                           # => 0
z                           # => 0


# Chained assignment associates every name with the same object.
# This becomes important when working with mutable objects.


# -----------------------------------------------------------------------------
# 4.8 Deleting a name
# -----------------------------------------------------------------------------

temporary_value = 100

temporary_value             # => 100

del temporary_value

# temporary_value           # NameError


# del removes the association between a name and its object.
# Other names may still refer to the same object.


# =============================================================================
# 5. OBJECTS, VALUES AND TYPES
# =============================================================================

# Every value in Python is an object.
#
# An object has an identity, a type and a value.
#
# The type determines which operations an object supports.


# -----------------------------------------------------------------------------
# 5.1 Common built-in types
# -----------------------------------------------------------------------------

42                          # int
3.14                        # float
"Python"                    # str
True                        # bool
False                       # bool
None                        # NoneType

[1, 2, 3]                   # list
(1, 2, 3)                   # tuple
{"name": "Ada"}             # dict
{1, 2, 3}                   # set


# The collection types will be introduced individually later.


# -----------------------------------------------------------------------------
# 5.2 Inspecting types
# -----------------------------------------------------------------------------

type(42)                    # => <class 'int'>
type(3.14)                  # => <class 'float'>
type("Python")              # => <class 'str'>
type(True)                  # => <class 'bool'>
type(None)                  # => <class 'NoneType'>

type([1, 2])                # => <class 'list'>
type((1, 2))                # => <class 'tuple'>
type({"a": 1})              # => <class 'dict'>
type({1, 2})                # => <class 'set'>


# The type of an object determines what an operator does.

10 + 20                     # => 30

"10" + "20"                 # => '1020'

[10] + [20]                 # => [10, 20]


# Combining incompatible types can produce an error.

# 10 + "20"                 # TypeError


# -----------------------------------------------------------------------------
# 5.3 Checking types with isinstance()
# -----------------------------------------------------------------------------

isinstance(42, int)                 # => True
isinstance(42, str)                 # => False
isinstance("Hello", str)            # => True
isinstance(3.14, float)             # => True

isinstance(10, (int, float))        # => True
isinstance(3.5, (int, float))       # => True
isinstance("10", (int, float))      # => False


# isinstance() also recognizes subclasses.

isinstance(True, int)               # => True

type(True) is int                   # => False
type(True) is bool                  # => True


# Use an exact type check when an application specifically requires
# an ordinary integer and must reject Boolean values.


# -----------------------------------------------------------------------------
# 5.4 Inspecting available operations
# -----------------------------------------------------------------------------

# dir() provides a list of available attribute names.

dir("Python")
dir(42)


# Checking for particular methods

"upper" in dir("Python")            # => True
"lower" in dir("Python")            # => True
"append" in dir("Python")           # => False

"append" in dir([])                 # => True


# help() displays documentation.

# help(str)
# help(str.upper)
# help(print)
# help(int)


# -----------------------------------------------------------------------------
# 5.5 Nested function calls
# -----------------------------------------------------------------------------

raw_count = "0042"

int(raw_count)                      # => 42

str(int(raw_count))                 # => '42'

len(str(int(raw_count)))            # => 2


# Evaluate the innermost call first.
#
# int("0042") produces 42.
# str(42) produces "42".
# len("42") produces 2.


# Leading zeros can contain useful information.

postal_code = "02139"

int(postal_code)                    # => 2139


# Keep identifiers as strings when their original spelling matters.


# =============================================================================
# 6. INTEGERS, FLOATING-POINT NUMBERS AND CONVERSIONS
# =============================================================================

# Python provides several numeric types.
#
# int       Whole numbers
# float     Floating-point numbers
# complex   Complex numbers
#
# Integers and floats are the most common numeric types encountered
# in everyday Python programs.


# -----------------------------------------------------------------------------
# 6.1 Integers
# -----------------------------------------------------------------------------

0
1
42
-100
1000000


# Underscores improve readability.

1_000                       # => 1000
1_000_000                   # => 1000000
1_000_000_000               # => 1000000000


# Python integers can grow beyond the fixed-width integer limits
# found in many other languages, subject to available memory.

2 ** 100

# => 1267650600228229401496703205376


# -----------------------------------------------------------------------------
# 6.2 Constructing integers
# -----------------------------------------------------------------------------

int()                       # => 0

int("42")                   # => 42
int("0042")                 # => 42
int("  42  ")               # => 42

int("+42")                  # => 42
int("-42")                  # => -42
int("1_000")                # => 1000


# Converting a float to an integer truncates toward zero.

int(3.9)                    # => 3
int(-3.9)                   # => -3

int(0.99)                   # => 0
int(-0.99)                  # => 0


# Invalid conversions

# int("hello")              # ValueError
# int("3.14")               # ValueError
# int("")                   # ValueError
# int(None)                 # TypeError


# -----------------------------------------------------------------------------
# 6.3 Floating-point numbers
# -----------------------------------------------------------------------------

3.14
-0.5
0.0
12.50

type(3.14)                  # => <class 'float'>


# Scientific notation

1e3                         # => 1000.0
1e6                         # => 1000000.0
2.5e3                       # => 2500.0
1e-3                        # => 0.001
1.5e-2                      # => 0.015


# Constructing floats

float()                     # => 0.0
float(42)                   # => 42.0

float("3.14")               # => 3.14
float(" 12.5 ")             # => 12.5
float("1e3")                # => 1000.0

# float("hello")            # ValueError


# -----------------------------------------------------------------------------
# 6.4 Floating-point precision
# -----------------------------------------------------------------------------

0.1 + 0.2

# => 0.30000000000000004


0.1 + 0.2 == 0.3            # => False


# Most decimal fractions cannot be represented exactly using binary
# floating-point arithmetic.
#
# The stored values are approximations.

format(0.1, ".17f")

# => '0.10000000000000001'


# A small tolerance can be useful when comparing measurements.

import math

math.isclose(0.1 + 0.2, 0.3)

# => True


# For fixed-cent monetary amounts, integer cents avoid this particular
# representation problem.

price = 10
quantity = 3

price * quantity            # => 30


# Part 3 introduces Decimal for calculations requiring decimal arithmetic.


# -----------------------------------------------------------------------------
# 6.5 Converting between common types
# -----------------------------------------------------------------------------

int("42")                   # => 42
float("42")                 # => 42.0

str(42)                     # => '42'
str(3.14)                   # => '3.14'

int(3.14)                   # => 3
float(42)                   # => 42.0

str(True)                   # => 'True'
str(None)                   # => 'None'


# Conversions create values of the requested type.

original = "123"
converted = int(original)

original                    # => '123'
converted                   # => 123

type(original)              # => <class 'str'>
type(converted)             # => <class 'int'>


# =============================================================================
# 7. ARITHMETIC AND UPDATING NUMBERS
# =============================================================================

# -----------------------------------------------------------------------------
# 7.1 Arithmetic operators
# -----------------------------------------------------------------------------

10 + 3                      # => 13
10 - 3                      # => 7
10 * 3                      # => 30

10 / 3                      # => 3.3333333333333335
10 // 3                     # => 3
10 % 3                      # => 1

10 ** 3                     # => 1000


# +     Addition
# -     Subtraction
# *     Multiplication
# /     True division
# //    Floor division
# %     Modulo
# **    Exponentiation


# True division produces a floating-point result for integer operands.

10 / 2                      # => 5.0


# Floor division rounds the quotient downward.

10 // 3                     # => 3
7 // 2                      # => 3


# Modulo returns the remainder.

10 % 3                      # => 1
12 % 3                      # => 0

17 % 5                      # => 2


# Determining whether a number is even

10 % 2 == 0                 # => True
11 % 2 == 0                 # => False


# Division by zero

# 10 / 0                    # ZeroDivisionError
# 10 // 0                   # ZeroDivisionError
# 10 % 0                    # ZeroDivisionError


# -----------------------------------------------------------------------------
# 7.2 Negative division
# -----------------------------------------------------------------------------

7 // 3                      # => 2
7 % 3                       # => 1

-7 // 3                     # => -3
-7 % 3                      # => 2

7 // -3                     # => -3
7 % -3                      # => -2

-7 // -3                    # => 2
-7 % -3                     # => -1


# Floor division rounds toward negative infinity.

int(-7 / 3)                 # => -2

-7 // 3                     # => -3


# For integers with a nonzero divisor, the following relationship holds.

a = -7
b = 3

a == (a // b) * b + a % b

# => True


# -----------------------------------------------------------------------------
# 7.3 divmod()
# -----------------------------------------------------------------------------

# divmod() returns the quotient and remainder together.

divmod(17, 5)               # => (3, 2)

divmod(-17, 5)              # => (-4, 3)


quotient, remainder = divmod(17, 5)

quotient                    # => 3
remainder                   # => 2


# Convert seconds into hours, minutes and seconds.

total_seconds = 7325

hours, remaining = divmod(total_seconds, 3600)
minutes, seconds = divmod(remaining, 60)

hours                       # => 2
minutes                     # => 2
seconds                     # => 5


# -----------------------------------------------------------------------------
# 7.4 abs(), pow() and round()
# -----------------------------------------------------------------------------

abs(-10)                    # => 10
abs(10)                     # => 10
abs(-3.5)                   # => 3.5


# Exponentiation

pow(2, 3)                   # => 8
pow(2, 10)                  # => 1024

2 ** 10                     # => 1024

pow(2, -2)                  # => 0.25


# Three-argument pow() calculates a modular power.

pow(2, 5, 7)                # => 4

(2 ** 5) % 7                # => 4


# Rounding

round(3.2)                  # => 3
round(3.8)                  # => 4

round(3.14159, 2)           # => 3.14

round(1234, -1)             # => 1230
round(1234, -2)             # => 1200


# Exact halfway cases round toward the even choice.

round(2.5)                  # => 2
round(3.5)                  # => 4
round(4.5)                  # => 4
round(5.5)                  # => 6


# Floating-point representation can affect apparent halfway cases.

round(2.675, 2)             # => 2.67


# -----------------------------------------------------------------------------
# 7.5 Operator precedence
# -----------------------------------------------------------------------------

# Multiplication takes precedence over addition.

2 + 3 * 4                   # => 14

(2 + 3) * 4                 # => 20


# Exponentiation takes precedence over multiplication.

2 + 3 * 4 ** 2              # => 50


# Exponentiation associates from right to left.

2 ** 3 ** 2                 # => 512

2 ** (3 ** 2)               # => 512

(2 ** 3) ** 2               # => 64


# The position of a negative sign matters.

-2 ** 2                     # => -4

(-2) ** 2                   # => 4


# Operators with equal precedence generally evaluate left to right.

20 / 5 * 2                  # => 8.0

20 - 5 - 3                  # => 12


# Parentheses communicate the intended calculation.

subtotal = 1250 * 4
discount = 200

total = subtotal - discount

total                       # => 4800


# -----------------------------------------------------------------------------
# 7.6 Augmented assignment
# -----------------------------------------------------------------------------

score = 10

score += 5

score                       # => 15

score -= 3

score                       # => 12

score *= 2

score                       # => 24

score /= 4

score                       # => 6.0


# Other augmented assignment operators

number = 17

number //= 5

number                      # => 3

number **= 2

number                      # => 9

number %= 4

number                      # => 1


# For ordinary integers, these give equivalent results.

x = 10
x = x + 5

x                           # => 15

x = 10
x += 5

x                           # => 15


# Mutable objects can behave differently.
# Part 2 explores that distinction.


# =============================================================================
# 8. WRITING AND COMBINING TEXT
# =============================================================================

# Strings represent sequences of Unicode characters.
#
# The built-in string type is str.


# -----------------------------------------------------------------------------
# 8.1 Creating strings
# -----------------------------------------------------------------------------

"Hello"

'Hello'

"Python programming"

"12345"

""                          # Empty string


# Both quotation styles create strings.

"Hello" == 'Hello'          # => True


# Choose a quotation style that makes the text easy to write.

message = "It's a beautiful day."

message = 'She said "Hello".'


# Triple-quoted strings can span multiple lines.

message = """First line
Second line
Third line"""

print(message)

# First line
# Second line
# Third line


# -----------------------------------------------------------------------------
# 8.2 Escape sequences
# -----------------------------------------------------------------------------

# A backslash can introduce a special character.

print("Hello\nWorld")

# Hello
# World


print("Name\tAge")

# Name    Age


# Common escape sequences
#
# \n      Newline
# \t      Horizontal tab
# \\      Literal backslash
# \"      Double quotation mark
# \'      Single quotation mark
# \r      Carriage return


print("C:\\Users\\Alice")

# C:\Users\Alice


print("She said \"Hello\".")

# She said "Hello".


# Escape sequences contribute characters to the string.

len("\n")                   # => 1

len("\\")                   # => 1

len("A\nB")                 # => 3


# -----------------------------------------------------------------------------
# 8.3 Raw strings
# -----------------------------------------------------------------------------

# A raw string preserves backslashes in most situations.

path = r"C:\Users\Alice\Documents"

print(path)

# C:\Users\Alice\Documents


len(r"\n")                  # => 2

len("\n")                   # => 1


# A raw string cannot end with an odd number of backslashes.

# path = r"C:\Users\Alice\"     # SyntaxError


# Raw strings are particularly useful for regular expressions,
# which appear in Part 3.


# -----------------------------------------------------------------------------
# 8.4 Concatenation
# -----------------------------------------------------------------------------

first_name = "Ada"
last_name = "Lovelace"

full_name = first_name + " " + last_name

full_name                   # => 'Ada Lovelace'


"Hello" + "World"           # => 'HelloWorld'

"Hello" + " " + "World"     # => 'Hello World'


# Strings and numbers require an explicit conversion.

age = 25

# "Age: " + age             # TypeError

"Age: " + str(age)          # => 'Age: 25'


# Adjacent string literals are combined automatically.

message = (
    "Python "
    "is "
    "useful."
)

message                     # => 'Python is useful.'


# -----------------------------------------------------------------------------
# 8.5 Repetition
# -----------------------------------------------------------------------------

"Hi" * 3                    # => 'HiHiHi'

3 * "Hi"                    # => 'HiHiHi'

"-" * 10                    # => '----------'

"abc" * 0                   # => ''

"abc" * -1                  # => ''


# -----------------------------------------------------------------------------
# 8.6 String length
# -----------------------------------------------------------------------------

len("Python")               # => 6

len("")                     # => 0

len("Hello World")          # => 11

len("   ")                  # => 3


# Python counts Unicode code points.

len("é")                    # => 1

len("e\u0301")              # => 2


# Some visually identical text can contain different sequences
# of Unicode code points. Part 2 explores Unicode in more detail.


# =============================================================================
# 9. INDEXING AND SLICING
# =============================================================================

# Positions in a sequence are called indexes.
#
# Python uses zero-based indexing.
#
#        P   y   t   h   o   n
#        0   1   2   3   4   5
#       -6  -5  -4  -3  -2  -1

word = "Python"

word[0]                     # => 'P'
word[1]                     # => 'y'
word[2]                     # => 't'
word[5]                     # => 'n'


# Negative indexes count from the end.

word[-1]                    # => 'n'
word[-2]                    # => 'o'
word[-6]                    # => 'P'


# Invalid indexes

# word[6]                   # IndexError
# word[-7]                  # IndexError

# ""[0]                     # IndexError


# -----------------------------------------------------------------------------
# 9.1 Basic slicing
# -----------------------------------------------------------------------------

# A slice extracts a portion of a sequence.
#
# sequence[start:stop]
#
# The starting position is included.
# The stopping position is excluded.

word = "Python"

word[0:2]                   # => 'Py'
word[0:3]                   # => 'Pyt'
word[2:5]                   # => 'tho'

word[:3]                    # => 'Pyt'
word[3:]                    # => 'hon'

word[:]                     # => 'Python'


# Negative bounds

word[-3:]                   # => 'hon'

word[:-1]                   # => 'Pytho'

word[1:-1]                  # => 'ytho'


# Slices tolerate bounds beyond the sequence.

word[:100]                  # => 'Python'

word[100:]                  # => ''

word[4:2]                   # => ''


# -----------------------------------------------------------------------------
# 9.2 Slice steps
# -----------------------------------------------------------------------------

# sequence[start:stop:step]

word[::2]                   # => 'Pto'

word[1::2]                  # => 'yhn'


# A negative step moves backward.

word[::-1]                  # => 'nohtyP'

word[::-2]                  # => 'nhy'


# A step of zero is invalid.

# word[::0]                 # ValueError


# -----------------------------------------------------------------------------
# 9.3 Practical indexing
# -----------------------------------------------------------------------------

seat = "B12"

row = seat[0]
number = seat[1:]

row                         # => 'B'
number                      # => '12'

int(number)                 # => 12


# Extract an identifier prefix.

customer_id = "CUS-10025"

customer_id[:3]             # => 'CUS'

customer_id[4:]             # => '10025'


# -----------------------------------------------------------------------------
# 9.4 String immutability
# -----------------------------------------------------------------------------

# Strings cannot be modified in place.

word = "Python"

# word[0] = "J"             # TypeError


# Create a new string using the desired pieces.

new_word = "J" + word[1:]

new_word                    # => 'Jython'

word                        # => 'Python'


# Reassignment is also possible.

word = "J" + word[1:]

word                        # => 'Jython'


# =============================================================================
# 10. CLEANING, SEARCHING AND SPLITTING TEXT
# =============================================================================

# Programs frequently receive text containing extra spaces,
# inconsistent capitalization or multiple pieces of information.


# -----------------------------------------------------------------------------
# 10.1 Changing case
# -----------------------------------------------------------------------------

"Python".lower()            # => 'python'

"Python".upper()            # => 'PYTHON'

"hello world".title()       # => 'Hello World'

"hello WORLD".capitalize()  # => 'Hello world'

"Hello".swapcase()          # => 'hELLO'


# casefold() is designed for caseless comparisons.

"Straße".lower()            # => 'straße'

"Straße".casefold()         # => 'strasse'


# Comparing user input

answer = "YES"

answer.casefold() == "yes"  # => True


# -----------------------------------------------------------------------------
# 10.2 Removing surrounding whitespace
# -----------------------------------------------------------------------------

text = "   Python   "

text.strip()                # => 'Python'

text.lstrip()               # => 'Python   '

text.rstrip()               # => '   Python'


# Whitespace includes tabs and newlines.

"\t Python \n".strip()      # => 'Python'


# Internal whitespace remains.

"  Hello   World  ".strip()

# => 'Hello   World'


# Strings are immutable.

text = "   Ada   "

text.strip()

text                        # => '   Ada   '


# Save the resulting string.

text = text.strip()

text                        # => 'Ada'


# -----------------------------------------------------------------------------
# 10.3 Removing specific characters and affixes
# -----------------------------------------------------------------------------

"---Python---".strip("-")       # => 'Python'

"abca".strip("ab")              # => 'c'


# strip() treats its argument as a collection of individual characters.

"test.txt".rstrip(".txt")       # => 'tes'


# To remove an exact suffix, use removesuffix().

"test.txt".removesuffix(".txt")

# => 'test'


"report.csv".removesuffix(".csv")

# => 'report'


"unhappy".removeprefix("un")    # => 'happy'

"Python".removeprefix("Java")    # => 'Python'


# -----------------------------------------------------------------------------
# 10.4 Searching for text
# -----------------------------------------------------------------------------

"Py" in "Python"                # => True

"py" in "Python"                # => False

"Java" not in "Python"          # => True


# startswith() and endswith()

filename = "report.csv"

filename.startswith("report")   # => True

filename.endswith(".csv")       # => True

filename.endswith(".json")      # => False


# find() returns the starting index of the first match.

"Python".find("P")              # => 0

"Python".find("th")             # => 2

"Python".find("Z")              # => -1


# count() counts non-overlapping occurrences.

"banana".count("a")             # => 3

"banana".count("ana")           # => 1


# -----------------------------------------------------------------------------
# 10.5 Replacing text
# -----------------------------------------------------------------------------

"Hello World".replace("World", "Python")

# => 'Hello Python'


"a-b-c".replace("-", "_")

# => 'a_b_c'


# Limit the number of replacements.

"aaa".replace("a", "b", 1)      # => 'baa'

"aaa".replace("a", "b", 2)      # => 'bba'

"aaa".replace("a", "b")         # => 'bbb'


# Removing characters

"1,000,000".replace(",", "")

# => '1000000'


# -----------------------------------------------------------------------------
# 10.6 Splitting strings
# -----------------------------------------------------------------------------

# split() produces a list containing the separated pieces.

"red green blue".split()

# => ['red', 'green', 'blue']


"red,green,blue".split(",")

# => ['red', 'green', 'blue']


# With no separator, consecutive whitespace is combined.

"   Ada    Grace   Alan   ".split()

# => ['Ada', 'Grace', 'Alan']


# An explicit separator preserves empty fields.

"a,,b".split(",")

# => ['a', '', 'b']


" a  b ".split(" ")

# => ['', 'a', '', 'b', '']


" a  b ".split()

# => ['a', 'b']


"".split()                      # => []

"".split(",")                   # => ['']


# Limit the number of splits.

"a:b:c".split(":", 1)

# => ['a', 'b:c']


"a:b:c".rsplit(":", 1)

# => ['a:b', 'c']


# Splitting lines

"First\nSecond\nThird".splitlines()

# => ['First', 'Second', 'Third']


# -----------------------------------------------------------------------------
# 10.7 partition() and rpartition()
# -----------------------------------------------------------------------------

# partition() separates a string into three pieces.
#
# Everything before the separator
# The separator itself
# Everything after the separator

"name=Ada".partition("=")

# => ('name', '=', 'Ada')


"equation=x=y".partition("=")

# => ('equation', '=', 'x=y')


"invalid".partition("=")

# => ('invalid', '', '')


# rpartition() searches from the right.

"report.2026.csv".rpartition(".")

# => ('report.2026', '.', 'csv')


"README".rpartition(".")

# => ('', '', 'README')


# -----------------------------------------------------------------------------
# 10.8 Joining strings
# -----------------------------------------------------------------------------

# join() combines strings using a separator.

" ".join(["Hello", "World"])

# => 'Hello World'


", ".join(["Ada", "Grace", "Alan"])

# => 'Ada, Grace, Alan'


"-".join(["2026", "01", "15"])

# => '2026-01-15'


"".join(["P", "y", "t", "h", "o", "n"])

# => 'Python'


# Every item supplied to join() must be a string.

# ",".join([1, 2, 3])          # TypeError


# -----------------------------------------------------------------------------
# 10.9 Combining several string operations
# -----------------------------------------------------------------------------

raw_name = "   ADA LOVELACE   "

clean_name = raw_name.strip().title()

clean_name                      # => 'Ada Lovelace'


raw_email = "  ALICE@EXAMPLE.COM  "

clean_email = raw_email.strip().lower()

clean_email                     # => 'alice@example.com'


# Normalize a sentence into hyphen-separated words.

title = "  Learn   Python Today  "

slug = "-".join(title.lower().split())

slug                            # => 'learn-python-today'


# Parse a ticket order.

order = "  ChILD : 04 "

category, separator, quantity_text = order.partition(":")

category                        # => '  ChILD '
separator                       # => ':'
quantity_text                   # => ' 04 '

category = category.strip().casefold()
quantity_text = quantity_text.strip()

category                        # => 'child'
quantity_text                   # => '04'

quantity = int(quantity_text)

quantity                        # => 4


# This example assumes the expected input format.
# Section 36 handles malformed orders as well.


# =============================================================================
# 11. F-STRINGS AND FORMATTED RESULTS
# =============================================================================

# An f-string allows Python expressions to appear inside text.

name = "Ada"
age = 25

f"My name is {name}."

# => 'My name is Ada.'


f"{name} is {age} years old."

# => 'Ada is 25 years old.'


# Expressions inside braces are evaluated.

f"Next year, {name} will be {age + 1}."

# => 'Next year, Ada will be 26.'


price = 12.50
quantity = 3

f"Total: {price * quantity}"

# => 'Total: 37.5'


# -----------------------------------------------------------------------------
# 11.1 Formatting numbers
# -----------------------------------------------------------------------------

# A format specification follows a colon inside the braces.

price = 12.5

f"{price:.2f}"                  # => '12.50'

f"\${price:.2f}"                 # => '$12.50'


# .2f displays two digits after the decimal point.

pi = 3.141592653589793

f"{pi:.2f}"                     # => '3.14'

f"{pi:.4f}"                     # => '3.1416'


# Formatting produces a string.

type(f"{pi:.2f}")               # => <class 'str'>


# Thousands separators

amount = 1234567.89

f"{amount:,.2f}"                # => '1,234,567.89'


# Percentages

ratio = 0.625

f"{ratio:.1%}"                  # => '62.5%'


# Zero padding

number = 42

f"{number:05d}"                 # => '00042'


# -----------------------------------------------------------------------------
# 11.2 Formatting integer cents
# -----------------------------------------------------------------------------

cents = 305

dollars, remainder = divmod(cents, 100)

dollars                         # => 3
remainder                       # => 5


# Without padding, five cents looks like fifty cents.

f"\${dollars}.{remainder}"

# => '$3.5'


# Pad the cents portion to two digits.

f"\${dollars}.{remainder:02d}"

# => '$3.05'


# -----------------------------------------------------------------------------
# 11.3 Debugging expressions
# -----------------------------------------------------------------------------

name = "Ada"
age = 25

f"{name=}"                      # => "name='Ada'"

f"{age=}"                       # => 'age=25'

f"{age + 1=}"                   # => 'age + 1=26'


# !r requests the object's representation.

text = "  Hello  "

f"{text!r}"                     # => "'  Hello  '"


# This is helpful when whitespace is otherwise difficult to see.


# -----------------------------------------------------------------------------
# 11.4 Literal braces
# -----------------------------------------------------------------------------

f"{{example}}"                  # => '{example}'

value = 42

f"{{{value}}}"                  # => '{42}'


# Part 2 covers the complete format specification language.


# =============================================================================
# 12. BOOLEANS, NONE, COMPARISONS AND TRUTHINESS
# =============================================================================

# A Boolean represents one of two values.

True
False

type(True)                      # => <class 'bool'>


# Boolean values are commonly produced by comparisons.

10 > 5                          # => True

10 < 5                          # => False


# -----------------------------------------------------------------------------
# 12.1 Comparison operators
# -----------------------------------------------------------------------------

10 == 10                        # => True
10 != 10                        # => False

10 > 5                          # => True
10 < 5                          # => False

10 >= 10                        # => True
10 <= 10                        # => True


# = assigns a value.

x = 10


# == compares values.

x == 10                         # => True


# Numeric comparisons can cross numeric types.

1 == 1.0                        # => True

1 == True                       # => True

"1" == 1                        # => False


# Some comparisons between different types are invalid.

# "1" < 1                       # TypeError

# None < 1                      # TypeError


# -----------------------------------------------------------------------------
# 12.2 Chained comparisons
# -----------------------------------------------------------------------------

x = 5

1 < x < 10                      # => True

1 <= x <= 5                     # => True

1 < x and x < 10                # => True


# Practical range validation

quantity = 4

1 <= quantity <= 8              # => True


# Chained comparisons compare adjacent operands.

1 < 2 < 3                       # => True

1 < 2 > 1                       # => True

1 != 2 != 1                     # => True


# The last example performs these comparisons.
#
# 1 != 2
# 2 != 1
#
# Both are True.


# -----------------------------------------------------------------------------
# 12.3 String comparisons
# -----------------------------------------------------------------------------

"abc" == "abc"                  # => True

"abc" == "ABC"                  # => False

"apple" < "banana"              # => True

"Apple" < "apple"               # => True

"abc" < "abcd"                  # => True


# Strings compare one Unicode code point at a time.

"10" < "2"                      # => True

int("10") < int("2")            # => False


# -----------------------------------------------------------------------------
# 12.4 Membership
# -----------------------------------------------------------------------------

"Py" in "Python"                # => True

"py" in "Python"                # => False

"Java" not in "Python"          # => True

"" in "Python"                  # => True

"" in ""                        # => True


# Membership also works with collections.

2 in [1, 2, 3]                  # => True

"Ada" in ("Ada", "Grace")       # => True


# -----------------------------------------------------------------------------
# 12.5 None
# -----------------------------------------------------------------------------

# None is a unique object commonly used to represent an absent value.

result = None

type(result)                    # => <class 'NoneType'>


result is None                  # => True

result is not None              # => False


None == 0                       # => False

None == False                   # => False

None == ""                      # => False


# An absent price and a free ticket have different meanings.

price = None

price is None                   # => True


price = 0

price is None                   # => False


# Many functions that perform an action return None.

result = print("Hello")

# Hello

result is None                  # => True


# -----------------------------------------------------------------------------
# 12.6 Truthiness
# -----------------------------------------------------------------------------

# Python can interpret objects as true or false in a Boolean context.

bool(True)                      # => True

bool(False)                     # => False


# Common falsy values

bool(None)                      # => False

bool(0)                         # => False

bool(0.0)                       # => False

bool("")                        # => False

bool([])                        # => False

bool(())                        # => False

bool({})                        # => False

bool(set())                     # => False


# Common truthy values

bool(1)                         # => True

bool(-1)                        # => True

bool(0.001)                     # => True

bool("Hello")                   # => True

bool("False")                   # => True

bool("0")                       # => True

bool(" ")                       # => True

bool([0])                       # => True

bool([False])                   # => True

bool({"active": False})         # => True


# A nonempty string is truthy regardless of its contents.

bool("False")                   # => True

bool("   ")                     # => True

bool("   ".strip())             # => False


# -----------------------------------------------------------------------------
# 12.7 Boolean arithmetic
# -----------------------------------------------------------------------------

# bool is a subclass of int.

True == 1                       # => True

False == 0                      # => True

True + True                     # => 2

True + False                    # => 1

True * 10                       # => 10

False * 10                      # => 0


# This makes it possible to count successful conditions.

sum([True, False, True])        # => 2


# =============================================================================
# 13. LOGICAL OPERATORS, SHORT-CIRCUITING AND IDENTITY
# =============================================================================

# Logical operators allow us to combine conditions.


# -----------------------------------------------------------------------------
# 13.1 and
# -----------------------------------------------------------------------------

# With Boolean inputs, both conditions must be true.

True and True                   # => True
True and False                  # => False
False and True                  # => False
False and False                 # => False


age = 25
has_ticket = True

age >= 18 and has_ticket        # => True


# -----------------------------------------------------------------------------
# 13.2 or
# -----------------------------------------------------------------------------

# With Boolean inputs, at least one condition must be true.

True or True                    # => True
True or False                   # => True
False or True                   # => True
False or False                  # => False


is_admin = False
is_owner = True

is_admin or is_owner            # => True


# -----------------------------------------------------------------------------
# 13.3 not
# -----------------------------------------------------------------------------

not True                        # => False

not False                       # => True

not 0                           # => True

not ""                          # => True

not "Python"                    # => False


# -----------------------------------------------------------------------------
# 13.4 Values returned by and and or
# -----------------------------------------------------------------------------

# and and or can return the actual values supplied to them.

1 and 2                         # => 2

0 and 2                         # => 0

"Hello" and "World"             # => 'World'

"" and "World"                  # => ''


# and returns the first falsy operand.
# If every operand is truthy, it returns the final operand.

1 and 2 and 3                   # => 3

1 and 0 and 3                   # => 0


# or returns the first truthy operand.
# If every operand is falsy, it returns the final operand.

1 or 2                          # => 1

0 or 2                          # => 2

"" or "Guest"                   # => 'Guest'

None or 0 or "Python"           # => 'Python'


# Practical default value

username = ""

display_name = username or "Guest"

display_name                    # => 'Guest'


# Be careful when zero is a valid value.

price = 0

price or 100                    # => 100


# This would incorrectly replace a free price with 100.


# -----------------------------------------------------------------------------
# 13.5 Short-circuit evaluation
# -----------------------------------------------------------------------------

# Python evaluates logical expressions from left to right.
#
# When an operand determines the outcome, Python can skip evaluating
# the remaining operands.

False and 1 / 0                 # => False

True or 1 / 0                   # => True


# The division never executes.


# Prevent division by zero.

denominator = 0

denominator != 0 and 10 / denominator > 2

# => False


# Prevent indexing an empty string.

name = ""

name and name[0]                # => ''


name = "Alice"

name and name[0]                # => 'A'


# The order of conditions matters.

# name = ""
# name[0] and name              # IndexError


# -----------------------------------------------------------------------------
# 13.6 Logical precedence
# -----------------------------------------------------------------------------

# From higher to lower precedence
#
# Comparisons
# not
# and
# or

True or False and False

# => True


(True or False) and False

# => False


# Common mistake

color = "green"

color == "red" or "blue"

# => 'blue'


# The second operand is a nonempty string.

color == "red" or color == "blue"

# => False


# Membership often expresses the same condition more clearly.

color in ("red", "blue")

# => False


# -----------------------------------------------------------------------------
# 13.7 Equality and identity
# -----------------------------------------------------------------------------

# == compares values.
# is compares object identity.

a = [1, 2, 3]

b = [1, 2, 3]

c = a


a == b                          # => True

a is b                          # => False

a is c                          # => True


# id() identifies an object during its lifetime.

id(a) == id(b)                  # => False

id(a) == id(c)                  # => True


# a and c refer to the same list.

a.append(4)

a                               # => [1, 2, 3, 4]

b                               # => [1, 2, 3]

c                               # => [1, 2, 3, 4]


# Python may reuse certain immutable objects.
# Use equality to compare numeric and string values.

x = 1000
y = int("1000")

x == y                          # => True

x is y                          # Implementation-dependent


# Use identity to check for None.

result = None

result is None                  # => True


# =============================================================================
# 14. DECISIONS WITH IF, ELIF AND ELSE
# =============================================================================

# Conditional statements allow a program to choose which instructions
# to execute.


# -----------------------------------------------------------------------------
# 14.1 if
# -----------------------------------------------------------------------------

age = 20

if age >= 18:
    print("Adult")

# Adult


# When the condition is false, Python skips the indented block.

age = 15

if age >= 18:
    print("Adult")

# No output


# -----------------------------------------------------------------------------
# 14.2 if and else
# -----------------------------------------------------------------------------

age = 15

if age >= 18:
    print("Adult")
else:
    print("Minor")

# Minor


# Exactly one branch executes.


# -----------------------------------------------------------------------------
# 14.3 if, elif and else
# -----------------------------------------------------------------------------

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

grade                           # => 'B'


# Python selects the first matching branch.
# Later branches are skipped.


# An incorrectly ordered condition can prevent a branch from executing.

temperature = 25

if temperature > 10:
    description = "Warm"
elif temperature > 20:
    description = "Hot"
else:
    description = "Cold"

description                     # => 'Warm'


# Check the more restrictive condition first.

if temperature > 20:
    description = "Hot"
elif temperature > 10:
    description = "Warm"
else:
    description = "Cold"

description                     # => 'Hot'


# -----------------------------------------------------------------------------
# 14.4 Independent conditions
# -----------------------------------------------------------------------------

number = 60

if number > 10:
    print("Above 10")

if number > 50:
    print("Above 50")

# Above 10
# Above 50


# Independent if statements permit multiple blocks to execute.


# -----------------------------------------------------------------------------
# 14.5 Using truthiness
# -----------------------------------------------------------------------------

username = "Ada"

if username:
    print("Name provided")

# Name provided


items = []

if not items:
    print("No items")

# No items


price = None

if price is None:
    print("Missing price")


# Preserve a valid zero.

price = 0

if price is None:
    final_price = 100
else:
    final_price = price

final_price                     # => 0


# -----------------------------------------------------------------------------
# 14.6 Nested conditions
# -----------------------------------------------------------------------------

age = 25
has_ticket = True

if age >= 18:
    if has_ticket:
        print("Admission granted")
    else:
        print("Ticket required")
else:
    print("Minimum age is 18")

# Admission granted


# Conditions can sometimes be combined.

if age >= 18 and has_ticket:
    print("Admission granted")


# -----------------------------------------------------------------------------
# 14.7 Conditional expressions
# -----------------------------------------------------------------------------

# Conditional expressions select between two values.

age = 25

category = "adult" if age >= 18 else "child"

category                        # => 'adult'


number = 7

result = "even" if number % 2 == 0 else "odd"

result                          # => 'odd'


price = None

final_price = 100 if price is None else price

final_price                     # => 100


# Use a regular conditional statement when several instructions
# need to execute within a branch.


# =============================================================================
# 15. READING, CLEANING AND VALIDATING INPUT
# =============================================================================

# input() displays an optional prompt and reads a line of text.

# name = input("Enter your name: ")

# If the user enters Ada, the result is the string "Ada".


# input() produces a string even when the user enters digits.

# age = input("Age: ")

age = "25"

type(age)                       # => <class 'str'>


# age + 1                       # TypeError

age + "1"                       # => '251'

int(age) + 1                    # => 26


# An interactive conversion

# age = int(input("Age: "))


# -----------------------------------------------------------------------------
# 15.1 Cleaning input
# -----------------------------------------------------------------------------

# Simulate user input containing extra spaces.

raw_name = "   Alice   "

name = raw_name.strip()

name                            # => 'Alice'


# Combining input and cleaning

# name = input("Name: ").strip()


# -----------------------------------------------------------------------------
# 15.2 Boolean input
# -----------------------------------------------------------------------------

# Converting the word "False" using bool() gives True.

bool("False")                   # => True


# Normalize and interpret the text explicitly.

answer = "  YES  "

answer = answer.strip().casefold()

if answer in ("yes", "y", "true", "1"):
    confirmed = True
elif answer in ("no", "n", "false", "0"):
    confirmed = False
else:
    confirmed = None

confirmed                       # => True


# None represents an unrecognized response.


# -----------------------------------------------------------------------------
# 15.3 Numeric input
# -----------------------------------------------------------------------------

"42".isdigit()                  # => True

"42".isdecimal()                # => True

"42".isascii()                  # => True


"-42".isdigit()                 # => False

"3.14".isdigit()                # => False


# Unicode introduces additional considerations.

"²".isdigit()                   # => True

"²".isdecimal()                 # => False

# int("²")                      # ValueError


"٤".isdecimal()                 # => True

"٤".isascii()                   # => False

int("٤")                        # => 4


# Require ordinary ASCII decimal digits.

raw = "04"

if raw.isascii() and raw.isdecimal():
    quantity = int(raw)
else:
    quantity = None

quantity                        # => 4


# -----------------------------------------------------------------------------
# 15.4 Validating both spelling and value
# -----------------------------------------------------------------------------

# Suppose an order accepts one or two written digits.
# The resulting quantity must be between 1 and 8.

raw = "04"

if 1 <= len(raw) <= 2 and raw.isascii() and raw.isdecimal():
    quantity = int(raw)

    if not 1 <= quantity <= 8:
        quantity = None
else:
    quantity = None

quantity                        # => 4


# Input       Result
#
# "4"         4
# "04"        4
# "004"       None
# "+4"        None
# "0"         None
# "9"         None
# ""          None


# Validate the original spelling before converting when that spelling
# carries information that would disappear during conversion.

int("04")                       # => 4

int("004")                      # => 4


# =============================================================================
# 16. LISTS AND CHANGING DATA IN PLACE
# =============================================================================

# A list stores an ordered collection of objects.
#
# Lists support duplicate values and can be modified after creation.

numbers = [10, 20, 30]

names = ["Ada", "Grace", "Alan"]

empty = []


# A list can contain different types.

record = ["Ada", 25, True, None]


# -----------------------------------------------------------------------------
# 16.1 Creating lists
# -----------------------------------------------------------------------------

[]                              # => []

list()                          # => []

list("ABC")                     # => ['A', 'B', 'C']

list((1, 2, 3))                 # => [1, 2, 3]


# A list can span several lines.

customers = [
    "Ada",
    "Grace",
    "Alan",
]


# -----------------------------------------------------------------------------
# 16.2 Reading items
# -----------------------------------------------------------------------------

numbers = [10, 20, 30, 40, 50]

numbers[0]                      # => 10

numbers[2]                      # => 30

numbers[-1]                     # => 50

numbers[-2]                     # => 40


len(numbers)                    # => 5


# numbers[5]                    # IndexError


# List slicing follows the same basic rules as string slicing.

numbers[:3]                     # => [10, 20, 30]

numbers[2:]                     # => [30, 40, 50]

numbers[1:4]                    # => [20, 30, 40]

numbers[::-1]                   # => [50, 40, 30, 20, 10]


# -----------------------------------------------------------------------------
# 16.3 Modifying items
# -----------------------------------------------------------------------------

numbers = [10, 20, 30]

numbers[1] = 99

numbers                         # => [10, 99, 30]


numbers[-1] = 100

numbers                         # => [10, 99, 100]


# Unlike strings, lists are mutable.


# -----------------------------------------------------------------------------
# 16.4 Adding items with append()
# -----------------------------------------------------------------------------

names = ["Ada", "Grace"]

names.append("Alan")

names                           # => ['Ada', 'Grace', 'Alan']


# append() adds exactly one object.

numbers = [1, 2]

numbers.append([3, 4])

numbers                         # => [1, 2, [3, 4]]


# append() changes the list and returns None.

items = [1, 2]

result = items.append(3)

items                           # => [1, 2, 3]

result is None                  # => True


# Common mistake

# items = items.append(4)

# This would replace the name items with None.


# -----------------------------------------------------------------------------
# 16.5 Adding multiple items with extend()
# -----------------------------------------------------------------------------

numbers = [1, 2]

numbers.extend([3, 4])

numbers                         # => [1, 2, 3, 4]


letters = ["A"]

letters.extend("BC")

letters                         # => ['A', 'B', 'C']


# append() adds its argument as a single item.
# extend() adds the individual items obtained from its argument.


# -----------------------------------------------------------------------------
# 16.6 Removing items with pop()
# -----------------------------------------------------------------------------

numbers = [10, 20, 30]

last = numbers.pop()

last                            # => 30

numbers                         # => [10, 20]


first = numbers.pop(0)

first                           # => 10

numbers                         # => [20]


# [].pop()                      # IndexError


# -----------------------------------------------------------------------------
# 16.7 Combining lists
# -----------------------------------------------------------------------------

[1, 2] + [3, 4]

# => [1, 2, 3, 4]


[0] * 5

# => [0, 0, 0, 0, 0]


# Membership

20 in [10, 20, 30]              # => True

99 not in [10, 20, 30]          # => True


# -----------------------------------------------------------------------------
# 16.8 Shared references
# -----------------------------------------------------------------------------

first = [1, 2, 3]

second = first

second.append(4)

first                           # => [1, 2, 3, 4]

second                          # => [1, 2, 3, 4]


# Both names refer to the same list.
#
# Assigning a list to another name does not automatically copy it.


# A shallow copy creates a separate outer list.

first = [1, 2, 3]

second = first.copy()

second.append(4)

first                           # => [1, 2, 3]

second                          # => [1, 2, 3, 4]


# Nested mutable objects require additional care.
# Part 2 examines copying and aliasing in depth.


# =============================================================================
# 17. TUPLES, PACKING AND UNPACKING
# =============================================================================

# A tuple is an ordered collection whose items cannot be reassigned.

coordinates = (10, 20)

coordinates[0]                  # => 10

coordinates[1]                  # => 20


# coordinates[0] = 99           # TypeError


# Tuples are commonly used for small groups of related values.

location = (40.7128, -74.0060)

color = (255, 128, 0)

customer = ("Ada", 25)


# -----------------------------------------------------------------------------
# 17.1 Creating tuples
# -----------------------------------------------------------------------------

()                              # => ()

tuple()                         # => ()

tuple([1, 2, 3])                # => (1, 2, 3)


# The comma creates a nonempty tuple.

single = (42,)

type(single)                    # => <class 'tuple'>


ordinary_number = (42)

type(ordinary_number)           # => <class 'int'>


# Parentheses can also simply group an expression.

(5 + 3) * 2                    # => 16


# -----------------------------------------------------------------------------
# 17.2 Packing
# -----------------------------------------------------------------------------

person = "Ada", 25, "London"

person

# => ('Ada', 25, 'London')


# -----------------------------------------------------------------------------
# 17.3 Unpacking
# -----------------------------------------------------------------------------

name, age, city = person

name                            # => 'Ada'

age                             # => 25

city                            # => 'London'


# The number of target names must match the number of values.

# a, b = (1, 2, 3)              # ValueError

# a, b, c = (1, 2)              # ValueError


# Unpacking also works with lists.

x, y = [10, 20]

x                               # => 10

y                               # => 20


# Practical examples

hours, minutes = divmod(125, 60)

hours                           # => 2

minutes                         # => 5


key, separator, value = "name=Ada".partition("=")

key                             # => 'name'

separator                       # => '='

value                           # => 'Ada'


# =============================================================================
# 18. DICTIONARIES AND RECORDS
# =============================================================================

# A dictionary associates keys with values.
#
# Lists use integer positions to locate items.
# Dictionaries allow us to locate values using meaningful keys.

customer = {
    "name": "Ada",
    "age": 25,
    "city": "London",
    "active": True,
}


# -----------------------------------------------------------------------------
# 18.1 Reading values
# -----------------------------------------------------------------------------

customer["name"]                # => 'Ada'

customer["age"]                 # => 25

customer["active"]              # => True


# A missing key raises KeyError.

# customer["email"]             # KeyError


# get() allows a missing key to produce a default value.

customer.get("email")           # => None

customer.get("email", "Unknown")

# => 'Unknown'


# An existing key keeps its value even when the value is falsy.

record = {"price": 0}

record.get("price", 100)        # => 0


# -----------------------------------------------------------------------------
# 18.2 Adding and updating values
# -----------------------------------------------------------------------------

customer["email"] = "ada@example.com"

customer["email"]               # => 'ada@example.com'


customer["age"] = 26

customer["age"]                 # => 26


# Remove a field.

del customer["city"]


# -----------------------------------------------------------------------------
# 18.3 Checking membership
# -----------------------------------------------------------------------------

"name" in customer              # => True

"city" in customer              # => False

"Ada" in customer               # => False


# Dictionary membership checks keys.


# Check the values explicitly.

"Ada" in customer.values()

# => True


# -----------------------------------------------------------------------------
# 18.4 Keys, values and items
# -----------------------------------------------------------------------------

prices = {
    "adult": 1250,
    "child": 750,
    "student": 1000,
}

list(prices.keys())

# => ['adult', 'child', 'student']


list(prices.values())

# => [1250, 750, 1000]


list(prices.items())

# => [('adult', 1250), ('child', 750), ('student', 1000)]


# -----------------------------------------------------------------------------
# 18.5 Dictionary keys
# -----------------------------------------------------------------------------

# Keys must be hashable.
# Strings, integers and many tuples make suitable keys.

by_id = {
    1001: "Ada",
    1002: "Grace",
}

by_id[1001]                     # => 'Ada'


# Lists cannot serve as dictionary keys.

# invalid = {[1, 2]: "value"}   # TypeError


# A key can appear only once in a dictionary.
# Later assignments replace earlier values.

example = {
    "name": "Ada",
    "name": "Grace",
}

example                         # => {'name': 'Grace'}


# -----------------------------------------------------------------------------
# 18.6 Dictionary insertion order
# -----------------------------------------------------------------------------

record = {}

record["first"] = 1
record["second"] = 2
record["third"] = 3

list(record)

# => ['first', 'second', 'third']


# Updating a value preserves the key's position.

record["second"] = 200

list(record)

# => ['first', 'second', 'third']


# Deleting and reinserting moves the key to the end.

del record["first"]

record["first"] = 100

list(record)

# => ['second', 'third', 'first']


# =============================================================================
# 19. SETS, UNIQUENESS AND MEMBERSHIP
# =============================================================================

# A set contains unique, hashable elements.
#
# Sets are particularly useful when membership and uniqueness matter.

numbers = {1, 2, 3}

numbers                         # Contains 1, 2 and 3


# Duplicate values are eliminated.

numbers = {1, 2, 2, 3, 3, 3}

len(numbers)                    # => 3


# Sets do not provide positional indexing.

# numbers[0]                    # TypeError


# -----------------------------------------------------------------------------
# 19.1 Creating sets
# -----------------------------------------------------------------------------

empty_set = set()

type(empty_set)                 # => <class 'set'>


# Empty braces create a dictionary.

empty_dictionary = {}

type(empty_dictionary)          # => <class 'dict'>


# Convert a list into a set.

names = ["Ada", "Grace", "Ada", "Alan"]

unique_names = set(names)

len(unique_names)               # => 3


# Set iteration order is unspecified.
# Sort the result when predictable display order is required.

sorted(unique_names)

# => ['Ada', 'Alan', 'Grace']


# -----------------------------------------------------------------------------
# 19.2 Adding elements
# -----------------------------------------------------------------------------

visited = set()

visited.add("A1")
visited.add("A2")
visited.add("A1")

len(visited)                    # => 2

"A1" in visited                 # => True

"A3" in visited                 # => False


# -----------------------------------------------------------------------------
# 19.3 Practical membership checks
# -----------------------------------------------------------------------------

occupied_seats = {"A1", "A2", "B4"}

requested_seat = "A2"

if requested_seat in occupied_seats:
    print("Seat occupied")
else:
    print("Seat available")

# Seat occupied


# Part 2 covers union, intersection, difference, symmetric difference,
# frozen sets and the complete public set method inventory.


# =============================================================================
# 20. CHOOSING A COLLECTION
# =============================================================================

# The correct data structure depends on the operations required.


# A list preserves order and duplicates.

purchase_history = [
    "adult",
    "child",
    "adult",
]

len(purchase_history)           # => 3


# A tuple represents a fixed group of related values.

seat_position = ("B", 12)

row, number = seat_position

row                             # => 'B'

number                          # => 12


# A dictionary associates descriptive keys with values.

ticket_prices = {
    "adult": 1250,
    "child": 750,
}

ticket_prices["adult"]          # => 1250


# A set tracks unique items.

sold_seats = {"A1", "A2", "A3"}

"A2" in sold_seats              # => True


# -----------------------------------------------------------------------------
# 20.1 Combining different collections
# -----------------------------------------------------------------------------

customers = [
    {"name": "Ada", "age": 25},
    {"name": "Grace", "age": 30},
]

customers[0]                    # => {'name': 'Ada', 'age': 25}

customers[0]["name"]            # => 'Ada'


# A dictionary can also contain collections.

booking = {
    "customer": "Ada",
    "seats": ["A1", "A2"],
    "paid": True,
}

booking["seats"][0]             # => 'A1'


# Each collection has a different purpose.
#
# list     Ordered items that may change
# tuple    Fixed positions containing related values
# dict     Relationships between keys and values
# set      Unique items and membership checks


# =============================================================================
# 21. REPEATING WORK WITH FOR, RANGE AND WHILE
# =============================================================================

# A loop executes instructions repeatedly.
#
# Consider displaying three names.

print("Ada")
print("Grace")
print("Alan")


# A loop lets us describe the operation once.

names = ["Ada", "Grace", "Alan"]

for name in names:
    print(name)

# Ada
# Grace
# Alan


# Each iteration assigns the next item to name and executes
# the indented instructions.


# -----------------------------------------------------------------------------
# 21.1 Iterating over different types
# -----------------------------------------------------------------------------

for letter in "ABC":
    print(letter)

# A
# B
# C


for number in (10, 20, 30):
    print(number)

# 10
# 20
# 30


# A value that can supply items for iteration is called an iterable.
#
# Strings, lists, tuples, dictionaries, sets and ranges are examples
# of iterables.


# -----------------------------------------------------------------------------
# 21.2 range()
# -----------------------------------------------------------------------------

# range() describes a sequence of integers.

list(range(5))

# => [0, 1, 2, 3, 4]


list(range(1, 6))

# => [1, 2, 3, 4, 5]


list(range(0, 10, 2))

# => [0, 2, 4, 6, 8]


list(range(5, 0, -1))

# => [5, 4, 3, 2, 1]


# The stopping value is excluded.

list(range(3, 3))               # => []

list(range(5, 0))               # => []


# range(0, 10, 0)               # ValueError


# Repeat an instruction five times.

for number in range(5):
    print(number)

# 0
# 1
# 2
# 3
# 4


# When the individual number is unimportant, _ is conventional.

for _ in range(3):
    print("Hello")

# Hello
# Hello
# Hello


# -----------------------------------------------------------------------------
# 21.3 Accumulating results
# -----------------------------------------------------------------------------

prices = [1250, 750, 1250]

total = 0

for price in prices:
    total += price

total                           # => 3250


# First iteration
# total = 0 + 1250
#
# Second iteration
# total = 1250 + 750
#
# Third iteration
# total = 2000 + 1250


# Counting matching items

ages = [12, 25, 17, 40, 18]

adult_count = 0

for age in ages:
    if age >= 18:
        adult_count += 1

adult_count                     # => 3


# Building a new list

numbers = [1, 2, 3, 4]

squares = []

for number in numbers:
    squares.append(number ** 2)

squares                         # => [1, 4, 9, 16]


# -----------------------------------------------------------------------------
# 21.4 Iterating over dictionaries
# -----------------------------------------------------------------------------

customer = {
    "name": "Ada",
    "age": 25,
}

for key in customer:
    print(key)

# name
# age


for value in customer.values():
    print(value)

# Ada
# 25


for key, value in customer.items():
    print(key, value)

# name Ada
# age 25


# -----------------------------------------------------------------------------
# 21.5 while loops
# -----------------------------------------------------------------------------

# A while loop repeats while its condition remains truthy.

count = 1

while count <= 5:
    print(count)
    count += 1

# 1
# 2
# 3
# 4
# 5


count                           # => 6


# Countdown

remaining = 3

while remaining > 0:
    print(remaining)
    remaining -= 1

# 3
# 2
# 1


# A loop whose condition never becomes false can run indefinitely.

# count = 1
#
# while count <= 5:
#     print(count)


# The missing increment prevents the condition from changing.


# =============================================================================
# 22. NESTED LOOPS, BREAK, CONTINUE AND PASS
# =============================================================================

# -----------------------------------------------------------------------------
# 22.1 Nested loops
# -----------------------------------------------------------------------------

for row in ["A", "B"]:
    for number in range(1, 4):
        print(f"{row}{number}")

# A1
# A2
# A3
# B1
# B2
# B3


# Every iteration of the outer loop runs the inner loop.


# -----------------------------------------------------------------------------
# 22.2 break
# -----------------------------------------------------------------------------

# break immediately exits the nearest enclosing loop.

numbers = [10, 20, 30, 40]

for number in numbers:
    if number == 30:
        break

    print(number)

# 10
# 20


# Searching for the first available seat

seats = ["A1", "A2", "A3", "A4"]

occupied = {"A1", "A2"}

available = None

for seat in seats:
    if seat not in occupied:
        available = seat
        break

available                       # => 'A3'


# -----------------------------------------------------------------------------
# 22.3 continue
# -----------------------------------------------------------------------------

# continue skips the rest of the current iteration.

for number in range(1, 6):
    if number == 3:
        continue

    print(number)

# 1
# 2
# 4
# 5


# Ignore empty records.

records = ["Ada", "", "Grace", "   ", "Alan"]

clean_records = []

for record in records:
    record = record.strip()

    if not record:
        continue

    clean_records.append(record)

clean_records

# => ['Ada', 'Grace', 'Alan']


# -----------------------------------------------------------------------------
# 22.4 pass
# -----------------------------------------------------------------------------

# pass is a statement that performs no action.
#
# It can occupy a position where Python requires a statement.

if True:
    pass


# pass does not skip the remaining instructions in an iteration.

for number in range(3):
    if number == 1:
        pass

    print(number)

# 0
# 1
# 2


# -----------------------------------------------------------------------------
# 22.5 Intentional infinite loops with break
# -----------------------------------------------------------------------------

attempts = ["", "invalid", "yes"]

position = 0

while True:
    answer = attempts[position]
    position += 1

    if answer in ("yes", "no"):
        break

answer                          # => 'yes'


# Interactive equivalent
#
# while True:
#     answer = input("Continue? ").strip().casefold()
#
#     if answer in ("yes", "no"):
#         break


# -----------------------------------------------------------------------------
# 22.6 Modifying a collection during iteration
# -----------------------------------------------------------------------------

# Changing the length of a list while iterating over it can cause
# items to be skipped.

numbers = [1, 2, 3, 4, 5, 6]

odd_numbers = []

for number in numbers:
    if number % 2 != 0:
        odd_numbers.append(number)

odd_numbers                     # => [1, 3, 5]


# Building a separate result makes the iteration predictable.


# =============================================================================
# 23. NUMBERING AND PAIRING ITEMS
# =============================================================================

# -----------------------------------------------------------------------------
# 23.1 enumerate()
# -----------------------------------------------------------------------------

# enumerate() supplies a counter alongside each item.

names = ["Ada", "Grace", "Alan"]

for index, name in enumerate(names):
    print(index, name)

# 0 Ada
# 1 Grace
# 2 Alan


# Choose a different starting number.

for number, name in enumerate(names, start=1):
    print(f"{number}. {name}")

# 1. Ada
# 2. Grace
# 3. Alan


list(enumerate(["A", "B", "C"]))

# => [(0, 'A'), (1, 'B'), (2, 'C')]


# This is useful when reporting which input line contains an error.

records = ["Ada", "", "Grace"]

for line_number, record in enumerate(records, start=1):
    if not record:
        print(f"Missing name on line {line_number}")

# Missing name on line 2


# -----------------------------------------------------------------------------
# 23.2 zip()
# -----------------------------------------------------------------------------

# zip() combines corresponding items from multiple iterables.

names = ["Ada", "Grace", "Alan"]

ages = [25, 30, 35]

for name, age in zip(names, ages):
    print(f"{name} is {age}")

# Ada is 25
# Grace is 30
# Alan is 35


list(zip(["A", "B"], [1, 2]))

# => [('A', 1), ('B', 2)]


# By default, zip() stops when the shortest input ends.

list(zip(["A", "B", "C"], [1, 2]))

# => [('A', 1), ('B', 2)]


# strict=True can detect uneven lengths.

# list(zip(["A", "B", "C"], [1, 2], strict=True))

# ValueError


# The validation occurs as zip() produces its items.
# Part 5 explains this behavior through lazy evaluation.


# -----------------------------------------------------------------------------
# 23.3 Preserving unmatched items
# -----------------------------------------------------------------------------

from itertools import zip_longest

list(zip_longest(["A", "B", "C"], [1, 2]))

# => [('A', 1), ('B', 2), ('C', None)]


list(zip_longest(["A", "B", "C"], [1, 2], fillvalue=0))

# => [('A', 1), ('B', 2), ('C', 0)]


# =============================================================================
# 24. COUNTING, TOTALING AND CHECKING GROUPS OF VALUES
# =============================================================================

# Python provides built-in functions for many common collection tasks.


# -----------------------------------------------------------------------------
# 24.1 len()
# -----------------------------------------------------------------------------

len([10, 20, 30])               # => 3

len("Python")                   # => 6

len({"a": 1, "b": 2})           # => 2

len([])                         # => 0


# -----------------------------------------------------------------------------
# 24.2 sum()
# -----------------------------------------------------------------------------

sum([10, 20, 30])               # => 60

sum((1, 2, 3))                  # => 6

sum([])                         # => 0


# Specify a starting value.

sum([1, 2, 3], 10)              # => 16


# Calculate an average.

scores = [80, 90, 100]

average = sum(scores) / len(scores)

average                         # => 90.0


# Guard against an empty collection.

scores = []

average = sum(scores) / len(scores) if scores else None

average                         # => None


# -----------------------------------------------------------------------------
# 24.3 min() and max()
# -----------------------------------------------------------------------------

numbers = [15, 2, 30, 8]

min(numbers)                    # => 2

max(numbers)                    # => 30


min(10, 20, 5)                  # => 5

max(10, 20, 5)                  # => 20


# An empty iterable normally produces an error.

# min([])                       # ValueError

# max([])                       # ValueError


# Supply a default for an empty iterable.

min([], default=0)              # => 0

max([], default=None)           # => None


# Compare items using a particular property.

words = ["apple", "cat", "elephant"]

min(words, key=len)             # => 'cat'

max(words, key=len)             # => 'elephant'


# key=len tells Python to compare the lengths.
# The result is an original word from the input.


# -----------------------------------------------------------------------------
# 24.4 all()
# -----------------------------------------------------------------------------

# all() checks whether every item is truthy.

all([True, True, True])         # => True

all([True, False, True])        # => False

all([1, 2, 3])                  # => True

all([1, 0, 3])                  # => False


# Every required field must have a value.

name = "Ada"
email = "ada@example.com"
city = "London"

all([name, email, city])        # => True


# An empty iterable contains no failing item.

all([])                         # => True


# -----------------------------------------------------------------------------
# 24.5 any()
# -----------------------------------------------------------------------------

# any() checks whether at least one item is truthy.

any([False, False, True])       # => True

any([False, False])             # => False

any([0, 0, 1])                  # => True

any([])                         # => False


# Determine whether a user has any access permission.

permissions = [False, True, False]

any(permissions)                # => True


# =============================================================================
# 25. BUILDING LISTS WITH COMPREHENSIONS
# =============================================================================

# A list comprehension provides a compact way to build a list
# from an iterable.


# -----------------------------------------------------------------------------
# 25.1 Transforming items
# -----------------------------------------------------------------------------

numbers = [1, 2, 3, 4, 5]


# Ordinary loop

squares = []

for number in numbers:
    squares.append(number ** 2)

squares                         # => [1, 4, 9, 16, 25]


# Equivalent list comprehension

squares = [number ** 2 for number in numbers]

squares                         # => [1, 4, 9, 16, 25]


# General form
#
# [expression for item in iterable]


# Convert prices from dollars to cents for whole-dollar inputs.

prices = [10, 20, 30]

cents = [price * 100 for price in prices]

cents                           # => [1000, 2000, 3000]


# Convert names to uppercase.

names = ["Ada", "Grace", "Alan"]

uppercase_names = [name.upper() for name in names]

uppercase_names

# => ['ADA', 'GRACE', 'ALAN']


# -----------------------------------------------------------------------------
# 25.2 Filtering items
# -----------------------------------------------------------------------------

numbers = [1, 2, 3, 4, 5, 6]


# Ordinary loop

even_numbers = []

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

even_numbers                    # => [2, 4, 6]


# List comprehension

even_numbers = [
    number
    for number in numbers
    if number % 2 == 0
]

even_numbers                    # => [2, 4, 6]


# Transform and filter simultaneously.

even_squares = [
    number ** 2
    for number in numbers
    if number % 2 == 0
]

even_squares                    # => [4, 16, 36]


# -----------------------------------------------------------------------------
# 25.3 Cleaning text records
# -----------------------------------------------------------------------------

raw_names = [
    "  Ada ",
    "",
    " GRACE ",
    "   ",
    "alan",
]

clean_names = [
    name.strip().title()
    for name in raw_names
    if name.strip()
]

clean_names

# => ['Ada', 'Grace', 'Alan']


# Use ordinary loops when the processing requires several complicated
# instructions or multiple independent decisions.


# =============================================================================
# 26. LISTS OF DICTIONARIES AND NESTED DATA
# =============================================================================

# Lists of dictionaries appear frequently in applications.
#
# Database records, API responses and imported CSV rows often use
# a similar structure.

students = [
    {"name": "Ada", "score": 90},
    {"name": "Grace", "score": 95},
    {"name": "Alan", "score": 80},
]


# -----------------------------------------------------------------------------
# 26.1 Accessing nested values
# -----------------------------------------------------------------------------

students[0]

# => {'name': 'Ada', 'score': 90}


students[0]["name"]             # => 'Ada'

students[1]["score"]            # => 95


# First access a list position.
# Then access a key inside the selected dictionary.


# -----------------------------------------------------------------------------
# 26.2 Extracting information
# -----------------------------------------------------------------------------

names = [student["name"] for student in students]

names

# => ['Ada', 'Grace', 'Alan']


scores = [student["score"] for student in students]

scores

# => [90, 95, 80]


average = sum(scores) / len(scores)

round(average, 2)               # => 88.33


# -----------------------------------------------------------------------------
# 26.3 Filtering records
# -----------------------------------------------------------------------------

high_scores = [
    student["name"]
    for student in students
    if student["score"] >= 90
]

high_scores

# => ['Ada', 'Grace']


# -----------------------------------------------------------------------------
# 26.4 Creating a lookup dictionary
# -----------------------------------------------------------------------------

by_name = {}

for student in students:
    by_name[student["name"]] = student


by_name["Grace"]["score"]       # => 95


# Both collections refer to the same dictionary for Grace.

by_name["Grace"] is students[1]

# => True


by_name["Grace"]["score"] = 100

students[1]["score"]            # => 100


# The extracted scores list still contains the original numbers.

scores                          # => [90, 95, 80]


# Recalculate the scores to obtain the current values.

scores = [student["score"] for student in students]

scores                          # => [90, 100, 80]


# -----------------------------------------------------------------------------
# 26.5 Combining collections in a sales report
# -----------------------------------------------------------------------------

sales = [
    {"customer": "Ada", "cents": 1250, "cancelled": False},
    {"customer": "Jo",  "cents": 750,  "cancelled": True},
    {"customer": "Ada", "cents": 750,  "cancelled": False},
    {"customer": "Sam", "cents": 1250, "cancelled": False},
]


# Keep completed sales.

active_sales = [
    sale
    for sale in sales
    if not sale["cancelled"]
]


# Extract their prices.

amounts = [sale["cents"] for sale in active_sales]


# Count unique customers.

customers = set()

for sale in active_sales:
    customers.add(sale["customer"])


len(sales)                      # => 4

len(active_sales)               # => 3

len(customers)                  # => 2

sum(amounts)                    # => 3250


# Ada made two purchases. Both purchases contribute to revenue,
# while the unique customer count includes Ada once.

dollars, cents = divmod(sum(amounts), 100)

print(f"{len(active_sales)} sales to {len(customers)} customers")
print(f"Revenue \${dollars}.{cents:02d}")

# 3 sales to 2 customers
# Revenue $32.50


# =============================================================================
# 27. DEFINING FUNCTIONS AND RETURNING VALUES
# =============================================================================

# A function gives a name to a reusable sequence of instructions.
#
# Functions allow us to organize programs, avoid repetition and
# separate complicated operations into smaller pieces.


# Suppose two parts of a program need to clean seat labels.

first_seat = "  a1 ".strip().upper()

second_seat = " b2 ".strip().upper()


# Place the shared operation inside a function.

def clean_seat(label):
    return label.strip().upper()


clean_seat("  a1 ")             # => 'A1'

clean_seat(" b2 ")              # => 'B2'


# def              Begins a function definition
# clean_seat       Function name
# label            Parameter
# return           Sends a result back to the caller


# -----------------------------------------------------------------------------
# 27.1 Defining and calling functions
# -----------------------------------------------------------------------------

def greet():
    print("Hello!")


greet()
greet()

# Hello!
# Hello!


# Python creates the function when it executes the definition.
# The indented instructions run when the function is called.


# -----------------------------------------------------------------------------
# 27.2 Parameters and arguments
# -----------------------------------------------------------------------------

def greet_person(name):
    print(f"Hello, {name}!")


greet_person("Ada")

# Hello, Ada!


greet_person("Grace")

# Hello, Grace!


# A parameter is a name in a function definition.
# An argument is a value supplied during a function call.


# -----------------------------------------------------------------------------
# 27.3 Returning values
# -----------------------------------------------------------------------------

def add(a, b):
    return a + b


result = add(10, 20)

result                          # => 30


# Returned values can participate in further calculations.

add(10, 20) * 2                 # => 60


# Functions can call other functions.

def double(number):
    return number * 2


double(add(3, 4))               # => 14


# -----------------------------------------------------------------------------
# 27.4 Printing and returning
# -----------------------------------------------------------------------------

def display_total(price, quantity):
    print(price * quantity)


result = display_total(10, 3)

# 30

result is None                  # => True


# The function displayed 30 and returned None.

# result + 5                    # TypeError


def calculate_total(price, quantity):
    return price * quantity


result = calculate_total(10, 3)

result                          # => 30

result + 5                      # => 35


# Returning a value allows the caller to decide how to use it.


# -----------------------------------------------------------------------------
# 27.5 Functions without an explicit return
# -----------------------------------------------------------------------------

def say_hello():
    print("Hello")


result = say_hello()

# Hello

result is None                  # => True


# A function that reaches its end returns None implicitly.


# -----------------------------------------------------------------------------
# 27.6 Returning multiple values
# -----------------------------------------------------------------------------

def divide_with_remainder(a, b):
    quotient = a // b
    remainder = a % b

    return quotient, remainder


divide_with_remainder(17, 5)

# => (3, 2)


quotient, remainder = divide_with_remainder(17, 5)

quotient                        # => 3

remainder                       # => 2


# The comma packs the two results into a tuple.


# -----------------------------------------------------------------------------
# 27.7 Returning collections
# -----------------------------------------------------------------------------

def create_customer(name, age):
    return {
        "name": name,
        "age": age,
        "active": True,
    }


customer = create_customer("Ada", 25)

customer

# => {'name': 'Ada', 'age': 25, 'active': True}


customer["name"]                # => 'Ada'


# =============================================================================
# 28. ARGUMENTS, LOCAL NAMES AND EARLY RETURNS
# =============================================================================

# -----------------------------------------------------------------------------
# 28.1 Positional arguments
# -----------------------------------------------------------------------------

def describe_person(name, age):
    return f"{name} is {age} years old."


describe_person("Ada", 25)

# => 'Ada is 25 years old.'


# Positional arguments are associated with parameters in order.


# -----------------------------------------------------------------------------
# 28.2 Keyword arguments
# -----------------------------------------------------------------------------

describe_person(name="Ada", age=25)

# => 'Ada is 25 years old.'


describe_person(age=25, name="Ada")

# => 'Ada is 25 years old.'


# Positional and keyword arguments can be combined.

describe_person("Ada", age=25)


# Invalid calls

# describe_person("Ada")               # TypeError

# describe_person("Ada", 25, 30)       # TypeError

# describe_person("Ada", name="Joe")   # TypeError

# describe_person(name="Ada", 25)      # SyntaxError


# -----------------------------------------------------------------------------
# 28.3 Default arguments
# -----------------------------------------------------------------------------

def greet_user(name, greeting="Hello"):
    return f"{greeting}, {name}!"


greet_user("Ada")

# => 'Hello, Ada!'


greet_user("Ada", "Welcome")

# => 'Welcome, Ada!'


greet_user("Ada", greeting="Good morning")

# => 'Good morning, Ada!'


# Multiple defaults

def calculate_price(price, quantity=1, discount=0):
    return price * quantity - discount


calculate_price(100)                    # => 100

calculate_price(100, 3)                 # => 300

calculate_price(100, 3, 50)             # => 250

calculate_price(100, discount=20)       # => 80


# Part 2 explains when Python evaluates default arguments and why
# mutable defaults require special attention.


# -----------------------------------------------------------------------------
# 28.4 Local variables
# -----------------------------------------------------------------------------

def calculate_area(width, height):
    area = width * height
    return area


calculate_area(5, 4)            # => 20


# The name area belongs to the function's local scope.

# area                          # NameError, if no outer area exists


# A local name can have the same spelling as an outside name.

name = "Outside"


def example():
    name = "Inside"
    return name


example()                       # => 'Inside'

name                            # => 'Outside'


# -----------------------------------------------------------------------------
# 28.5 Early returns
# -----------------------------------------------------------------------------

# return immediately exits a function.

def divide(a, b):
    if b == 0:
        return None

    return a / b


divide(10, 2)                   # => 5.0

divide(10, 0)                   # => None


# Early returns are useful for rejecting invalid input before
# performing the main calculation.


def ticket_price(category, quantity):
    if quantity < 1:
        return None

    if quantity > 8:
        return None

    if category == "adult":
        return quantity * 1250

    if category == "child":
        return quantity * 750

    return None


ticket_price("adult", 2)        # => 2500

ticket_price("child", 3)        # => 2250

ticket_price("adult", 0)        # => None

ticket_price("unknown", 2)      # => None


# -----------------------------------------------------------------------------
# 28.6 Docstrings
# -----------------------------------------------------------------------------

# A docstring describes the purpose and behavior of a function.

def to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


to_fahrenheit(0)                # => 32.0

to_fahrenheit(100)              # => 212.0


to_fahrenheit.__doc__

# => 'Convert a temperature from Celsius to Fahrenheit.'


# help(to_fahrenheit)


# =============================================================================
# 29. FUNCTIONS, METHODS AND ATTRIBUTES
# =============================================================================

# Python programs frequently use these three related concepts.


# -----------------------------------------------------------------------------
# 29.1 Functions
# -----------------------------------------------------------------------------

# A function can be called using its name and parentheses.

len("Python")                   # => 6

abs(-42)                        # => 42

round(3.14159, 2)               # => 3.14


# -----------------------------------------------------------------------------
# 29.2 Methods
# -----------------------------------------------------------------------------

# A method is a callable operation accessed through an object.

word = "Python"

word.upper()                    # => 'PYTHON'

word.lower()                    # => 'python'

word.replace("P", "J")          # => 'Jython'


# The dot accesses an attribute belonging to the object.
# Parentheses call the resulting method.

word.upper                      # Bound method

word.upper()                    # => 'PYTHON'


# Different types provide different methods.

items = []

items.append("Ada")

items                           # => ['Ada']


# "Hello".append("!")           # AttributeError


# -----------------------------------------------------------------------------
# 29.3 Attributes
# -----------------------------------------------------------------------------

# Some attributes directly provide information about an object.

number = 42

number.real                     # => 42

number.imag                     # => 0


# The call parentheses are unnecessary for these numeric attributes.


# -----------------------------------------------------------------------------
# 29.4 Method chaining
# -----------------------------------------------------------------------------

text = "   HELLO WORLD   "

result = text.strip().lower().replace(" ", "-")

result                          # => 'hello-world'


# Expanded equivalent

step_1 = text.strip()

step_2 = step_1.lower()

step_3 = step_2.replace(" ", "-")

step_1                          # => 'HELLO WORLD'

step_2                          # => 'hello world'

step_3                          # => 'hello-world'


# Each operation works with the result produced by the previous one.


# =============================================================================
# 30. IMPORTING STANDARD-LIBRARY MODULES
# =============================================================================

# A module is a reusable unit of Python code.
#
# Python includes a large standard library containing modules for
# mathematics, dates, files, networking, data formats and other tasks.


# -----------------------------------------------------------------------------
# 30.1 Importing an entire module
# -----------------------------------------------------------------------------

import math

math.sqrt(25)                   # => 5.0

math.sqrt(81)                   # => 9.0

math.pi                         # => 3.141592653589793


# math.pi is a numeric constant.
# math.sqrt is a function provided by the module.


# -----------------------------------------------------------------------------
# 30.2 Importing individual names
# -----------------------------------------------------------------------------

from math import sqrt

sqrt(16)                        # => 4.0


from math import ceil, floor

ceil(3.2)                       # => 4

floor(3.8)                      # => 3


# ceil rounds toward positive infinity.
# floor rounds toward negative infinity.

ceil(-3.2)                      # => -3

floor(-3.2)                     # => -4


# -----------------------------------------------------------------------------
# 30.3 Import aliases
# -----------------------------------------------------------------------------

import math as m

m.sqrt(100)                     # => 10.0


# An alias provides a different local name for an imported object.


# -----------------------------------------------------------------------------
# 30.4 Practical module usage
# -----------------------------------------------------------------------------

# Determine the number of rows needed for 19 visitors when each
# row holds eight people.

visitors = 19

seats_per_row = 8

required_rows = math.ceil(visitors / seats_per_row)

required_rows                   # => 3


# -----------------------------------------------------------------------------
# 30.5 Import errors
# -----------------------------------------------------------------------------

# import nonexistent_python_module     # ModuleNotFoundError, if absent

# from math import squareroot          # ImportError

# math.squareroot(16)                  # AttributeError


# Avoid naming personal scripts after modules they need to import.
#
# A local file called json.py can interfere with importing Python's
# standard json module.


# =============================================================================
# 31. READING ERRORS AND TRACEBACKS
# =============================================================================

# Errors provide information about what prevented a program from
# completing an operation.


# -----------------------------------------------------------------------------
# 31.1 Syntax errors
# -----------------------------------------------------------------------------

# A syntax error means that Python cannot parse the source code.

# if True
#     print("Hello")

# SyntaxError


# The colon is missing.


# Another example

# def greet(name:
#     print(name)

# SyntaxError


# Incorrect indentation

# if True:
# print("Hello")

# IndentationError


# A syntax error prevents the affected source unit from executing.


# -----------------------------------------------------------------------------
# 31.2 Runtime exceptions
# -----------------------------------------------------------------------------

# Runtime exceptions occur while Python is executing valid syntax.

# 10 / 0                        # ZeroDivisionError

# int("hello")                  # ValueError

# "10" + 5                      # TypeError

# [1, 2][10]                    # IndexError

# {"a": 1}["b"]                 # KeyError

# missing_variable              # NameError

# None.upper()                  # AttributeError

# open("missing.txt")           # FileNotFoundError, if absent


# TypeError commonly indicates an incompatible type.

# len(42)                       # TypeError


# ValueError commonly indicates an unacceptable value of an
# otherwise appropriate type.

# int("forty-two")              # ValueError


# -----------------------------------------------------------------------------
# 31.3 Logical errors
# -----------------------------------------------------------------------------

# A program can execute successfully while producing an incorrect
# answer.

def average_wrong(numbers):
    return sum(numbers) / 2


average_wrong([10, 20, 30])     # => 30.0


# The calculation incorrectly assumes that every collection
# contains two values.


def average(numbers):
    if not numbers:
        return None

    return sum(numbers) / len(numbers)


average([10, 20, 30])           # => 20.0

average([])                     # => None


# -----------------------------------------------------------------------------
# 31.4 Understanding tracebacks
# -----------------------------------------------------------------------------

def convert_quantity(text):
    return int(text)


def process_order(text):
    quantity = convert_quantity(text)
    return quantity * 1250


process_order("3")              # => 3750


# process_order("four")


# A shortened traceback might look like this.
#
# Traceback (most recent call last):
#   File "orders.py", line 9, in <module>
#     process_order("four")
#   File "orders.py", line 6, in process_order
#     quantity = convert_quantity(text)
#   File "orders.py", line 2, in convert_quantity
#     return int(text)
# ValueError: invalid literal for int() with base 10: 'four'
#
# Start with the final line to identify the exception.
#
# The preceding entries show the sequence of function calls that
# led to the failing operation.


# =============================================================================
# 32. HANDLING EXPECTED FAILURES WITH TRY AND EXCEPT
# =============================================================================

# Some failures are expected during normal program use.
#
# A person may enter letters when a program expects an integer.
# A requested file may be missing.
# A downloaded document may contain invalid data.


# -----------------------------------------------------------------------------
# 32.1 Basic exception handling
# -----------------------------------------------------------------------------

text = "hello"

try:
    number = int(text)
except ValueError:
    number = None


number                          # => None


# Python first attempts the instructions in the try block.
#
# If int() raises ValueError, execution transfers to the matching
# except block.


# Successful conversion

text = "42"

try:
    number = int(text)
except ValueError:
    number = None


number                          # => 42


# -----------------------------------------------------------------------------
# 32.2 A reusable conversion function
# -----------------------------------------------------------------------------

def to_integer(text):
    try:
        return int(text)
    except ValueError:
        return None


to_integer("42")                # => 42

to_integer("abc")               # => None


# to_integer(None)              # TypeError


# ValueError and TypeError are distinct exception types.


# -----------------------------------------------------------------------------
# 32.3 Handling multiple exception types
# -----------------------------------------------------------------------------

def optional_integer(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


optional_integer("42")          # => 42

optional_integer("abc")         # => None

optional_integer(None)          # => None


# Conversion accepts some values that an application may wish to reject.

optional_integer(2.9)           # => 2

optional_integer(True)          # => 1


# Keep conversion rules and application validation rules separate.


# Python 3.14 also allows multiple exception types without parentheses
# when no as clause is present.

try:
    int(None)
except ValueError, TypeError:
    print("Invalid integer")

# Invalid integer


# Parentheses are required when combining multiple exception types
# with an as clause.

try:
    int(None)
except (ValueError, TypeError) as error:
    print(type(error).__name__)

# TypeError


# -----------------------------------------------------------------------------
# 32.4 Processing several records
# -----------------------------------------------------------------------------

rows = ["2", "bad", "0", "4"]

accepted = []

rejected = []

for line_number, raw in enumerate(rows, start=1):
    try:
        count = int(raw)
    except ValueError:
        rejected.append((line_number, raw))
        continue

    if count < 1:
        rejected.append((line_number, raw))
        continue

    accepted.append(count)


accepted                        # => [2, 4]

rejected

# => [(2, 'bad'), (3, '0')]


sum(accepted)                   # => 6


# The second record failed conversion.
# The third record converted successfully but failed the business rule.


# =============================================================================
# 33. READING AND WRITING TEXT FILES
# =============================================================================

# A file allows information to survive after a program finishes.
#
# A path identifies the file.
#
# Opening the path gives Python a file object through which it
# can read or write data.


# -----------------------------------------------------------------------------
# 33.1 Writing a text file
# -----------------------------------------------------------------------------

from pathlib import Path
from tempfile import TemporaryDirectory


# TemporaryDirectory creates a temporary folder for these examples.
# The folder and its contents are removed when the outer block ends.

with TemporaryDirectory() as folder:
    path = Path(folder) / "names.txt"

    with open(path, "w", encoding="utf-8") as file:
        file.write("Ada\n")
        file.write("Grace\n")
        file.write("Alan\n")

    with open(path, "r", encoding="utf-8") as file:
        contents = file.read()

    print(contents, end="")

# Ada
# Grace
# Alan


# Common file modes
#
# "r"     Read an existing file
# "w"     Write a new file or truncate an existing file
# "a"     Append to the end of a file
# "x"     Create a file only when it does not already exist
#
# Opening an existing file with "w" replaces its previous contents.


# -----------------------------------------------------------------------------
# 33.2 Understanding with
# -----------------------------------------------------------------------------

# The with statement manages resource cleanup.
#
# When working with a file, leaving the with block closes the file,
# including when an exception interrupts the block.

with TemporaryDirectory() as folder:
    path = Path(folder) / "example.txt"

    with open(path, "w", encoding="utf-8") as file:
        file.write("Hello")

        file.closed             # => False

    file.closed                 # => True


# A with block does not introduce a new local variable scope.


# -----------------------------------------------------------------------------
# 33.3 Reading an entire file
# -----------------------------------------------------------------------------

with TemporaryDirectory() as folder:
    path = Path(folder) / "data.txt"

    with open(path, "w", encoding="utf-8") as file:
        file.write("Hello World")

    with open(path, encoding="utf-8") as file:
        text = file.read()

    text                        # => 'Hello World'


# Reading an entire file is convenient for small files.
#
# Processing large files incrementally can reduce memory consumption.


# -----------------------------------------------------------------------------
# 33.4 Reading a file one line at a time
# -----------------------------------------------------------------------------

with TemporaryDirectory() as folder:
    path = Path(folder) / "customers.txt"

    with open(path, "w", encoding="utf-8") as file:
        file.write("Ada\nGrace\nAlan\n")

    names = []

    with open(path, encoding="utf-8") as file:
        for line in file:
            names.append(line.strip())

    names                       # => ['Ada', 'Grace', 'Alan']


# -----------------------------------------------------------------------------
# 33.5 readline() and readlines()
# -----------------------------------------------------------------------------

with TemporaryDirectory() as folder:
    path = Path(folder) / "lines.txt"

    with open(path, "w", encoding="utf-8") as file:
        file.write("A\n\nB\n")

    with open(path, encoding="utf-8") as file:
        first = file.readline()
        second = file.readline()
        third = file.readline()
        fourth = file.readline()

    first                       # => 'A\n'
    second                      # => '\n'
    third                       # => 'B\n'
    fourth                      # => ''


# A blank line contains a newline character.
# An empty string from readline() indicates the end of the file.


# -----------------------------------------------------------------------------
# 33.6 Appending to a file
# -----------------------------------------------------------------------------

with TemporaryDirectory() as folder:
    path = Path(folder) / "events.txt"

    with open(path, "w", encoding="utf-8") as file:
        file.write("Started\n")

    with open(path, "a", encoding="utf-8") as file:
        file.write("Finished\n")

    with open(path, encoding="utf-8") as file:
        events = file.readlines()

    events

    # => ['Started\n', 'Finished\n']


# =============================================================================
# 34. SAVING AND LOADING DATA WITH JSON
# =============================================================================

# JSON is a text format commonly used to exchange structured data.
#
# It can represent objects, arrays, strings, numbers, Boolean values
# and null.
#
# JSON appears frequently in APIs, configuration files and applications
# that exchange data with one another.


import json


# -----------------------------------------------------------------------------
# 34.1 Python values and JSON values
# -----------------------------------------------------------------------------

# Python                  JSON
#
# dict                    object
# list                    array
# tuple                   array
# str                     string
# int                     number
# float                   number
# True                    true
# False                   false
# None                    null


customer = {
    "name": "Ada",
    "age": 25,
    "active": True,
    "email": None,
}


# -----------------------------------------------------------------------------
# 34.2 Serialization with json.dumps()
# -----------------------------------------------------------------------------

# Serialization converts data into a representation suitable for
# storage or transmission.

text = json.dumps(customer)

type(text)                      # => <class 'str'>


print(text)

# {"name": "Ada", "age": 25, "active": true, "email": null}


# -----------------------------------------------------------------------------
# 34.3 Deserialization with json.loads()
# -----------------------------------------------------------------------------

restored = json.loads(text)

restored == customer            # => True

restored["name"]                # => 'Ada'

restored["active"]              # => True

restored["email"] is None       # => True


json.loads("42")                # => 42

json.loads('"42"')              # => '42'

json.loads("true")              # => True

json.loads("null")              # => None


# A tuple becomes a JSON array.
# Reading the array creates a Python list.

json.loads(json.dumps((1, 2, 3)))

# => [1, 2, 3]


# Sets do not have a direct JSON representation.

# json.dumps({1, 2, 3})         # TypeError


# -----------------------------------------------------------------------------
# 34.4 Formatting JSON
# -----------------------------------------------------------------------------

booking = {
    "customer": "Ada",
    "seats": ["A1", "A2"],
    "paid": True,
    "discount": None,
    "total": 2500,
}

print(json.dumps(booking, indent=4))

# {
#     "customer": "Ada",
#     "seats": [
#         "A1",
#         "A2"
#     ],
#     "paid": true,
#     "discount": null,
#     "total": 2500
# }


# -----------------------------------------------------------------------------
# 34.5 Writing JSON to a file
# -----------------------------------------------------------------------------

with TemporaryDirectory() as folder:
    path = Path(folder) / "booking.json"

    with open(path, "w", encoding="utf-8") as file:
        json.dump(booking, file, indent=4)

    with open(path, encoding="utf-8") as file:
        loaded_booking = json.load(file)

    loaded_booking == booking   # => True


# dumps() produces a string.
# loads() reads a string.
#
# dump() writes to a file-like object.
# load() reads from a file-like object.


# -----------------------------------------------------------------------------
# 34.6 Invalid JSON
# -----------------------------------------------------------------------------

invalid_json = '{"name": "Ada",}'

try:
    data = json.loads(invalid_json)
except json.JSONDecodeError as error:
    print(f"Invalid JSON on line {error.lineno}")

# Invalid JSON on line 1


# JSON requires double-quoted strings and disallows trailing commas.
#
# Successful parsing establishes that the text has a readable format.
# Applications must still validate the resulting values and fields.


# =============================================================================
# 35. CHECKING RESULTS AND DEBUGGING A PROGRAM
# =============================================================================

# Debugging is the process of locating and correcting unexpected
# program behavior.


# -----------------------------------------------------------------------------
# 35.1 Inspecting intermediate values
# -----------------------------------------------------------------------------

quantity = "3"
unit_price = 5

total = quantity * unit_price

total                           # => '33333'


# The expected numeric answer was 15.
#
# Inspecting the values reveals that quantity contains a string.

print(f"{quantity=}, {unit_price=}")

# quantity='3', unit_price=5


print(type(quantity).__name__)

# str


# Convert the input before performing arithmetic.

quantity = int(quantity)

total = quantity * unit_price

total                           # => 15


# -----------------------------------------------------------------------------
# 35.2 Assertions
# -----------------------------------------------------------------------------

# assert expresses an expectation about the current program state.
#
# A successful assertion produces no output.

assert 2 + 3 == 5

assert total == 15

assert quantity > 0


# A failed assertion raises AssertionError.

# assert total == 100           # AssertionError


# Supply an explanatory message.

assert total == 15, "Incorrect total"


# -----------------------------------------------------------------------------
# 35.3 Assertions and input validation
# -----------------------------------------------------------------------------

# Python can omit assertions when running with optimization enabled.
#
# Required input validation must remain effective in those executions.

def split_order(items, count):
    if count < 0 or count > len(items):
        return None

    first = items[:count]

    remaining = items[count:]

    assert first + remaining == items

    return first, remaining


split_order(["A1", "A2", "A3"], 1)

# => (['A1'], ['A2', 'A3'])


split_order(["A1"], 2)

# => None


# -----------------------------------------------------------------------------
# 35.4 Checking boundaries
# -----------------------------------------------------------------------------

def group_discount(quantity):
    return 200 if quantity >= 4 else 0


assert group_discount(3) == 0

assert group_discount(4) == 200

assert group_discount(5) == 200


# The middle check would detect an incorrect condition of quantity > 4.
#
# The first and third checks would still pass.
#
# Carefully selected boundary values can reveal mistakes that ordinary
# examples overlook.


# =============================================================================
# 36. PUTTING THE PIECES TOGETHER
# =============================================================================

# These examples combine the concepts introduced throughout Part 1.


# -----------------------------------------------------------------------------
# 36.1 Even or odd
# -----------------------------------------------------------------------------

def even_or_odd(number):
    return "even" if number % 2 == 0 else "odd"


even_or_odd(10)                 # => 'even'

even_or_odd(7)                  # => 'odd'

even_or_odd(-3)                 # => 'odd'

even_or_odd(0)                  # => 'even'


# -----------------------------------------------------------------------------
# 36.2 Comparing numbers
# -----------------------------------------------------------------------------

def larger(a, b):
    if a >= b:
        return a

    return b


larger(5, 10)                   # => 10

larger(-5, -10)                 # => -5

larger(7, 7)                    # => 7


# -----------------------------------------------------------------------------
# 36.3 Leap years
# -----------------------------------------------------------------------------

# A Gregorian leap year is divisible by four.
#
# Century years are excluded unless they are divisible by 400.

def is_leap_year(year):
    if year % 400 == 0:
        return True

    if year % 100 == 0:
        return False

    return year % 4 == 0


is_leap_year(2024)              # => True

is_leap_year(2025)              # => False

is_leap_year(1900)              # => False

is_leap_year(2000)              # => True


# Equivalent Boolean expression

def leap_year_expression(year):
    return year % 400 == 0 or (
        year % 4 == 0 and year % 100 != 0
    )


# -----------------------------------------------------------------------------
# 36.4 Palindrome checker
# -----------------------------------------------------------------------------

# A palindrome reads the same forward and backward.
# This version ignores ordinary spaces and letter case.

def is_palindrome(text):
    cleaned = text.casefold().replace(" ", "")

    return cleaned == cleaned[::-1]


is_palindrome("racecar")        # => True

is_palindrome("Race Car")       # => True

is_palindrome("Python")         # => False

is_palindrome("")               # => True


# -----------------------------------------------------------------------------
# 36.5 Username validation
# -----------------------------------------------------------------------------

# The application requires 3 through 15 ASCII characters.
#
# The first character must be a letter.
# Later characters can be letters, digits or underscores.

def valid_username(name):
    if not 3 <= len(name) <= 15:
        return False

    if not name.isascii():
        return False

    if not name[0].isalpha():
        return False

    return name.isidentifier()


valid_username("Ada")           # => True

valid_username("user_123")      # => True

valid_username("123user")       # => False

valid_username("_user")         # => False

valid_username("x")             # => False

valid_username("")              # => False

valid_username("user-name")     # => False

valid_username("Zoë")           # => False


# The length check protects the subsequent name[0] access.


# -----------------------------------------------------------------------------
# 36.6 Creating a simple slug
# -----------------------------------------------------------------------------

def make_slug(text):
    return "-".join(text.lower().split())


make_slug("  Learn   Python Today  ")

# => 'learn-python-today'


make_slug("Python Programming Fundamentals")

# => 'python-programming-fundamentals'


# The function normalizes whitespace and capitalization.
# Punctuation remains unchanged.


# -----------------------------------------------------------------------------
# 36.7 Extracting a file extension
# -----------------------------------------------------------------------------

def extension(filename):
    stem, dot, suffix = filename.rpartition(".")

    if not dot or not stem or not suffix:
        return None

    return suffix


extension("report.pdf")         # => 'pdf'

extension("report.2026.csv")    # => 'csv'

extension("README")             # => None

extension("file.")              # => None

extension(".profile")           # => None


# -----------------------------------------------------------------------------
# 36.8 Parsing a key-value pair
# -----------------------------------------------------------------------------

def parse_setting(text):
    key, separator, value = text.partition("=")

    if not separator:
        return None

    key = key.strip()

    value = value.strip()

    if not key:
        return None

    return key, value


parse_setting("name=Ada")

# => ('name', 'Ada')


parse_setting(" age = 25 ")

# => ('age', '25')


parse_setting("equation=x=y")

# => ('equation', 'x=y')


parse_setting("empty=")

# => ('empty', '')


parse_setting("=invalid")       # => None

parse_setting("invalid")        # => None


# -----------------------------------------------------------------------------
# 36.9 Formatting durations
# -----------------------------------------------------------------------------

def format_duration(total_seconds):
    if total_seconds < 0:
        return None

    hours, remaining = divmod(total_seconds, 3600)

    minutes, seconds = divmod(remaining, 60)

    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


format_duration(0)              # => '00:00:00'

format_duration(59)             # => '00:00:59'

format_duration(60)             # => '00:01:00'

format_duration(3600)           # => '01:00:00'

format_duration(7325)           # => '02:02:05'

format_duration(-1)             # => None


# -----------------------------------------------------------------------------
# 36.10 Formatting money
# -----------------------------------------------------------------------------

def money(cents):
    sign = "-" if cents < 0 else ""

    dollars, remainder = divmod(abs(cents), 100)

    return f"{sign}\${dollars:,}.{remainder:02d}"


money(0)                        # => '$0.00'

money(5)                        # => '$0.05'

money(99)                       # => '$0.99'

money(100)                      # => '$1.00'

money(1250)                     # => '$12.50'

money(-1250)                    # => '-$12.50'

money(-5)                       # => '-$0.05'

money(123456789)                # => '$1,234,567.89'


# -----------------------------------------------------------------------------
# 36.11 Representing a byte as binary text
# -----------------------------------------------------------------------------

# An unsigned byte can represent values from 0 through 255.
#
# The b format code displays a number in base two.
# The 08 requests eight digits with leading zeros.

def binary_byte(number):
    if type(number) is not int:
        return None

    if not 0 <= number <= 255:
        return None

    return f"{number:08b}"


binary_byte(0)                  # => '00000000'

binary_byte(5)                  # => '00000101'

binary_byte(42)                 # => '00101010'

binary_byte(255)                # => '11111111'

binary_byte(256)                # => None

binary_byte(-1)                 # => None

binary_byte(True)               # => None


# Part 6 explains binary arithmetic, bytes and bitwise operators.


# -----------------------------------------------------------------------------
# 36.12 Four-operation calculator
# -----------------------------------------------------------------------------

def calculate(a, operator, b):
    if operator == "+":
        return a + b

    if operator == "-":
        return a - b

    if operator == "*":
        return a * b

    if operator == "/" and b != 0:
        return a / b

    return None


calculate(10, "+", 5)           # => 15

calculate(10, "-", 5)           # => 5

calculate(10, "*", 5)           # => 50

calculate(10, "/", 5)           # => 2.0

calculate(10, "/", 0)           # => None

calculate(10, "?", 5)           # => None

calculate(5, "-", 5)            # => 0


# -----------------------------------------------------------------------------
# 36.13 Observatory ticket calculator
# -----------------------------------------------------------------------------

# An observatory sells two categories of tickets.
#
# Adult ticket                 $12.50
# Child ticket                 $7.50
#
# Each order contains 1 through 8 tickets of the same category.
#
# Orders containing at least four tickets receive a single
# $2.00 discount.
#
# The program receives input in the format category:quantity.
#
# Surrounding whitespace and differences in capitalization
# are permitted.
#
# The quantity must contain one or two ASCII decimal digits.
#
# A valid order returns an integer number of cents.
# An invalid order returns None.


ADULT_PRICE = 1250

CHILD_PRICE = 750

GROUP_MINIMUM = 4

GROUP_DISCOUNT = 200


PRICES = {
    "adult": ADULT_PRICE,
    "child": CHILD_PRICE,
}


# Follow one order through every step.

order = "  ChILD : 04 "


# Step 1 — Separate the fields.

category, separator, quantity_text = order.partition(":")

category                            # => '  ChILD '

separator                           # => ':'

quantity_text                       # => ' 04 '


# Step 2 — Normalize the fields.

category = category.strip().casefold()

quantity_text = quantity_text.strip()

category                            # => 'child'

quantity_text                       # => '04'


# Step 3 — Validate the written quantity.

1 <= len(quantity_text) <= 2        # => True

quantity_text.isascii()             # => True

quantity_text.isdecimal()           # => True


# Step 4 — Convert the quantity.

quantity = int(quantity_text)

quantity                            # => 4

1 <= quantity <= 8                  # => True


# Step 5 — Look up the price.

unit_price = PRICES[category]

unit_price                          # => 750


# Step 6 — Calculate the subtotal.

subtotal = unit_price * quantity

subtotal                            # => 3000


# Step 7 — Determine the discount.

discount = GROUP_DISCOUNT if quantity >= GROUP_MINIMUM else 0

discount                            # => 200


# Step 8 — Calculate the final price.

total = subtotal - discount

total                               # => 2800

money(total)                        # => '$28.00'


# The customer purchased four child tickets.
#
# Four tickets at $7.50 each cost $30.00.
# The order qualifies for a $2.00 group discount.
# The final price is $28.00.


# -----------------------------------------------------------------------------
# 36.14 Separating input validation from pricing
# -----------------------------------------------------------------------------

# The observatory will also rent telescopes.
#
# Both ticket orders and telescope rentals use a label followed by
# a colon and an integer.
#
# A shared function can handle that part of the input format.

def parse_order(text, max_digits):
    """Return a normalized label and an integer, or None."""

    if not isinstance(text, str):
        return None

    label, separator, digits = text.partition(":")

    if not separator:
        return None

    label = label.strip().casefold()

    digits = digits.strip()

    if not label:
        return None

    if not 1 <= len(digits) <= max_digits:
        return None

    if not (digits.isascii() and digits.isdecimal()):
        return None

    return label, int(digits)


parse_order("  ChILD : 04 ", 2)

# => ('child', 4)


parse_order("adult:004", 2)         # => None

parse_order("scope:015", 3)         # => ('scope', 15)

parse_order(":3", 2)                # => None

parse_order("child:2:3", 2)         # => None


# The shared parser only understands the written format.

parse_order("robot:7", 2)           # => ('robot', 7)

parse_order("adult:0", 2)           # => ('adult', 0)


# A separate function applies the ticket-specific rules.

def parse_ticket(text):
    parsed = parse_order(text, max_digits=2)

    if parsed is None:
        return None

    category, quantity = parsed

    if category not in PRICES:
        return None

    if not 1 <= quantity <= 8:
        return None

    return category, quantity


parse_ticket("adult:2")             # => ('adult', 2)

parse_ticket("robot:7")             # => None

parse_ticket("adult:0")             # => None


# Finally, calculate the actual price.

def ticket_total(order):
    """Return the ticket charge in cents, or None."""

    parsed = parse_ticket(order)

    if parsed is None:
        return None

    category, quantity = parsed

    total = PRICES[category] * quantity

    if quantity >= GROUP_MINIMUM:
        total -= GROUP_DISCOUNT

    return total


# Valid orders

ticket_total("adult:1")             # => 1250

ticket_total("adult:2")             # => 2500

ticket_total("child:3")             # => 2250

ticket_total("child:4")             # => 2800

ticket_total("adult:4")             # => 4800

ticket_total("adult:8")             # => 9800

ticket_total("  ChILD : 04 ")       # => 2800

ticket_total("ADULT:02")            # => 2500


# Missing or unrecognized fields

ticket_total("")                    # => None

ticket_total("adult")               # => None

ticket_total("adult:")              # => None

ticket_total(":2")                  # => None

ticket_total("robot:3")             # => None


# Invalid quantities

ticket_total("adult:0")             # => None

ticket_total("adult:9")             # => None

ticket_total("adult:004")           # => None

ticket_total("adult:-1")            # => None

ticket_total("adult:+2")            # => None

ticket_total("adult:2.5")           # => None

ticket_total("adult:2:3")           # => None

ticket_total("adult:²")             # => None

ticket_total("adult:٤")             # => None


# Displaying the result

order = "adult:3"

amount = ticket_total(order)

if amount is None:
    print("Invalid order.")
else:
    print(f"Total {money(amount)}")

# Total $37.50


# Interactive version
#
# order = input("Enter an order: ")
# amount = ticket_total(order)
#
# if amount is None:
#     print("Invalid order.")
# else:
#     print(f"Total {money(amount)}")


# -----------------------------------------------------------------------------
# 36.15 Changing the pricing policy
# -----------------------------------------------------------------------------

# Suppose a new promotion offers a discount of 50 cents PER TICKET
# for orders containing at least five tickets.
#
# The original input validation remains exactly the same.

def promotional_total(order):
    parsed = parse_ticket(order)

    if parsed is None:
        return None

    category, quantity = parsed

    total = PRICES[category] * quantity

    if quantity >= 5:
        total -= 50 * quantity

    return total


promotional_total("child:4")        # => 3000

promotional_total("child:5")        # => 3500

promotional_total("adult:8")        # => 9600


# Compare the two policies.

ticket_total("child:4")             # => 2800

promotional_total("child:4")        # => 3000


ticket_total("child:5")             # => 3550

promotional_total("child:5")        # => 3500


# Reusing parse_ticket() keeps both pricing functions consistent
# when handling invalid input.


# -----------------------------------------------------------------------------
# 36.16 Telescope rental calculator
# -----------------------------------------------------------------------------

# Telescope rentals use the input format scope:minutes.
#
# Valid duration         1 through 180 minutes
# Price                  $3.50 per started 15-minute block
# Maximum written digits 3
#
# A rental lasting 15 minutes costs $3.50.
# A rental lasting 16 minutes costs $7.00.


# Examine the relationship between completed blocks and extra minutes.

divmod(15, 15)                      # => (1, 0)

divmod(16, 15)                      # => (1, 1)

divmod(29, 15)                      # => (1, 14)

divmod(30, 15)                      # => (2, 0)


# The quotient counts complete blocks.
# A nonzero remainder means an additional block has started.

def rental_total(order):
    parsed = parse_order(order, max_digits=3)

    if parsed is None:
        return None

    label, minutes = parsed

    if label != "scope":
        return None

    if not 1 <= minutes <= 180:
        return None

    blocks, extra_minutes = divmod(minutes, 15)

    if extra_minutes:
        blocks += 1

    return blocks * 350


rental_total("scope:1")             # => 350

rental_total("scope:15")            # => 350

rental_total("scope:16")            # => 700

rental_total("scope:30")            # => 700

rental_total("scope:31")            # => 1050

rental_total("scope:180")           # => 4200

rental_total(" SCOPE : 015 ")       # => 350


rental_total("scope:0")             # => None

rental_total("scope:181")           # => None

rental_total("scope:-1")            # => None

rental_total("scope:1.5")           # => None

rental_total("camera:15")           # => None

rental_total("scope:")              # => None

rental_total("")                    # => None


# There is also a compact formula for the number of started blocks.

(1 + 14) // 15                     # => 1

(15 + 14) // 15                    # => 1

(16 + 14) // 15                    # => 2


# Check that both calculations agree for every valid duration.

for minutes in range(1, 181):
    expected = ((minutes + 14) // 15) * 350

    assert rental_total(f"scope:{minutes}") == expected


# -----------------------------------------------------------------------------
# 36.17 Processing multiple ticket orders
# -----------------------------------------------------------------------------

# The observatory receives five orders.
# Each order occupies one line.

orders = [
    "adult:2",
    "  ChILD : 04 ",
    "adult:0",
    "robot:3",
    "child:1",
]


# A useful report should preserve valid orders, identify invalid
# orders and calculate the total revenue.


def summarize_orders(orders):
    accepted = []
    rejected = []

    total_cents = 0

    for line_number, order in enumerate(orders, start=1):
        amount = ticket_total(order)

        if amount is None:
            rejected.append({
                "line": line_number,
                "order": order,
            })

            continue

        accepted.append({
            "line": line_number,
            "order": order,
            "cents": amount,
        })

        total_cents += amount

    return {
        "accepted": accepted,
        "rejected": rejected,
        "total_cents": total_cents,
    }


report = summarize_orders(orders)


len(report["accepted"])             # => 3

len(report["rejected"])             # => 2

report["total_cents"]               # => 6050


report["accepted"][0]

# => {'line': 1, 'order': 'adult:2', 'cents': 2500}


report["rejected"][0]

# => {'line': 3, 'order': 'adult:0'}


report["rejected"][1]

# => {'line': 4, 'order': 'robot:3'}


# The individual amounts

amounts = [
    row["cents"]
    for row in report["accepted"]
]

amounts                             # => [2500, 2800, 750]


sum(amounts)                        # => 6050


# The first order contributes $25.00.
# The second order contributes $28.00.
# The third and fourth orders are invalid.
# The fifth order contributes $7.50.


# Check two properties of the report.

assert sum(amounts) == report["total_cents"]

assert (
    len(report["accepted"])
    + len(report["rejected"])
    == len(orders)
)


# Empty input

empty_report = summarize_orders([])

empty_report["accepted"]            # => []

empty_report["rejected"]            # => []

empty_report["total_cents"]         # => 0


# Entirely invalid input

invalid_report = summarize_orders([
    "adult:0",
    "child:9",
])

invalid_report["total_cents"]       # => 0

len(invalid_report["rejected"])     # => 2


# Both reports produce zero revenue.
# The rejected records explain the different circumstances.


# -----------------------------------------------------------------------------
# 36.18 Displaying a complete receipt
# -----------------------------------------------------------------------------

def print_receipt(report):
    for row in report["accepted"]:
        print(f"Line {row['line']}  {money(row['cents'])}")

    for row in report["rejected"]:
        print(f"Line {row['line']}  Invalid order {row['order']!r}")

    print(f"Revenue {money(report['total_cents'])}")


print_receipt(report)

# Line 1  $25.00
# Line 2  $28.00
# Line 5  $7.50
# Line 3  Invalid order 'adult:0'
# Line 4  Invalid order 'robot:3'
# Revenue $60.50


# -----------------------------------------------------------------------------
# 36.19 Reading orders from a file and saving a JSON report
# -----------------------------------------------------------------------------

# The existing summarize_orders() function accepts a list of strings.
# A text file containing one order per line can supply those strings.
#
# The existing pricing functions require no changes.


import json

from pathlib import Path

from tempfile import TemporaryDirectory


with TemporaryDirectory() as folder:
    input_path = Path(folder) / "orders.txt"

    output_path = Path(folder) / "report.json"


    # Create the example input file.

    with open(input_path, "w", encoding="utf-8") as destination:
        for order in orders:
            print(order, file=destination)


    # Read the orders back.

    with open(input_path, encoding="utf-8") as source:
        lines = source.read().splitlines()


    # Process and validate every order.

    saved_report = summarize_orders(lines)


    # Store the complete report as JSON.

    with open(output_path, "w", encoding="utf-8") as destination:
        json.dump(
            saved_report,
            destination,
            indent=2,
            ensure_ascii=False,
        )


    # Open the saved report again.

    with open(output_path, encoding="utf-8") as source:
        loaded_report = json.load(source)


    # Verify the contents that were actually saved.

    assert lines == orders

    assert loaded_report == report


    # Display the final results.

    print("Accepted", len(loaded_report["accepted"]))

    print("Rejected", len(loaded_report["rejected"]))

    print("Revenue", money(loaded_report["total_cents"]))


# Accepted 3
# Rejected 2
# Revenue $60.50


# The temporary files have been removed.
# The loaded dictionary remains available in memory.

loaded_report["total_cents"]        # => 6050


# =============================================================================
# HOW THE FINAL EXAMPLE FITS TOGETHER
# =============================================================================
#
# Input
#
#     orders.txt
#
#         |
#         v
#
#     Read individual lines
#
#         |
#         v
#
#     summarize_orders()
#
#         |
#         +---- ticket_total()
#         |          |
#         |          +---- parse_ticket()
#         |          |          |
#         |          |          +---- parse_order()
#         |          |
#         |          +---- Look up price
#         |          |
#         |          +---- Apply discount
#         |
#         +---- Collect accepted orders
#         |
#         +---- Collect rejected orders
#         |
#         +---- Calculate revenue
#
#         |
#         v
#
#     Report dictionary
#
#         |
#         +---- print_receipt()
#         |
#         +---- json.dump()
#
#                    |
#                    v
#
#               report.json
#
#
# Each function has a specific responsibility.
#
# parse_order()         Understand the written format
# parse_ticket()        Enforce the ticket rules
# ticket_total()        Calculate the charge
# rental_total()        Calculate telescope rental charges
# money()               Format integer cents for display
# summarize_orders()    Process a collection of orders
# print_receipt()       Present the results
#
# The same ticket calculator works with individual strings, interactive
# input, lists of records and files.
#
# Separating these responsibilities allows us to change one behavior
# while preserving the others.
#
# =============================================================================
# END OF PART 1 OF 8 — EVERYDAY PYTHON FUNDAMENTALS
# =============================================================================
#
# PART 2 — WORKING EFFECTIVELY WITH DATA AND FUNCTIONS
#
# References and object identity
# Mutation, aliasing and copying
# Advanced indexing and slicing
# Complete core collection method inventories
# Dictionary views and hashing
# Advanced comprehensions
# Sorting and grouping records
# Unicode and complete string methods
# Advanced formatting
# Function signatures and argument binding
# Scope, callbacks and lambda expressions
# Specialized collections
# Practical data-processing patterns
#
# The observatory will begin tracking individual seats, customers,
# reservations and waiting lists.
#
# =============================================================================
