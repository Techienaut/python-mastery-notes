# =============================================================================
# PYTHON IN SIX PARTS
# =============================================================================
# Python 3.14 | Learn by example
#
# Read examples individually, from top to bottom.
# => indicates a result.
# Error examples are intentional.
# Each part builds on the previous parts.
#
# =============================================================================
# THE SIX-PART CURRICULUM
# =============================================================================

# PART 1 — Language foundations
# Syntax, expressions, variables, assignment, objects, types, operators,
# int, float, complex, bool, None, str, conversions, Unicode, formatting,
# every numeric and string method, comparisons, conditionals and input.

# PART 2 — Data structures and control flow
# list, tuple, range, slice, dict, dictionary views, set, frozenset,
# bytes, bytearray, memoryview, every associated method and operation,
# mutability, copying, hashing, unpacking, loops, comprehensions,
# pattern matching, sorting, searching, algorithms and complexity.
# collections, array, heapq, bisect, stacks, queues and trees.

# PART 3 — Functions and functional programming
# Functions, arguments, parameters, scope, namespaces, recursion,
# lambdas, closures, decorators, iterables, iterators, generators,
# lazy evaluation, functional programming, itertools, functools,
# operator, modules, imports, packages and program organization.

# PART 4 — Object-oriented programming and the Python data model
# Classes, instances, inheritance, composition, polymorphism, super,
# properties, descriptors, dataclasses, enums, ABCs, protocols,
# special methods, operator overloading, metaclasses, introspection,
# type annotations, generics, typing and runtime object behavior.

# PART 5 — The standard library and real-world programming
# Exceptions, context managers, files, paths, encoding, serialization,
# JSON, CSV, regex, dates, mathematics, databases, HTTP, APIs,
# command-line programs, subprocesses, logging, debugging, testing,
# security, configuration and application architecture.

# PART 6 — Advanced Python and professional development
# Async programming, concurrency, threading, multiprocessing, scheduling,
# memory management, garbage collection, the GIL, Python internals,
# bytecode, optimization, profiling, environments, dependencies,
# packaging, distribution, deployment and a comprehensive capstone.

# Across all six parts
# All 71 built-in functions and constructors.
# All core built-in data structures and their public methods.
# The language's operators, keywords, statements and special protocols.
# Relevant syntax restrictions, exceptions, edge cases and common traps.


# =============================================================================
# PART 1 OF 6 — PYTHON FOUNDATIONS
# =============================================================================


# =============================================================================
# 1. YOUR FIRST EXPRESSIONS
# =============================================================================

# Start Python in a terminal with python3 or py.
# In the interactive interpreter, expressions display their results.

42                  # => 42
3.14                # => 3.14
"Hello"             # => 'Hello'

1 + 2               # => 3
10 - 4              # => 6
3 * 5               # => 15
10 / 2              # => 5.0

"Hello" + " World" # => 'Hello World'
"Hi" * 3            # => 'HiHiHi'

# A script uses print() to display results.

print("Hello, world!")   # Hello, world!
print(42)                # 42
print(1 + 2)             # 3
print("Hi" * 3)          # HiHiHi

# !! Expressions produce values.
# !! Statements perform instructions.

2 + 3               # Expression
x = 2 + 3           # Assignment statement
print(x)            # Function call used as a statement


# =============================================================================
# 2. BASIC SYNTAX
# =============================================================================

# Everything after # outside a string is a comment.

42                  # This is a comment
"# Hello"           # => '# Hello'

# Python is case-sensitive.

python = 1
Python = 2
PYTHON = 3

python              # => 1
Python              # => 2
PYTHON              # => 3

# Statements normally occupy separate lines.

x = 10
y = 20

# !! Multiple simple statements can share a line.

x = 10; y = 20; print(x + y)     # 30

# Expressions can continue inside parentheses.

total = (
    10
    + 20
    + 30
)

total               # => 60

# !! Explicit line continuation.

total = 10 + \
        20 + \
        30

# A continuation backslash must be the final character on its line.
# Even trailing spaces or a comment after it are invalid.

# !! Parentheses allow inline comments.

total = (
    10      # First item
    + 20    # Second item
    + 30    # Third item
)

# Parentheses also control evaluation order.

2 + 3 * 4           # => 14
(2 + 3) * 4         # => 20


# =============================================================================
# 3. LITERALS AND BUILT-IN TYPES
# =============================================================================

# A literal directly represents a value in source code.

42                  # Integer
3.14                # Floating-point number
4j                  # Imaginary number
"Python"            # String
True                # Boolean
False               # Boolean
None                # Absence of a value

# !! type() returns the type of an object.

type(42)            # => <class 'int'>
type(3.14)          # => <class 'float'>
type(4j)            # => <class 'complex'>
type("Python")      # => <class 'str'>
type(True)          # => <class 'bool'>
type(False)         # => <class 'bool'>
type(None)          # => <class 'NoneType'>

# ! Preview of the collection types covered in Part 2.

type([1, 2, 3])             # => <class 'list'>
type((1, 2, 3))             # => <class 'tuple'>
type({"name": "Ada"})       # => <class 'dict'>
type({1, 2, 3})             # => <class 'set'>
type(frozenset({1, 2}))     # => <class 'frozenset'>
type(range(5))              # => <class 'range'>
type(slice(1, 5))           # => <class 'slice'>
type(b"abc")                # => <class 'bytes'>
type(bytearray(b"abc"))     # => <class 'bytearray'>
type(memoryview(b"abc"))    # => <class 'memoryview'>

# ! Everything in Python is an object.

type(int)           # => <class 'type'>
type(str)           # => <class 'type'>
type(type)          # => <class 'type'>


# =============================================================================
# 4. VARIABLES AND ASSIGNMENT
# =============================================================================

# Assignment binds a name to an object.

name = "Ada"
age = 25
height = 1.75
is_student = True

name                # => 'Ada'
age                 # => 25
height              # => 1.75
is_student          # => True

# Evaluate the right side first, then assign.

x = 10
x = x + 5

x                   # => 15

# Python is dynamically typed.

x = 100
type(x)             # => <class 'int'>

x = "Hello"
type(x)             # => <class 'str'>

x = False
type(x)             # => <class 'bool'>

# Previously calculated values do not automatically update.

price = 10
quantity = 3
total = price * quantity

total               # => 30

quantity = 5
total               # => 30

total = price * quantity
total               # => 50


# -----------------------------------------------------------------------------
# 4.1 Identifier rules
# -----------------------------------------------------------------------------

name = "Ada"
first_name = "Ada"
name2 = "Ada"
_name = "Ada"
__name = "Ada"
NAME = "Ada"
_ = 100

# Unicode identifiers are supported.
## [annot] supports virtually all unicode (eg chinese, etc) EXCEPT emoji (no matter what position).

π = 3.14159
café = "Coffee"
年龄 = 25

π                   # => 3.14159

# Invalid identifiers

# 2name = "Ada"         # SyntaxError
# first-name = "Ada"    # SyntaxError
# first name = "Ada"    # SyntaxError
# class = "Ada"         # SyntaxError
# True = 10             # SyntaxError
# None = 10             # SyntaxError
# __debug__ = False     # SyntaxError

# Python normalizes identifiers using Unicode NFKC.
## [annot] Conceptually, it makes certain characters that have the same underlying meaning but different representations identical.
### eg A and A (if they are different chars but essentially the same)

K = 100
K                       # => 100

# Naming conventions

user_name = "Ada"       # Ordinary variable
MAX_USERS = 100         # Constant by convention
_internal = 42          # Internal use by convention

# Constants are still assignable.

MAX_USERS = 200
MAX_USERS               # => 200


# -----------------------------------------------------------------------------
# 4.2 Keywords
# -----------------------------------------------------------------------------

# import makes a module available.

import keyword

keyword.kwlist          # All reserved keywords

# False    None      True      and       as
# assert   async     await     break     class
# continue def       del       elif      else
# except   finally   for       from      global
# if       import    in        is        lambda
# nonlocal not       or        pass      raise
# return   try       while     with      yield

keyword.iskeyword("class")      # => True
keyword.iskeyword("name")       # => False
keyword.iskeyword("True")       # => True
keyword.iskeyword("true")       # => False

# Soft keywords have special meaning only in certain contexts.

keyword.softkwlist              # => ['_', 'case', 'match', 'type']

keyword.issoftkeyword("match")  # => True
keyword.issoftkeyword("case")   # => True

match = 10          # Valid
case = 20           # Valid

# Avoid hiding existing built-ins.

# print = 100
# print("Hello")        # TypeError, int object is not callable
# del print             # Removes the binding in this scope


# -----------------------------------------------------------------------------
# 4.3 Multiple assignment
# -----------------------------------------------------------------------------

a, b = 10, 20

a                       # => 10
b                       # => 20

a, b, c = 1, 2, 3

a                       # => 1
b                       # => 2
c                       # => 3

# The comma creates a nonempty tuple.

(42)                    # => 42
(42,)                   # => (42,)
42,                     # => (42,)

type((42))              # => <class 'int'>
type((42,))             # => <class 'tuple'>

# Swap variables.

a = 10
b = 20

a, b = b, a

a                       # => 20
b                       # => 10

# The entire right side is evaluated before assignment.

x = 5
y = 10

x, y = y, x + y

x                       # => 10
y                       # => 15

# Chained assignment

a = b = c = 100

a                       # => 100
b                       # => 100
c                       # => 100

# Unpacking requires matching quantities.

# a, b = 1, 2, 3        # ValueError, too many values
# a, b = 1,             # ValueError, insufficient values
# a, b = 1              # TypeError, int is not iterable

# Starred unpacking collects remaining values in a list.

first, *middle, last = 1, 2, 3, 4, 5

first                   # => 1
middle                  # => [2, 3, 4]
last                    # => 5

first, *rest = 1, 2

first                   # => 1
rest                    # => [2]

first, *rest = (1,)

rest                    # => []

# *a, *b = 1, 2, 3      # SyntaxError, two starred targets
# *a = 1, 2, 3          # SyntaxError, needs a sequence target

*a, = 1, 2, 3

a                       # => [1, 2, 3]


# -----------------------------------------------------------------------------
# 4.4 Deleting a name
# -----------------------------------------------------------------------------

x = 42
y = x

del x

# x                     # NameError
y                       # => 42

# del removes a binding. Other references remain valid.


# =============================================================================
# 5. FUNCTIONS, METHODS AND ATTRIBUTES
# =============================================================================

# A function is called with parentheses.

print("Hello")          # Hello
len("Python")           # => 6
abs(-10)                # => 10

# Arguments are inputs to a function.

pow(2, 3)               # => 8
round(3.14159, 2)       # => 3.14

# Calls can be nested.

len(str(12345))         # => 5
abs(int("-42"))         # => 42
print(len("Python"))    # 6

# Inner calls are evaluated before their result is used.

str(12345)              # => '12345'
len("12345")            # => 5

# A method is called through an object.

"python".upper()        # => 'PYTHON'
"PYTHON".lower()        # => 'python'

word = "python"

word.upper()            # => 'PYTHON'
word.capitalize()       # => 'Python'

# An attribute can be accessed without calling it.

number = 10

number.real             # => 10
number.imag             # => 0

# Referencing a method and calling it are different operations.

word.upper              # => Bound method object
word.upper()            # => 'PYTHON'

uppercase = word.upper

uppercase()             # => 'PYTHON'

# Functions are objects too.

display = print

display("Hello")        # Hello


# -----------------------------------------------------------------------------
# 5.1 Positional and keyword arguments
# -----------------------------------------------------------------------------

print("A", "B", "C")                    # A B C

print("A", "B", "C", sep="-")           # A-B-C

print("A", "B", "C", sep="")            # ABC

print("A", "B", "C", sep="\n")

# A
# B
# C

print("Hello", end=" ")
print("World")

# Hello World

print(2026, 1, 15, sep="/")             # 2026/1/15

print("Loading...", flush=True)

print()                                 # Blank line

# A trailing comma in a call is allowed.

print(
    "Hello",
    "World",
    sep=", ",
)                                       # Hello, World

# Ordinary positional arguments precede keyword arguments.

# print(sep="-", "A", "B")              # SyntaxError
# print("A", sep="-", sep=":")          # SyntaxError
# print("A", sep=123)                   # TypeError

# Some functions permit only positional arguments.

len("Python")                           # => 6

# len(obj="Python")                     # TypeError


# -----------------------------------------------------------------------------
# 5.2 Inspecting objects
# -----------------------------------------------------------------------------

type("hello")                           # => <class 'str'>

isinstance(42, int)                     # => True
isinstance(42, float)                   # => False
isinstance(42, (int, float))            # => True
isinstance(3.14, int | float)           # => True

dir(str)                                # Names available on str
dir(42)                                 # Names available on an integer

help(str.upper)                         # Method documentation
help(int)                               # Type documentation
help(print)                             # Function documentation

# Attribute names are case-sensitive.

"hello".upper()                         # => 'HELLO'

# "hello".Upper()                       # AttributeError
# 42.upper()                            # SyntaxError
# (42).upper()                          # AttributeError


# =============================================================================
# 6. INTEGERS — int
# =============================================================================

0
42
-42
+42

1_000                   # => 1000
1_000_000               # => 1000000
1_2_3                   # => 123

# Integers support arbitrary precision, subject to resources.

2 ** 100
# => 1267650600228229401496703205376

10 ** 100               # One followed by 100 zeros

# Decimal integer literals cannot have leading zeros before nonzero digits.

0                       # => 0
00                      # => 0
000                     # => 0
0_0                     # => 0

# 007                   # SyntaxError
# 0123                  # SyntaxError
# 1__000                # SyntaxError
# 100_                  # SyntaxError

_100 = 42               # Valid identifier
_100                    # => 42


# -----------------------------------------------------------------------------
# 6.1 Number bases
# -----------------------------------------------------------------------------

# Decimal — base 10

10                      # => 10
255                     # => 255

# Binary — base 2

0b0                     # => 0
0b1                     # => 1
0b10                    # => 2
0b1010                  # => 10
0B1010                  # => 10
0b1111_1111             # => 255

# Octal — base 8

0o10                    # => 8
0O17                    # => 15
0o377                   # => 255

# Hexadecimal — base 16

0xA                     # => 10
0xF                     # => 15
0xFF                    # => 255
0Xff                    # => 255
0xCA_FE                 # => 51966

# One underscore immediately after the prefix is permitted.

0b_1010                 # => 10
0o_17                   # => 15
0x_FF                   # => 255

# 0b102                 # SyntaxError
# 0o89                  # SyntaxError
# 0xGG                  # SyntaxError
# 0x__FF                # SyntaxError

# These represent the same integer.

255 == 0b11111111 == 0o377 == 0xFF    # => True


# -----------------------------------------------------------------------------
# 6.2 Converting integers to other bases
# -----------------------------------------------------------------------------

bin(10)                 # => '0b1010'
oct(10)                 # => '0o12'
hex(10)                 # => '0xa'

bin(255)                # => '0b11111111'
oct(255)                # => '0o377'
hex(255)                # => '0xff'

bin(-10)                # => '-0b1010'
hex(-255)               # => '-0xff'

format(255, "b")        # => '11111111'
format(255, "o")        # => '377'
format(255, "x")        # => 'ff'
format(255, "X")        # => 'FF'

format(5, "08b")        # => '00000101'
format(255, "#x")       # => '0xff'


# -----------------------------------------------------------------------------
# 6.3 Constructing integers
# -----------------------------------------------------------------------------

int()                   # => 0
int(42)                 # => 42
int("42")               # => 42
int("+42")              # => 42
int("-42")              # => -42
int("   42  ")          # => 42
int("0042")             # => 42
int("1_000")            # => 1000

int(3.99)               # => 3
int(-3.99)              # => -3

int(True)               # => 1
int(False)              # => 0

int("1010", 2)          # => 10
int("12", 8)            # => 10
int("A", 16)            # => 10
int("FF", 16)           # => 255
int("z", 36)            # => 35

# Base 0 recognizes prefixes.

int("0b1010", 0)        # => 10
int("0o12", 0)          # => 10
int("0xFF", 0)          # => 255
int("42", 0)            # => 42

# Explicit bases must be 0 or between 2 and 36.

# int("010", 0)         # ValueError
# int("10", 1)          # ValueError
# int("10", 37)         # ValueError
# int("2", 2)           # ValueError
# int("3.14")           # ValueError
# int("")               # ValueError
# int(None)             # TypeError
# int(10, 2)            # TypeError

int(float("3.14"))      # => 3


# =============================================================================
# 7. ARITHMETIC OPERATORS
# =============================================================================

# Addition

10 + 3                  # => 13

# Subtraction

10 - 3                  # => 7

# Multiplication

10 * 3                  # => 30

# True division

10 / 3                  # => 3.3333333333333335
10 / 2                  # => 5.0
type(10 / 2)            # => <class 'float'>

# Floor division

10 // 3                 # => 3
10 // 2                 # => 5
10.0 // 3               # => 3.0

# Modulo

10 % 3                  # => 1
10 % 2                  # => 0

# Exponentiation

2 ** 3                  # => 8
2 ** 10                 # => 1024
2 ** 0                  # => 1
0 ** 0                  # => 1
2 ** -1                 # => 0.5
2 ** -3                 # => 0.125
9 ** 0.5                # => 3.0

# Unary positive and negative

+10                     # => 10
-10                     # => -10
--10                    # => 10
---10                   # => -10

# Division by zero

# 10 / 0                # ZeroDivisionError
# 10 // 0               # ZeroDivisionError
# 10 % 0                # ZeroDivisionError
# 0 ** -1               # ZeroDivisionError


# -----------------------------------------------------------------------------
# 7.1 Negative division and modulo
# -----------------------------------------------------------------------------

7 // 3                  # => 2
-7 // 3                 # => -3
7 // -3                 # => -3
-7 // -3                # => 2

7 % 3                   # => 1
-7 % 3                  # => 2
7 % -3                  # => -2
-7 % -3                 # => -1

# // rounds down toward negative infinity.
# A nonzero integer remainder has the divisor's sign.

int(-7 / 3)             # => -2
-7 // 3                 # => -3

# For integers, a == (a // b) * b + a % b.

-7 == (-7 // 3) * 3 + (-7 % 3)    # => True


# -----------------------------------------------------------------------------
# 7.2 divmod()
# -----------------------------------------------------------------------------

divmod(17, 5)           # => (3, 2)
divmod(-17, 5)          # => (-4, 3)

quotient, remainder = divmod(17, 5)

quotient                # => 3
remainder               # => 2

# Convert seconds into hours, minutes and seconds.

seconds = 7325

hours, remaining = divmod(seconds, 3600)
minutes, seconds = divmod(remaining, 60)

hours                   # => 2
minutes                 # => 2
seconds                 # => 5


# -----------------------------------------------------------------------------
# 7.3 abs(), pow() and round()
# -----------------------------------------------------------------------------

abs(10)                 # => 10
abs(-10)                # => 10
abs(-3.5)               # => 3.5

pow(2, 3)               # => 8
pow(2, 10)              # => 1024
pow(2, -2)              # => 0.25

pow(2, 5, 7)            # => 4
(2 ** 5) % 7            # => 4

round(3.2)              # => 3
round(3.8)              # => 4
round(3.14159, 2)       # => 3.14
round(1234, -1)         # => 1230
round(1234, -2)         # => 1200

# Exact halfway cases round to the nearest even result.

round(0.5)              # => 0
round(1.5)              # => 2
round(2.5)              # => 2
round(3.5)              # => 4
round(-2.5)             # => -2


# -----------------------------------------------------------------------------
# 7.4 Arithmetic precedence
# -----------------------------------------------------------------------------

2 + 3 * 4               # => 14
(2 + 3) * 4             # => 20

10 - 3 - 2              # => 5
10 - (3 - 2)            # => 9

20 / 5 * 2              # => 8.0
20 / (5 * 2)            # => 2.0

# Exponentiation groups right to left.

2 ** 3 ** 2             # => 512
2 ** (3 ** 2)           # => 512
(2 ** 3) ** 2           # => 64

# Unary minus interacts asymmetrically with exponentiation.

-2 ** 2                 # => -4
-(2 ** 2)               # => -4
(-2) ** 2               # => 4

2 ** -2                 # => 0.25
2 ** (-2)               # => 0.25


# -----------------------------------------------------------------------------
# 7.5 Augmented assignment
# -----------------------------------------------------------------------------

x = 10

x += 5                  # x = 15
x -= 3                  # x = 12
x *= 2                  # x = 24
x //= 3                 # x = 8
x **= 2                 # x = 64
x %= 10                 # x = 4
x /= 2                  # x = 2.0

# Python has no increment or decrement operators.

x = 5

# x++                   # SyntaxError
# x--                   # SyntaxError

++x                     # => 5, two unary positives
--x                     # => 5, two unary negatives

x                       # => 5

x += 1
x                       # => 6

# Augmented assignment is a statement.

# y = (x += 1)          # SyntaxError


# =============================================================================
# 8. FLOATING-POINT NUMBERS — float
# =============================================================================

3.14                    # => 3.14
3.                      # => 3.0
.5                      # => 0.5
-.5                     # => -0.5
0.0                     # => 0.0
-0.0                    # => -0.0

1_000.25                # => 1000.25
1_000.123_456           # => 1000.123456

# Scientific notation

1e3                     # => 1000.0
1E3                     # => 1000.0
1e+3                    # => 1000.0
1e-3                    # => 0.001
2.5e4                   # => 25000.0
1.e2                    # => 100.0
.5e2                    # => 50.0
1e1_0                   # => 10000000000.0

# Leading zeros are allowed in floating-point literals.

007.0                   # => 7.0
007e1                   # => 70.0

# 1._5                  # SyntaxError
# 1_.5                  # SyntaxError
# 1e_3                  # SyntaxError
# 1e                    # SyntaxError
# 1.2.3                 # SyntaxError

# Conversions

float()                 # => 0.0
float(42)               # => 42.0
float("42")             # => 42.0
float(".5")             # => 0.5
float("1e3")            # => 1000.0
float("  -3.5  ")       # => -3.5
float(True)             # => 1.0

# float("3,14")         # ValueError
# float("")             # ValueError
# float(None)           # TypeError


# -----------------------------------------------------------------------------
# 8.1 Floating-point precision
# -----------------------------------------------------------------------------

0.1 + 0.2               # => 0.30000000000000004
0.1 + 0.2 == 0.3        # => False

0.3 - 0.2               # => 0.09999999999999998

round(0.1 + 0.2, 2)     # => 0.3
round(2.675, 2)         # => 2.67

# Many decimal fractions have no exact finite binary representation.

(0.1).as_integer_ratio()
# => (3602879701896397, 36028797018963968)

import math

math.isclose(0.1 + 0.2, 0.3)              # => True
math.isclose(1.00001, 1.0)                # => False

math.isclose(1.00001, 1.0, rel_tol=1e-4)  # => True

math.isclose(1e-10, 0.0)                  # => False
math.isclose(1e-10, 0.0, abs_tol=1e-9)     # => True

# Integer cents avoid these rounding problems for fixed-cent prices.

price_cents = 1999
quantity = 3

price_cents * quantity                   # => 5997

# Large integers can lose precision when converted to floats.

n = 2 ** 53

float(n) == float(n + 1)                 # => True


# -----------------------------------------------------------------------------
# 8.2 Infinity, negative infinity and NaN
# -----------------------------------------------------------------------------

inf = float("inf")
negative_inf = float("-inf")
nan = float("nan")

float("Infinity")       # => inf
float("-Infinity")      # => -inf
float("NaN")            # => nan

1e999                   # => inf
1e-999                  # => 0.0

inf > 10 ** 100         # => True
negative_inf < -100     # => True

inf + 1                 # => inf
inf - inf               # => nan
0 * inf                 # => nan

nan == nan              # => False
nan != nan              # => True
nan < 100               # => False
nan > 100               # => False

math.isnan(nan)         # => True
math.isinf(inf)         # => True
math.isfinite(3.14)     # => True
math.isfinite(inf)      # => False
math.isfinite(nan)      # => False

# int(inf)              # OverflowError
# int(nan)              # ValueError
# 1.0 / 0.0             # ZeroDivisionError

0.0 == -0.0             # => True

math.copysign(1, -0.0)  # => -1.0


# =============================================================================
# 9. COMPLEX NUMBERS — complex
# =============================================================================

# Python uses j for the imaginary unit.

1j                      # => 1j
2j                      # => 2j
2J                      # => 2j
3 + 4j                  # => (3+4j)

1j * 1j                 # => (-1+0j)

z = 3 + 4j

z.real                  # => 3.0
z.imag                  # => 4.0

abs(z)                  # => 5.0
z.conjugate()           # => (3-4j)

complex()               # => 0j
complex(5)              # => (5+0j)
complex(3, 4)           # => (3+4j)
complex("3+4j")         # => (3+4j)
complex("j")            # => 1j
complex("-j")           # => -1j

# complex("3 + 4j")     # ValueError, internal spaces
# complex("3", 4)       # TypeError

(2 + 3j) + (4 + 5j)     # => (6+8j)
(2 + 3j) * (4 + 5j)     # => (-7+22j)

(3 + 4j) == (3 + 4j)    # => True

# (3 + 4j) < 5          # TypeError
# (3 + 4j) // 2         # TypeError
# (3 + 4j) % 2          # TypeError
# int(3 + 4j)           # TypeError
# float(3 + 4j)         # TypeError

(-1) ** 0.5             # Approximately 1j

import cmath

cmath.sqrt(-1)          # => 1j

# math.sqrt(-1)         # ValueError


# -----------------------------------------------------------------------------
# 9.1 Mixed arithmetic
# -----------------------------------------------------------------------------

2 + 3                   # => 5
2 + 3.0                 # => 5.0
2 + 3j                  # => (2+3j)
2.0 + 3j                # => (2+3j)

type(2 + 3)             # => <class 'int'>
type(2 + 3.0)           # => <class 'float'>
type(2 + 3j)            # => <class 'complex'>


# =============================================================================
# 10. STRINGS — str
# =============================================================================

# A string is an immutable sequence of Unicode code points.

"Hello"
'Hello'

"Hello" == 'Hello'      # => True

""                      # Empty string
''                      # Empty string

str()                   # => ''
str(42)                 # => '42'
str(3.14)               # => '3.14'
str(True)               # => 'True'
str(None)               # => 'None'

# Different quote styles allow embedded quotes.

"It's Python"           # => "It's Python"
'He said "Hello"'       # => 'He said "Hello"'

'It\'s Python'          # => "It's Python"
"He said \"Hello\""     # => 'He said "Hello"'

# Triple-quoted strings can span multiple lines.

message = """Hello
World
Python"""

message                 # => 'Hello\nWorld\nPython'

message = '''Hello
World'''

# A triple-quoted string is still an expression.
# It is not a special multiline comment syntax.


# -----------------------------------------------------------------------------
# 10.1 Escape sequences
# -----------------------------------------------------------------------------

"\n"                    # Newline
"\t"                    # Horizontal tab
"\r"                    # Carriage return
"\b"                    # Backspace
"\f"                    # Form feed
"\v"                    # Vertical tab
"\a"                    # Bell
"\0"                    # Null character
"\\"                    # Backslash
"\""                    # Double quote
"\'"                    # Single quote

print("Hello\nWorld")

# Hello
# World

print("Name\tAge")

# Name    Age

"\101"                  # => 'A', octal escape
"\x41"                  # => 'A', hexadecimal escape
"\u0041"                # => 'A', Unicode escape
"\U0001F600"            # => '😀'

"\N{GREEK SMALL LETTER PI}"     # => 'π'
"\N{SNOWMAN}"                   # => '☃'

# A backslash immediately before a physical newline removes it.

"Hello\
World"                  # => 'HelloWorld'

# Unrecognized escapes such as "\q" produce a SyntaxWarning
# in Python 3.14. Use a raw string or escape the backslash.


# -----------------------------------------------------------------------------
# 10.2 Raw strings
# -----------------------------------------------------------------------------

"\n"                    # One newline character
r"\n"                   # Two characters, backslash and n

len("\n")               # => 1
len(r"\n")              # => 2

"C:\\Users\\Ada"        # => 'C:\\Users\\Ada'
r"C:\Users\Ada"         # => 'C:\\Users\\Ada'

r"\u0041"               # => '\\u0041'

# Raw strings cannot end with an odd number of backslashes.

# r"C:\Users\"          # SyntaxError

r"C:\Users" + "\\"      # Valid
r"C:\Users\\"           # Valid, ends in two backslashes

# Backslashes can still escape the delimiter in a raw string.

r"\""                   # Two characters, backslash and quote


# -----------------------------------------------------------------------------
# 10.3 String prefixes
# -----------------------------------------------------------------------------

"Python"                # Ordinary string
u"Python"               # Unicode string, equivalent to ordinary str
r"Python"               # Raw string
b"Python"               # Bytes literal
f"Python"               # Formatted string
t"Python"               # Template string, Python 3.14+

# Prefixes are case-insensitive.

R"Python"
F"Python"
B"Python"

# Certain combinations are supported.

rb"\n"                  # Raw bytes
br"\n"                  # Raw bytes

rf"\n{2 + 2}"           # => '\\n4'
fr"\n{2 + 2}"           # => '\\n4'

rt"Hello"               # Raw template string, Python 3.14+
tr"Hello"               # Raw template string, Python 3.14+

# bf"Hello"             # SyntaxError
# uf"Hello"             # SyntaxError
# ft"Hello"             # SyntaxError

# The prefix must touch the opening quote.

# r "Hello"             # SyntaxError


# -----------------------------------------------------------------------------
# 10.4 Concatenation and repetition
# -----------------------------------------------------------------------------

"Hello" + "World"       # => 'HelloWorld'
"Hello" + " " + "Ada"   # => 'Hello Ada'

"Hi" * 3                # => 'HiHiHi'
3 * "Hi"                # => 'HiHiHi'

"Hi" * 1                # => 'Hi'
"Hi" * 0                # => ''
"Hi" * -3               # => ''

# "Hi" * 2.5            # TypeError
# "Age " + 25           # TypeError

"Age " + str(25)        # => 'Age 25'

# Adjacent string literals concatenate automatically.

"Hello" "World"         # => 'HelloWorld'

message = (
    "This is "
    "one continuous "
    "string."
)

message                 # => 'This is one continuous string.'

first = "Hello"
last = "World"

# first last            # SyntaxError

first + last            # => 'HelloWorld'

# A common missing-comma mistake.

["apple" "banana"]      # => ['applebanana']
["apple", "banana"]     # => ['apple', 'banana']


# =============================================================================
# 11. INDEXING AND SLICING
# =============================================================================

word = "Python"

# Character       P    y    t    h    o    n
# Positive        0    1    2    3    4    5
# Negative       -6   -5   -4   -3   -2   -1

len(word)               # => 6

word[0]                 # => 'P'
word[1]                 # => 'y'
word[5]                 # => 'n'

word[-1]                # => 'n'
word[-2]                # => 'o'
word[-6]                # => 'P'

word[-0]                # => 'P'

# word[6]               # IndexError
# word[-7]              # IndexError
# word[1.0]             # TypeError
# word["1"]             # TypeError
# ""[0]                 # IndexError

type(word[0])           # => <class 'str'>

# Python has no separate built-in character type.


# -----------------------------------------------------------------------------
# 11.1 Slicing
# -----------------------------------------------------------------------------

# sequence[start:stop:step]
# Start is included. Stop is excluded.

word = "Python"

word[0:2]               # => 'Py'
word[1:4]               # => 'yth'
word[2:5]               # => 'tho'

word[:2]                # => 'Py'
word[2:]                # => 'thon'
word[:]                 # => 'Python'

word[-3:]               # => 'hon'
word[:-3]               # => 'Pyt'
word[-4:-1]             # => 'tho'

word[0:6]               # => 'Python'
word[0:0]               # => ''
word[3:3]               # => ''
word[4:2]               # => ''

# Out-of-range slice boundaries are clipped.

word[:100]              # => 'Python'
word[100:]              # => ''
word[-100:]             # => 'Python'
word[-100:100]          # => 'Python'

""[:]                   # => ''


# -----------------------------------------------------------------------------
# 11.2 Extended slicing
# -----------------------------------------------------------------------------

word[::1]               # => 'Python'
word[::2]               # => 'Pto'
word[::3]               # => 'Ph'
word[1::2]              # => 'yhn'
word[0:5:2]             # => 'Pto'

# Negative steps move backwards.

word[::-1]              # => 'nohtyP'
word[::-2]              # => 'nhy'
word[5:1:-1]            # => 'noht'
word[4:0:-1]            # => 'ohty'
word[1:5:-1]            # => ''

# Omitted negative-step boundaries differ from explicit -1.

word[5::-1]             # => 'nohtyP'
word[5:-1:-1]           # => ''
word[:-1:-1]            # => ''
word[:0:-1]             # => 'nohty'

# word[::0]             # ValueError
# word[::1.5]           # TypeError

# Slice objects express the same operation.

word[slice(1, 4)]           # => 'yth'
word[slice(None, None, -1)] # => 'nohtyP'


# -----------------------------------------------------------------------------
# 11.3 String immutability
# -----------------------------------------------------------------------------

word = "Python"

# word[0] = "J"         # TypeError
# del word[0]           # TypeError

new_word = "J" + word[1:]

word                    # => 'Python'
new_word                # => 'Jython'

word.upper()            # => 'PYTHON'
word                    # => 'Python'

word = word.upper()
word                    # => 'PYTHON'


# =============================================================================
# 12. UNICODE, TEXT AND BINARY DATA
# =============================================================================

# ord() gives a character's Unicode code point.
# chr() performs the reverse operation.

ord("A")                # => 65
ord("a")                # => 97
ord("0")                # => 48
ord("π")                # => 960
ord("😀")               # => 128512

chr(65)                 # => 'A'
chr(97)                 # => 'a'
chr(960)                # => 'π'
chr(128512)             # => '😀'

chr(ord("A") + 1)       # => 'B'

# ord("AB")             # TypeError
# ord("")               # TypeError
# chr(-1)               # ValueError
# chr(0x110000)         # ValueError

# len() counts Unicode code points in a string.

len("A")                # => 1
len("😀")               # => 1
len("é")                # => 1
len("e\u0301")          # => 2

"é" == "e\u0301"        # => False

import unicodedata

unicodedata.normalize("NFC", "e\u0301")    # => 'é'
unicodedata.normalize("NFD", "é")          # => 'e\u0301'

# Visually identical text can have different representations.

composed = "é"
decomposed = "e\u0301"

unicodedata.normalize("NFC", decomposed) == composed
# => True


# -----------------------------------------------------------------------------
# 12.1 Encoding and decoding
# -----------------------------------------------------------------------------

text = "café"

encoded = text.encode("utf-8")

encoded                 # => b'caf\xc3\xa9'
type(encoded)           # => <class 'bytes'>

encoded.decode("utf-8") # => 'café'

len(text)               # => 4
len(encoded)            # => 5

"é".encode()            # => b'\xc3\xa9'

b"\xc3\xa9".decode()    # => 'é'

# Bytes literals allow ASCII characters directly.

b"hello"                # => b'hello'
b"\xff"                 # => b'\xff'

# b"é"                  # SyntaxError

"é".encode("latin-1")   # => b'\xe9'
"é".encode("utf-8")     # => b'\xc3\xa9'

# "é".encode("ascii")   # UnicodeEncodeError
# b"\xff".decode()      # UnicodeDecodeError

"café".encode("ascii", errors="replace")   # => b'caf?'
"café".encode("ascii", errors="ignore")    # => b'caf'

b"\xff".decode(errors="replace")           # => '�'

# Text and bytes are different types.

"abc" == b"abc"         # => False

# "abc" + b"abc"        # TypeError

str(b"abc")             # => "b'abc'"
str(b"abc", "utf-8")    # => 'abc'

b"abc"[0]               # => 97
"abc"[0]                # => 'a'


# =============================================================================
# 13. COMPARISONS
# =============================================================================

10 == 10                # => True
10 != 10                # => False

10 > 5                  # => True
10 < 5                  # => False

10 >= 10                # => True
10 <= 10                # => True

# Assignment and comparison are different operations.

x = 10
x == 10                 # => True

# Numeric comparisons can cross numeric types.

1 == 1.0                # => True
1 == 1 + 0j             # => True
1 == True               # => True

"1" == 1                # => False
"1" != 1                # => True

# "1" < 1               # TypeError
# None < 1              # TypeError


# -----------------------------------------------------------------------------
# 13.1 Chained comparisons
# -----------------------------------------------------------------------------

x = 5

1 < x < 10              # => True
1 <= x <= 5             # => True

1 < x and x < 10        # => True

1 < 2 < 3               # => True
1 < 2 > 1               # => True
1 < 2 > 3               # => False

1 == 1 == 1             # => True
1 != 2 != 1             # => True

# Chains compare adjacent operands.
# The shared middle operand is evaluated once.

1 < 2 == 2              # => True

(1 < 2) == 2            # => False
1 < (2 == 2)            # => False


# -----------------------------------------------------------------------------
# 13.2 String comparisons
# -----------------------------------------------------------------------------

"abc" == "abc"          # => True
"abc" == "ABC"          # => False

"apple" < "banana"      # => True
"Apple" < "apple"       # => True

"abc" < "abcd"          # => True
"10" < "2"              # => True

int("10") < int("2")    # => False

# Strings compare lexicographically by Unicode code point.

ord("A")                # => 65
ord("a")                # => 97

"A" < "a"               # => True


# -----------------------------------------------------------------------------
# 13.3 Membership operators
# -----------------------------------------------------------------------------

"Py" in "Python"        # => True
"py" in "Python"        # => False

"th" in "Python"        # => True
"xyz" not in "Python"   # => True

"" in "Python"          # => True
"" in ""                # => True

"a" in ["a", "b"]       # => True
2 in (1, 2, 3)          # => True

# String membership checks substrings.

"cat" in "education"    # => True

# 1 in "123"            # TypeError

"1" in "123"            # => True


# =============================================================================
# 14. OBJECT IDENTITY, REFERENCES AND MUTABILITY
# =============================================================================

# == compares values.
# is compares object identity.

a = [1, 2, 3]
b = [1, 2, 3]
c = a

a == b                  # => True
a is b                  # => False
a is c                  # => True

id(a) == id(b)          # => False
id(a) == id(c)          # => True

a is not b              # => True

# Lists are mutable.

a.append(4)

a                       # => [1, 2, 3, 4]
b                       # => [1, 2, 3]
c                       # => [1, 2, 3, 4]

# Chained assignment shares the same object.

first = second = []

first.append("Hello")

first                   # => ['Hello']
second                  # => ['Hello']

# Separate constructions create independent lists.

first = []
second = []

first.append("Hello")

first                   # => ['Hello']
second                  # => []

# Integers and strings are immutable.

a = 10
b = a

a += 1

a                       # => 11
b                       # => 10

a = "hello"
b = a

a = a.upper()

a                       # => 'HELLO'
b                       # => 'hello'

# Python may reuse immutable objects.
# Never rely on identity for numeric or string equality.

x = 1000
y = int("1000")

x == y                  # => True
x is y                  # Implementation-dependent

# Mutable examples
# list, dict, set, bytearray

# Immutable examples
# int, float, complex, bool, str, tuple, bytes, range, frozenset


# =============================================================================
# 15. NONE AND SPECIAL CONSTANTS
# =============================================================================

# None is a unique object commonly representing an absent value.

result = None

type(result)            # => <class 'NoneType'>

result is None          # => True
result is not None      # => False

None == 0               # => False
None == False           # => False
None == ""              # => False

# An absent price and a free price are different.

price = None
price is None           # => True

price = 0
price is None           # => False

# print() performs output and returns None.

result = print("Hello") # Hello

result is None          # => True

# Other special built-in constants

... is Ellipsis         # => True
type(...)               # => <class 'ellipsis'>

NotImplemented is None  # => False

# NotImplemented supports special-method negotiation in Part 4.
# bool(NotImplemented) raises TypeError in Python 3.14.

__debug__               # => True in ordinary, unoptimized execution


# =============================================================================
# 16. BOOLEANS AND TRUTHINESS — bool
# =============================================================================

True
False

type(True)              # => <class 'bool'>
type(False)             # => <class 'bool'>

bool()                  # => False

# Falsey values

bool(False)             # => False
bool(None)              # => False

bool(0)                 # => False
bool(0.0)               # => False
bool(-0.0)              # => False
bool(0j)                # => False

bool("")                # => False
bool([])                # => False
bool(())                # => False
bool({})                # => False
bool(set())             # => False
bool(frozenset())       # => False
bool(range(0))          # => False
bool(b"")               # => False
bool(bytearray())       # => False

# Truthy values

bool(1)                 # => True
bool(-1)                # => True
bool(0.001)             # => True
bool(1j)                # => True

bool("Hello")           # => True
bool("False")           # => True
bool("0")               # => True
bool("None")            # => True
bool(" ")               # => True
bool("\n")              # => True

bool([0])               # => True
bool([False])           # => True
bool([None])            # => True
bool({"x": False})       # => True

bool(float("nan"))      # => True
bool(float("inf"))      # => True

# Whitespace removal changes the result.

bool("   ")             # => True
bool("   ".strip())     # => False


# -----------------------------------------------------------------------------
# 16.1 Boolean values are integers
# -----------------------------------------------------------------------------

isinstance(True, int)   # => True
isinstance(False, int)  # => True

type(True) is bool      # => True
type(True) is int       # => False

True == 1               # => True
False == 0              # => True

True + True             # => 2
True + False            # => 1
True * 10               # => 10
False * 10              # => 0

int(True)               # => 1
int(False)              # => 0

"Python"[True]          # => 'y'
"Python"[False]         # => 'P'


# =============================================================================
# 17. LOGICAL OPERATORS
# =============================================================================

# and

True and True           # => True
True and False          # => False
False and True          # => False
False and False         # => False

# or

True or True            # => True
True or False           # => True
False or True           # => True
False or False          # => False

# not

not True                # => False
not False               # => True
not 0                   # => True
not ""                  # => True
not "Python"            # => False

not not 42              # => True
bool(42)                # => True


# -----------------------------------------------------------------------------
# 17.1 and and or return operands
# -----------------------------------------------------------------------------

# and returns the first falsey operand, otherwise the final operand.

1 and 2                 # => 2
0 and 2                 # => 0

"Hello" and "World"     # => 'World'
"" and "World"          # => ''

1 and 2 and 3           # => 3
1 and 0 and 3           # => 0

None and 123            # => None

# or returns the first truthy operand, otherwise the final operand.

1 or 2                  # => 1
0 or 2                  # => 2

"Hello" or "World"      # => 'Hello'
"" or "World"           # => 'World'

0 or None or "Guest"    # => 'Guest'
0 or False or ""        # => ''

# Useful defaults

name = ""

display_name = name or "Guest"

display_name            # => 'Guest'

# Potential bug when zero is meaningful

price = 0

price or 100            # => 100


# -----------------------------------------------------------------------------
# 17.2 Short-circuit evaluation
# -----------------------------------------------------------------------------

False and 1 / 0         # => False
True or 1 / 0           # => True

0 and print("Hello")    # => 0, nothing printed
1 or print("Hello")     # => 1, nothing printed

# The second operand runs only when needed.

True and print("Hello") # Prints Hello, returns None

denominator = 0

denominator != 0 and 10 / denominator > 2
# => False

name = ""

name and name[0]        # => ''

# Short-circuiting avoided an IndexError.


# -----------------------------------------------------------------------------
# 17.3 Logical precedence
# -----------------------------------------------------------------------------

# Comparisons > not > and > or

not 2 == 3              # => True
not (2 == 3)            # => True

True or False and False             # => True
True or (False and False)           # => True
(True or False) and False           # => False

not False and False                 # => False
not (False and False)               # => True

# Common mistake

color = "green"

color == "red" or "blue"             # => 'blue'

color == "red" or color == "blue"    # => False

color in ("red", "blue")             # => False


# =============================================================================
# 18. CONDITIONAL STATEMENTS
# =============================================================================

# Indentation creates a block.
# Four spaces per indentation level is the standard convention.

age = 20

if age >= 18:
    print("Adult")

# Adult


# -----------------------------------------------------------------------------
# 18.1 if and else
# -----------------------------------------------------------------------------

age = 16

if age >= 18:
    category = "Adult"
else:
    category = "Minor"

category                # => 'Minor'


# -----------------------------------------------------------------------------
# 18.2 if, elif and else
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

grade                   # => 'B'

# Only the first matching branch executes.

x = 100

if x > 10:
    print("Above 10")
elif x > 50:
    print("Above 50")

# Above 10

# Independent if statements are evaluated independently.

if x > 10:
    print("Above 10")

if x > 50:
    print("Above 50")

# Above 10
# Above 50


# -----------------------------------------------------------------------------
# 18.3 Conditions can use any truth-testable object
# -----------------------------------------------------------------------------

name = "Ada"

if name:
    print("Name provided")

items = []

if not items:
    print("No items")

value = None

if value is None:
    print("Missing value")

number = 7

if number % 2:
    print("Odd")
else:
    print("Even")

# Odd


# -----------------------------------------------------------------------------
# 18.4 Nested conditions
# -----------------------------------------------------------------------------

has_ticket = True
is_banned = False

if has_ticket:
    if is_banned:
        print("Access denied")
    else:
        print("Welcome")
else:
    print("Ticket required")

# Welcome

# Equivalent structure with fewer indentation levels.

if not has_ticket:
    print("Ticket required")
elif is_banned:
    print("Access denied")
else:
    print("Welcome")


# -----------------------------------------------------------------------------
# 18.5 Block syntax and restrictions
# -----------------------------------------------------------------------------

if True:
    print("A")
    print("B")

print("C")

# A
# B
# C

# A single-line block is legal.

if True: print("Hello")

if False: print("A"); print("B")

# Neither A nor B is printed.

# A block cannot be empty. pass does nothing.

if True:
    pass

# A comment alone does not satisfy the block requirement.

# if True:
#     # TODO
#
# IndentationError

# Missing colon
# if True
#     print("Hello")        # SyntaxError

# Missing indentation
# if True:
# print("Hello")            # IndentationError

# Assignment in place of comparison
# if x = 5:
#     pass                  # SyntaxError

# Nested compound statements need a multiline block.
# if True: if True: pass    # SyntaxError

# Misaligned indentation can raise IndentationError.
# Ambiguous mixing of tabs and spaces can raise TabError.

# if does not create a separate variable scope.

if True:
    answer = 42

answer                      # => 42

if False:
    never_created = 100

# never_created             # NameError


# -----------------------------------------------------------------------------
# 18.6 Conditional expressions
# -----------------------------------------------------------------------------

# value_if_true if condition else value_if_false

age = 20

category = "Adult" if age >= 18 else "Minor"

category                            # => 'Adult'

x = -5

absolute = x if x >= 0 else -x

absolute                            # => 5

number = 7

"even" if number % 2 == 0 else "odd"
# => 'odd'

# Only the selected expression runs.

denominator = 0

10 / denominator if denominator else None
# => None

# Preserve a meaningful zero.

price = 0

price or 100                        # => 100
100 if price is None else price     # => 0

# Nested conditional expressions group right to left.

x = -5

"positive" if x > 0 else "zero" if x == 0 else "negative"
# => 'negative'

# A conditional expression requires else.

# result = 42 if True               # SyntaxError


# -----------------------------------------------------------------------------
# 18.7 Assignment expressions — the walrus operator
# -----------------------------------------------------------------------------

# = binds a name in a statement.
# := binds a name while producing a value.

(n := 10)                       # => 10

n                               # => 10

length = (n := len("Python"))

length                          # => 6
n                               # => 6

text = "Python"

if (length := len(text)) > 3:
    print(length)

# 6

# Parentheses affect what gets assigned.

if length := len(text) > 3:
    print(length)

# True

length                          # => True

# len(text) > 3 was evaluated before assignment.

# n := 10                       # SyntaxError as a standalone statement
# x = n := 10                   # SyntaxError

x = (n := 10)                   # Valid

# (obj.value := 10)             # SyntaxError
# (items[0] := 10)              # SyntaxError

# := accepts a simple name as its target.


# =============================================================================
# 19. BITWISE OPERATORS
# =============================================================================

# Each bit is a binary digit, either 0 or 1.

a = 0b1100                      # 12
b = 0b1010                      # 10

# AND — both bits must be 1.

a & b                           # => 8

# 1100
# 1010
# ----
# 1000

# OR — at least one bit must be 1.

a | b                           # => 14

# 1100
# 1010
# ----
# 1110

# XOR — the bits must differ.

a ^ b                           # => 6

# 1100
# 1010
# ----
# 0110

# NOT — invert every bit.

~0                              # => -1
~1                              # => -2
~5                              # => -6
~-5                             # => 4

# For integers, ~x equals -x - 1.

~12 == -12 - 1                  # => True

# Left shift

1 << 1                          # => 2
1 << 2                          # => 4
1 << 3                          # => 8

5 << 2                          # => 20
5 * 2 ** 2                      # => 20

# Right shift

8 >> 1                          # => 4
8 >> 2                          # => 2
8 >> 3                          # => 1

13 >> 1                         # => 6
13 // 2                         # => 6

-3 >> 1                         # => -2
-3 // 2                         # => -2

5 << 0                          # => 5
5 >> 100                        # => 0
-5 >> 100                       # => -1

# 5 << -1                       # ValueError
# 5 >> -1                       # ValueError
# 3.5 & 2                       # TypeError

# Bitwise augmented assignment

x = 5

x |= 2                          # x = 7
x &= 6                          # x = 6
x ^= 2                          # x = 4
x <<= 1                         # x = 8
x >>= 2                         # x = 2


# -----------------------------------------------------------------------------
# 19.1 Logical versus bitwise operators
# -----------------------------------------------------------------------------

5 and 3                         # => 3
5 & 3                           # => 1

5 or 3                          # => 5
5 | 3                           # => 7

not 5                           # => False
~5                              # => -6

True & False                    # => False
True | False                    # => True
True ^ True                     # => False

# ~True is deprecated. Use not True for Boolean negation.

False and 1 / 0                 # => False

# False & (1 / 0)               # ZeroDivisionError

# Bitwise operators evaluate both operands.


# -----------------------------------------------------------------------------
# 19.2 Practical example — permissions
# -----------------------------------------------------------------------------

READ = 0b001
WRITE = 0b010
EXECUTE = 0b100

permissions = READ | WRITE

bin(permissions)                 # => '0b11'

bool(permissions & READ)         # => True
bool(permissions & WRITE)        # => True
bool(permissions & EXECUTE)      # => False

permissions |= EXECUTE           # Add permission

bin(permissions)                 # => '0b111'

permissions &= ~WRITE            # Remove permission

bin(permissions)                 # => '0b101'

permissions ^= READ              # Toggle permission

bin(permissions)                 # => '0b100'


# =============================================================================
# 20. ALL PUBLIC NUMERIC METHODS AND ATTRIBUTES
# =============================================================================

# -----------------------------------------------------------------------------
# 20.1 int
# -----------------------------------------------------------------------------

n = 13

# bit_length() — bits needed to represent the magnitude.

n.bit_length()                   # => 4
(0).bit_length()                 # => 0
(1).bit_length()                 # => 1
(8).bit_length()                 # => 4
(-13).bit_length()               # => 4

# bit_count() — number of one bits in the magnitude.

n.bit_count()                    # => 3
(7).bit_count()                  # => 3
(8).bit_count()                  # => 1
(-13).bit_count()                # => 3

# Integer literal followed by a dot can be parsed as a float literal.

# 13.bit_length()                # SyntaxError

(13).bit_length()                # => 4
13 .bit_length()                 # => 4

# as_integer_ratio()

n.as_integer_ratio()             # => (13, 1)

# is_integer() — Python 3.12+

n.is_integer()                   # => True
(-5).is_integer()                # => True

# conjugate()

n.conjugate()                    # => 13

# Numeric attributes

n.real                           # => 13
n.imag                           # => 0
n.numerator                      # => 13
n.denominator                    # => 1

# to_bytes(length=1, byteorder="big", *, signed=False)

(65).to_bytes()                  # => b'A'
(255).to_bytes()                 # => b'\xff'

(256).to_bytes(2, "big")         # => b'\x01\x00'
(256).to_bytes(2, "little")      # => b'\x00\x01'

(1024).to_bytes(2, "big")        # => b'\x04\x00'

(-1).to_bytes(1, signed=True)    # => b'\xff'
(-2).to_bytes(1, signed=True)    # => b'\xfe'

# (256).to_bytes()               # OverflowError
# (-1).to_bytes()                # OverflowError
# (128).to_bytes(1, signed=True) # OverflowError

# from_bytes(bytes, byteorder="big", *, signed=False)

int.from_bytes(b"A")                     # => 65
int.from_bytes(b"\xff")                  # => 255

int.from_bytes(b"\xff", signed=True)     # => -1

int.from_bytes(b"\x01\x00", "big")       # => 256
int.from_bytes(b"\x01\x00", "little")    # => 1

int.from_bytes([1, 2])                   # => 258

# Round trip

x = 123456

data = x.to_bytes(4, "big")

int.from_bytes(data, "big")              # => 123456


# -----------------------------------------------------------------------------
# 20.2 bool
# -----------------------------------------------------------------------------

# bool inherits the numeric methods of int.

True.bit_length()                # => 1
False.bit_length()               # => 0

True.bit_count()                 # => 1
False.bit_count()                # => 0

True.as_integer_ratio()          # => (1, 1)
False.as_integer_ratio()         # => (0, 1)

True.is_integer()                # => True

True.real                        # => 1
True.imag                        # => 0

True.numerator                   # => 1
True.denominator                 # => 1

True.conjugate()                 # => 1

True.to_bytes()                  # => b'\x01'
False.to_bytes()                 # => b'\x00'

bool.from_bytes(b"\x00")         # => False
bool.from_bytes(b"\x01")         # => True


# -----------------------------------------------------------------------------
# 20.3 float
# -----------------------------------------------------------------------------

x = 3.5

# as_integer_ratio()

x.as_integer_ratio()             # => (7, 2)
(0.5).as_integer_ratio()         # => (1, 2)
(-1.25).as_integer_ratio()       # => (-5, 4)

# float("inf").as_integer_ratio()    # OverflowError
# float("nan").as_integer_ratio()    # ValueError

# is_integer()

(3.0).is_integer()               # => True
(3.5).is_integer()               # => False
(-2.0).is_integer()              # => True

float("inf").is_integer()        # => False
float("nan").is_integer()        # => False

# hex()

(1.5).hex()                      # => '0x1.8000000000000p+0'
(0.0).hex()                      # => '0x0.0p+0'

# fromhex()

float.fromhex("0x1.8p+0")        # => 1.5
float.fromhex("0x1.0p+3")        # => 8.0

float.fromhex(x.hex())           # => 3.5

# conjugate()

x.conjugate()                    # => 3.5

# Attributes

x.real                           # => 3.5
x.imag                           # => 0.0

# from_number() — Python 3.14+

float.from_number(42)            # => 42.0
float.from_number(3.5)           # => 3.5

# float.from_number("42")        # TypeError

float("42")                      # => 42.0


# -----------------------------------------------------------------------------
# 20.4 complex
# -----------------------------------------------------------------------------

z = 3 + 4j

z.real                           # => 3.0
z.imag                           # => 4.0

z.conjugate()                    # => (3-4j)

complex.from_number(5)           # => (5+0j), Python 3.14+
complex.from_number(2.5)         # => (2.5+0j)
complex.from_number(3 + 4j)      # => (3+4j)

# complex.from_number("3+4j")    # TypeError

complex("3+4j")                  # => (3+4j)


# =============================================================================
# 21. ALL 47 PUBLIC STRING METHODS
# =============================================================================

# Strings are immutable. Transformation methods return a result.

s = "python"

s.upper()                        # => 'PYTHON'
s                                # => 'python'

s = s.upper()
s                                # => 'PYTHON'


# =============================================================================
# 21A. CHANGING CASE
# =============================================================================

# 01. lower()

"PYTHON".lower()                 # => 'python'
"Hello WORLD".lower()            # => 'hello world'
"ABC123!".lower()                # => 'abc123!'

# 02. upper()

"python".upper()                 # => 'PYTHON'
"Hello World".upper()            # => 'HELLO WORLD'
"straße".upper()                 # => 'STRASSE'

# 03. capitalize()

"python".capitalize()            # => 'Python'
"HELLO WORLD".capitalize()       # => 'Hello world'
"pYtHoN".capitalize()            # => 'Python'
"123ABC".capitalize()            # => '123abc'
" hello".capitalize()            # => ' hello'

# 04. title()

"hello world".title()            # => 'Hello World'
"pYTHON PROGRAMMING".title()     # => 'Python Programming'
"hello-world".title()            # => 'Hello-World'
"they're here".title()           # => "They'Re Here"
"python3code".title()            # => 'Python3Code'

# 05. swapcase()

"Hello World".swapcase()         # => 'hELLO wORLD'
"PyThOn".swapcase()              # => 'pYtHoN'

"ß".swapcase()                   # => 'SS'
"ß".swapcase().swapcase()        # => 'ss'

# 06. casefold() — designed for caseless comparisons.

"PYTHON".casefold()              # => 'python'

"Straße".lower()                 # => 'straße'
"Straße".casefold()              # => 'strasse'

"Straße".lower() == "STRASSE".lower()
# => False

"Straße".casefold() == "STRASSE".casefold()
# => True


# =============================================================================
# 21B. CLASSIFYING CHARACTERS
# =============================================================================

# 07. isalpha()

"Python".isalpha()               # => True
"École".isalpha()                # => True
"你好".isalpha()                  # => True

"Python3".isalpha()              # => False
"Hello World".isalpha()          # => False
"hello_world".isalpha()          # => False
"".isalpha()                     # => False

# 08. isalnum()

"abc123".isalnum()               # => True
"abc".isalnum()                  # => True
"123".isalnum()                  # => True

"abc_123".isalnum()              # => False
"abc 123".isalnum()              # => False
"".isalnum()                     # => False

# 09. isascii()

"ABC".isascii()                  # => True
"ABC123!".isascii()              # => True
"\n".isascii()                   # => True
"".isascii()                     # => True

"é".isascii()                    # => False
"😀".isascii()                   # => False

# 10. isdecimal()

"123".isdecimal()                # => True
"٠١٢".isdecimal()                # => True
"１２３".isdecimal()              # => True

"-123".isdecimal()               # => False
"12.3".isdecimal()               # => False
" 123 ".isdecimal()              # => False
"²".isdecimal()                  # => False
"".isdecimal()                   # => False

# 11. isdigit()

"123".isdigit()                  # => True
"²".isdigit()                    # => True
"½".isdigit()                    # => False

# 12. isnumeric()

"123".isnumeric()                # => True
"²".isnumeric()                  # => True
"½".isnumeric()                  # => True
"Ⅳ".isnumeric()                  # => True

#                isdecimal   isdigit   isnumeric

"5"              # True        True      True
"²"              # False       True      True
"½"              # False       False     True
"A"              # False       False     False

int("٤")                         # => 4

# int("²")                       # ValueError
# int("½")                       # ValueError

# Restrict input to ASCII decimal digits.

s = "123"

s.isascii() and s.isdecimal()    # => True

# 13. isidentifier()

"name".isidentifier()            # => True
"first_name".isidentifier()      # => True
"_name".isidentifier()           # => True
"name2".isidentifier()           # => True
"π".isidentifier()               # => True

"2name".isidentifier()           # => False
"first-name".isidentifier()      # => False
"first name".isidentifier()      # => False

"class".isidentifier()           # => True
keyword.iskeyword("class")       # => True

s = "username"

s.isidentifier() and not keyword.iskeyword(s)
# => True

# 14. islower()

"python".islower()               # => True
"python123!".islower()           # => True
"Python".islower()               # => False
"123".islower()                  # => False
"".islower()                     # => False

# 15. isupper()

"PYTHON".isupper()               # => True
"ABC123!".isupper()              # => True
"Python".isupper()               # => False
"123".isupper()                  # => False

# 16. istitle()

"Hello World".istitle()          # => True
"Hello-World".istitle()          # => True
"Hello world".istitle()          # => False
"HELLO WORLD".istitle()          # => False
"123".istitle()                  # => False

# 17. isspace()

" ".isspace()                    # => True
"\t".isspace()                   # => True
"\n".isspace()                   # => True
" \t\n ".isspace()               # => True

"".isspace()                     # => False
" A ".isspace()                  # => False

# 18. isprintable()

"Hello".isprintable()            # => True
"Hello World!".isprintable()     # => True
" ".isprintable()                # => True
"".isprintable()                 # => True

"\t".isprintable()               # => False
"\n".isprintable()               # => False
"Hello\nWorld".isprintable()     # => False


# =============================================================================
# 21C. REMOVING CHARACTERS AND AFFIXES
# =============================================================================

# 19. strip(chars=None)

"  Python  ".strip()             # => 'Python'
"\tPython\n".strip()             # => 'Python'
"  Hello World  ".strip()        # => 'Hello World'

"---Python---".strip("-")        # => 'Python'
"...Python!!!".strip(".!")       # => 'Python'

# The argument specifies a set of characters.

"abbaPythonba".strip("ab")       # => 'Python'

"mississippi".strip("ipms")      # => ''

# Internal characters remain unchanged.

"  A  B  ".strip()               # => 'A  B'

# 20. lstrip()

"  Python  ".lstrip()            # => 'Python  '
"---Python---".lstrip("-")       # => 'Python---'

# 21. rstrip()

"  Python  ".rstrip()            # => '  Python'
"---Python---".rstrip("-")       # => '---Python'

"Hello\n\n".rstrip("\n")         # => 'Hello'

# 22. removeprefix(prefix)

"prepaid".removeprefix("pre")    # => 'paid'
"prepaid".removeprefix("post")   # => 'prepaid'

"www.www.site".removeprefix("www.")
# => 'www.site'

"abbaPythonba".removeprefix("ab")
# => 'baPythonba'

# 23. removesuffix(suffix)

"report.csv".removesuffix(".csv")       # => 'report'

"report.csv".removesuffix(".txt")       # => 'report.csv'

"file.txt.txt".removesuffix(".txt")     # => 'file.txt'

"Python".removesuffix("")              # => 'Python'

# Compare character removal and exact suffix removal.

"test.txt".rstrip(".txt")              # => 'tes'
"test.txt".removesuffix(".txt")        # => 'test'


# =============================================================================
# 21D. SEARCHING AND COUNTING
# =============================================================================

s = "banana"

# Character      b   a   n   a   n   a
# Index          0   1   2   3   4   5

# 24. startswith(prefix, start, end)

s.startswith("b")                     # => True
s.startswith("ba")                    # => True
s.startswith("na")                    # => False
s.startswith("na", 2)                 # => True

s.startswith(("ba", "pa"))            # => True

"Python".startswith("")               # => True

# 25. endswith(suffix, start, end)

s.endswith("a")                       # => True
s.endswith("na")                      # => True
s.endswith("ba")                      # => False

"image.png".endswith((".jpg", ".png")) # => True

"Python".endswith("")                 # => True

# 26. find(sub, start, end)

s.find("a")                           # => 1
s.find("na")                          # => 2
s.find("na", 3)                       # => 4
s.find("na", 0, 3)                    # => -1
s.find("xyz")                         # => -1

s.find("")                            # => 0
s.find("", 6)                         # => 6
s.find("", 7)                         # => -1

# 27. rfind()

s.rfind("a")                          # => 5
s.rfind("na")                         # => 4
s.rfind("xyz")                        # => -1
s.rfind("")                           # => 6

# 28. index()

s.index("a")                          # => 1
s.index("na")                         # => 2
s.index("na", 3)                      # => 4

# s.index("xyz")                      # ValueError

# 29. rindex()

s.rindex("a")                         # => 5
s.rindex("na")                        # => 4

# s.rindex("xyz")                     # ValueError

# 30. count()

s.count("a")                          # => 3
s.count("na")                         # => 2

# Matches do not overlap.

s.count("ana")                        # => 1
"aaaa".count("aa")                    # => 2

# Empty strings occur at every boundary.

"abc".count("")                       # => 4
"".count("")                          # => 1

# Common find() mistake

bool("Python".find("P"))              # => False, position 0
bool("Python".find("Z"))              # => True, position -1

"P" in "Python"                       # => True
"Z" in "Python"                       # => False

"Python".find("P") != -1              # => True


# =============================================================================
# 21E. REPLACING AND TRANSLATING
# =============================================================================

# 31. replace(old, new, count=-1)

"Hello World".replace("World", "Ada")
# => 'Hello Ada'

"a-b-c".replace("-", "_")             # => 'a_b_c'

"aaa".replace("a", "b")               # => 'bbb'
"aaa".replace("a", "b", 1)            # => 'baa'
"aaa".replace("a", "b", 2)            # => 'bba'
"aaa".replace("a", "b", 0)            # => 'aaa'
"aaa".replace("a", "b", -1)           # => 'bbb'

"aaaa".replace("aa", "b")             # => 'bb'

"1,000,000".replace(",", "")          # => '1000000'

"abc".replace("", "-")                # => '-a-b-c-'

# count can be a keyword argument since Python 3.13.

"aaa".replace("a", "b", count=2)      # => 'bba'

# 32. maketrans()
# 33. translate()

table = str.maketrans("abc", "123")

"cab".translate(table)                 # => '312'

# Third argument supplies characters to delete.

table = str.maketrans("ab", "AB", "!?")

"a!b?".translate(table)               # => 'AB'

# Dictionary-based translation

table = str.maketrans({
    "a": "A",
    "b": "B",
    "x": None,
    "!": "!!!",
})

"abx!".translate(table)               # => 'AB!!!'

# Delete punctuation.

remove_punctuation = str.maketrans("", "", "!?.,:")

"Hello, world!".translate(remove_punctuation)
# => 'Hello world'

# str.maketrans("abc", "12")          # ValueError


# =============================================================================
# 21F. SPLITTING AND JOINING
# =============================================================================

# 34. split(sep=None, maxsplit=-1)

"red green blue".split()
# => ['red', 'green', 'blue']

"  red    green   blue  ".split()
# => ['red', 'green', 'blue']

"a\tb\nc".split()
# => ['a', 'b', 'c']

"a,b,c".split(",")
# => ['a', 'b', 'c']

"a,,b,".split(",")
# => ['a', '', 'b', '']

"a--b--c".split("--")
# => ['a', 'b', 'c']

"a:b:c".split(":", 1)
# => ['a', 'b:c']

"a:b:c".split(":", 0)
# => ['a:b:c']

# Default whitespace splitting differs from an explicit space.

" a  b ".split()                # => ['a', 'b']
" a  b ".split(" ")             # => ['', 'a', '', 'b', '']

"".split()                      # => []
"".split(",")                   # => ['']

"   ".split()                   # => []
"   a b   ".split(None, 0)      # => ['a b   ']

# "abc".split("")               # ValueError, empty separator

# 35. rsplit()

"a:b:c".rsplit(":", 1)
# => ['a:b', 'c']

"report.2026.csv".rsplit(".", 1)
# => ['report.2026', 'csv']

"   a b   ".rsplit(None, 0)
# => ['   a b']

# 36. splitlines(keepends=False)

"a\nb\nc".splitlines()
# => ['a', 'b', 'c']

"a\r\nb\n".splitlines()
# => ['a', 'b']

"a\nb\n".splitlines(keepends=True)
# => ['a\n', 'b\n']

"".splitlines()                 # => []
"".split("\n")                  # => ['']

"a\n".splitlines()              # => ['a']
"a\n".split("\n")               # => ['a', '']

# 37. partition(sep)

"key=value".partition("=")
# => ('key', '=', 'value')

"a:b:c".partition(":")
# => ('a', ':', 'b:c')

"abc".partition(":")
# => ('abc', '', '')

":abc".partition(":")
# => ('', ':', 'abc')

key, separator, value = "name=Ada".partition("=")

key                             # => 'name'
separator                       # => '='
value                           # => 'Ada'

# 38. rpartition(sep)

"a:b:c".rpartition(":")
# => ('a:b', ':', 'c')

"abc".rpartition(":")
# => ('', '', 'abc')

"report.2026.csv".rpartition(".")
# => ('report.2026', '.', 'csv')

# "abc".partition("")           # ValueError

# 39. join(iterable)

" ".join(["Hello", "World"])
# => 'Hello World'

"-".join(["2026", "01", "15"])
# => '2026-01-15'

"".join(["P", "y", "t", "h", "o", "n"])
# => 'Python'

",".join(("a", "b", "c"))       # => 'a,b,c'
"-".join("abc")                 # => 'a-b-c'

",".join([])                    # => ''
",".join(["only"])              # => 'only'

# ",".join([1, 2, 3])           # TypeError

",".join([str(1), str(2), str(3)])
# => '1,2,3'

# Common text-cleaning pattern.

" ".join("  Hello    Python   World ".split())
# => 'Hello Python World'

"-".join("  Learn    Python Today ".casefold().split())
# => 'learn-python-today'


# =============================================================================
# 21G. ALIGNMENT AND PADDING
# =============================================================================

# 40. center(width, fillchar=" ")

"Hi".center(6)                  # => '  Hi  '
"Hi".center(6, "-")             # => '--Hi--'
"A".center(5, ".")              # => '..A..'

"Python".center(3)              # => 'Python'

# 41. ljust(width, fillchar=" ")

"Hi".ljust(5)                   # => 'Hi   '
"Hi".ljust(5, ".")              # => 'Hi...'

# 42. rjust(width, fillchar=" ")

"Hi".rjust(5)                   # => '   Hi'
"Hi".rjust(5, ".")              # => '...Hi'

"42".rjust(5, "0")              # => '00042'

# Fill characters must have length one.

# "Hi".center(8, "--")          # TypeError

# 43. zfill(width)

"42".zfill(5)                   # => '00042'
"-42".zfill(5)                  # => '-0042'
"+42".zfill(5)                  # => '+0042'

"12345".zfill(3)                # => '12345'

# Compare sign handling.

"-42".rjust(5, "0")             # => '00-42'
"-42".zfill(5)                  # => '-0042'

# 44. expandtabs(tabsize=8)

"a\tb".expandtabs(4)            # => 'a   b'
"ab\tc".expandtabs(4)           # => 'ab  c'
"abc\td".expandtabs(4)          # => 'abc d'
"abcd\te".expandtabs(4)         # => 'abcd    e'

"a\tb".expandtabs(0)            # => 'ab'

# Tabs advance to the next tab stop.


# =============================================================================
# 21H. FORMATTING AND ENCODING
# =============================================================================

# 45. format()

"Hello, {}!".format("Ada")
# => 'Hello, Ada!'

"{} + {} = {}".format(2, 3, 5)
# => '2 + 3 = 5'

"{1}, {0}".format("Ada", "Lovelace")
# => 'Lovelace, Ada'

"{0} {0} {0}".format("Hi")
# => 'Hi Hi Hi'

"{name} is {age}".format(name="Ada", age=25)
# => 'Ada is 25'

"{:.2f}".format(3.14159)
# => '3.14'

"{{Hello}}".format()
# => '{Hello}'

# "{} {0}".format("A")          # ValueError, mixed numbering
# "{} {}".format("A")           # IndexError
# "{name}".format()             # KeyError

# 46. format_map(mapping)

person = {"name": "Ada", "age": 25}

"{name} is {age}".format_map(person)
# => 'Ada is 25'

# "{city}".format_map(person)   # KeyError

# 47. encode(encoding="utf-8", errors="strict")

"Python".encode()               # => b'Python'
"café".encode("utf-8")          # => b'caf\xc3\xa9'
"café".encode("latin-1")        # => b'caf\xe9'

"café".encode("ascii", errors="replace")
# => b'caf?'

"café".encode("ascii", errors="ignore")
# => b'caf'

# "é".encode("ascii")           # UnicodeEncodeError

# All 47 public str methods covered.


# =============================================================================
# 22. STRING REPRESENTATIONS
# =============================================================================

# str() — human-readable representation
# repr() — developer-oriented representation
# ascii() — repr with non-ASCII characters escaped

s = "Hello\nWorld"

print(s)

# Hello
# World

print(str(s))

# Hello
# World

print(repr(s))

# 'Hello\nWorld'

print(ascii("café"))

# 'caf\xe9'

str(42)                         # => '42'
repr(42)                        # => '42'

str("Hello")                    # => 'Hello'
repr("Hello")                   # => "'Hello'"

str(None)                       # => 'None'
repr(None)                      # => 'None'

# repr() makes invisible characters easier to inspect.

username = "  Ada\t"

print(repr(username))

# '  Ada\t'


# =============================================================================
# 23. F-STRINGS AND THE FORMAT SPECIFICATION LANGUAGE
# =============================================================================

name = "Ada"
age = 25

f"Hello, {name}!"               # => 'Hello, Ada!'
f"{name} is {age} years old."   # => 'Ada is 25 years old.'

f"{2 + 3}"                      # => '5'
f"{age + 1}"                    # => '26'
f"{name.upper()}"               # => 'ADA'
f"{len(name)}"                  # => '3'

f"{'adult' if age >= 18 else 'minor'}"
# => 'adult'

# Fields can contain expressions.

person = {"name": "Grace"}

f"{person['name']}"             # => 'Grace'

# Python 3.12+ permits the same quote type inside expressions.

f"{person["name"]}"             # => 'Grace'

# Python 3.12+ permits backslashes inside expressions.

words = ["A", "B", "C"]

f"{'\n'.join(words)}"           # => 'A\nB\nC'


# -----------------------------------------------------------------------------
# 23.1 Debugging expressions
# -----------------------------------------------------------------------------

x = 42

f"{x=}"                         # => 'x=42'
f"{x = }"                       # => 'x = 42'
f"{x * 2=}"                     # => 'x * 2=84'

name = "Ada"

f"{name=}"                      # => "name='Ada'"

# Conversion flags

f"{name!s}"                     # => 'Ada'
f"{name!r}"                     # => "'Ada'"

print(f"{'café'!a}")            # 'caf\xe9'

# !s uses str()
# !r uses repr()
# !a uses ascii()


# -----------------------------------------------------------------------------
# 23.2 Literal braces
# -----------------------------------------------------------------------------

f"{{"                           # => '{'
f"}}"                           # => '}'
f"{{name}}"                     # => '{name}'
f"{{{name}}}"                   # => '{Ada}'

# f"{}"                         # SyntaxError
# f"{"                          # SyntaxError
# f"}"                          # SyntaxError

f"{ {1, 2} }"                   # A set formatted as text


# -----------------------------------------------------------------------------
# 23.3 Decimal precision
# -----------------------------------------------------------------------------

pi = 3.1415926535

f"{pi:.0f}"                     # => '3'
f"{pi:.1f}"                     # => '3.1'
f"{pi:.2f}"                     # => '3.14'
f"{pi:.4f}"                     # => '3.1416'
f"{pi:.8f}"                     # => '3.14159265'

f"{3:.2f}"                      # => '3.00'
f"{3.5:.2f}"                    # => '3.50'

# Formatting produces text. The original value remains unchanged.

type(f"{pi:.2f}")               # => <class 'str'>
pi                              # => 3.1415926535


# -----------------------------------------------------------------------------
# 23.4 Width, padding and alignment
# -----------------------------------------------------------------------------

f"{42:5}"                       # => '   42'
f"{42:05}"                      # => '00042'
f"{42:05d}"                     # => '00042'

f"{-42:05d}"                    # => '-0042'

f"{'Ada':8}"                    # => 'Ada     '
f"{'Ada':<8}"                   # => 'Ada     '
f"{'Ada':>8}"                   # => '     Ada'
f"{'Ada':^7}"                   # => '  Ada  '

f"{'Ada':*<7}"                  # => 'Ada****'
f"{'Ada':*>7}"                  # => '****Ada'
f"{'Ada':*^7}"                  # => '**Ada**'

# = alignment places padding after the sign.

f"{-42:0=6d}"                   # => '-00042'

# Width is a minimum.

f"{123456:3d}"                  # => '123456'

# String precision limits maximum displayed length.

f"{'Python':.3}"                # => 'Pyt'
f"{'Python':>8.3}"              # => '     Pyt'


# -----------------------------------------------------------------------------
# 23.5 Signs and separators
# -----------------------------------------------------------------------------

f"{42:+d}"                      # => '+42'
f"{-42:+d}"                     # => '-42'

f"{42: d}"                      # => ' 42'
f"{-42: d}"                     # => '-42'

f"{1234567:,}"                  # => '1,234,567'
f"{1234567:_}"                  # => '1_234_567'

f"{1234567.89:,.2f}"            # => '1,234,567.89'

# z suppresses negative zero after rounding, Python 3.11+.

f"{-0.001:.2f}"                 # => '-0.00'
f"{-0.001:z.2f}"                # => '0.00'


# -----------------------------------------------------------------------------
# 23.6 Numeric presentation types
# -----------------------------------------------------------------------------

n = 255

f"{n:d}"                        # => '255'
f"{n:b}"                        # => '11111111'
f"{n:o}"                        # => '377'
f"{n:x}"                        # => 'ff'
f"{n:X}"                        # => 'FF'

f"{n:#b}"                       # => '0b11111111'
f"{n:#o}"                       # => '0o377'
f"{n:#x}"                       # => '0xff'
f"{n:#X}"                       # => '0XFF'

f"{65:c}"                       # => 'A'

f"{12345.6789:.2e}"             # => '1.23e+04'
f"{12345.6789:.2E}"             # => '1.23E+04'

f"{12345.6789:.4g}"             # => '1.235e+04'

f"{0.75:%}"                     # => '75.000000%'
f"{0.75:.0%}"                   # => '75%'
f"{0.125:.1%}"                  # => '12.5%'

# n uses locale-aware numeric formatting.

format(1234, "n")               # Depends on the active locale

# f"{3.14:d}"                   # ValueError
# f"{'abc':.2f}"                # ValueError


# -----------------------------------------------------------------------------
# 23.7 Dynamic format specifications
# -----------------------------------------------------------------------------

value = 3.14159265
precision = 3
width = 10

f"{value:.{precision}f}"        # => '3.142'

f"{value:{width}.{precision}f}" # => '     3.142'

specification = ",.2f"

f"{12345.678:{specification}}"  # => '12,345.68'

format(12345.678, specification)
# => '12,345.68'


# -----------------------------------------------------------------------------
# 23.8 Formatting a small table
# -----------------------------------------------------------------------------

print(f"{'Item':<12}{'Qty':>5}{'Price':>10}")
print("-" * 27)
print(f"{'Notebook':<12}{3:>5}{12.5:>10.2f}")
print(f"{'Pen':<12}{10:>5}{1.25:>10.2f}")

# Item          Qty     Price
# ---------------------------
# Notebook        3     12.50
# Pen            10      1.25


# -----------------------------------------------------------------------------
# 23.9 Older percentage formatting
# -----------------------------------------------------------------------------

"Hello %s" % "Ada"                     # => 'Hello Ada'
"Age %d" % 25                          # => 'Age 25'
"Price %.2f" % 3.5                     # => 'Price 3.50'
"%04d" % 7                             # => '0007'

"%s is %d" % ("Ada", 25)               # => 'Ada is 25'

"%(name)s is %(age)d" % {
    "name": "Ada",
    "age": 25,
}
# => 'Ada is 25'

"Progress %d%%" % 75                   # => 'Progress 75%'

"%r" % "Ada"                           # => "'Ada'"


# -----------------------------------------------------------------------------
# 23.10 Template strings — Python 3.14+
# -----------------------------------------------------------------------------

name = "Ada"

formatted = f"Hello, {name}!"
template = t"Hello, {name}!"

type(formatted)                        # => <class 'str'>
type(template)                         # => <class 'string.templatelib.Template'>

formatted                              # => 'Hello, Ada!'

template.strings                       # => ('Hello, ', '!')

template.interpolations[0].value       # => 'Ada'
template.interpolations[0].expression  # => 'name'

# Template strings preserve interpolation information for later processing.

price = 19.99

template = t"Price {price:.2f}"

template.interpolations[0].value        # => 19.99
template.interpolations[0].format_spec  # => '.2f'


# =============================================================================
# 24. OPERATOR PRECEDENCE REFERENCE
# =============================================================================

# Highest precedence first.
# Operators on the same line share a precedence level.

# (...) [...] {...}                   Grouping and displays
# x[i] x[a:b] x(...) x.attr          Subscription, call, attribute
# await x                            Await expression
# **                                 Exponentiation
# +x -x ~x                           Unary operators
# * @ / // %                         Multiplicative
# + -                                Additive
# << >>                              Bit shifts
# &                                  Bitwise AND
# ^                                  Bitwise XOR
# |                                  Bitwise OR
# in, not in, is, is not             Comparisons
# < <= > >= != ==                    Same comparison level
# not                                Logical negation
# and                                Logical AND
# or                                 Logical OR
# x if condition else y              Conditional expression
# lambda                             Anonymous function
# :=                                 Assignment expression

# Most binary operators group left to right.
# Exponentiation and conditional expressions group right to left.

2 + 3 * 4                       # => 14

2 ** 3 ** 2                     # => 512

-2 ** 2                         # => -4

1 << 2 + 1                      # => 8
1 << (2 + 1)                    # => 8

5 & 1 == 1                      # => True
(5 & 1) == 1                    # => True

not 1 == 2                      # => True

True or False and False          # => True

# Comparison chains have their own evaluation rules.

1 < 2 < 3                       # => True
(1 < 2) < 3                     # => True, for a different reason

# Evaluation order and operator precedence are separate ideas.

print("first") or print("second")

# first
# second

# print("first") returns None, so or evaluates the next expression.


# =============================================================================
# 25. USER INPUT
# =============================================================================

# input() returns a string, removing the final newline.

name = input("Name? ")

# User enters Ada

name                            # => 'Ada'
type(name)                      # => <class 'str'>

age = input("Age? ")

# User enters 25

age                             # => '25'
age + "1"                       # => '251'

# age + 1                       # TypeError

int(age) + 1                    # => 26

# Convert immediately when appropriate.

age = int(input("Age? "))

price = float(input("Price? "))

# Empty input

answer = input("Answer? ")

# User presses Enter

answer                          # => ''

# input() preserves other whitespace.

answer = input("Answer? ")

# User enters "  Ada  "

answer                          # => '  Ada  '
answer.strip()                  # => 'Ada'


# -----------------------------------------------------------------------------
# 25.1 Boolean input
# -----------------------------------------------------------------------------

# User enters "False"

bool("False")                   # => True

# Normalize text and compare it explicitly.

answer = input("Continue? ").strip().casefold()

if answer in ("yes", "y", "true", "1"):
    confirmed = True
elif answer in ("no", "n", "false", "0"):
    confirmed = False
else:
    confirmed = None


# -----------------------------------------------------------------------------
# 25.2 Numeric input validation
# -----------------------------------------------------------------------------

raw = input("Quantity? ").strip()

if raw.isascii() and raw.isdecimal():
    quantity = int(raw)
else:
    quantity = None

# Also specify acceptable lengths and ranges.

raw = "04"

if (
    1 <= len(raw) <= 2
    and raw.isascii()
    and raw.isdecimal()
    and 1 <= int(raw) <= 8
):
    quantity = int(raw)
else:
    quantity = None

quantity                        # => 4

# The length limit also prevents excessively large conversions.
# CPython can limit the number of digits in decimal int conversions.


# =============================================================================
# 26. READING AND UNDERSTANDING ERRORS
# =============================================================================

# SyntaxError — invalid grammar

# if True print("Hi")

# IndentationError — invalid indentation

# if True:
# print("Hi")

# NameError — unknown name

# print(nonexistent_variable)

# TypeError — incompatible types or operations

# "5" + 5
# len(42)
# 10()

# ValueError — acceptable type, unacceptable value

# int("hello")
# float("ten")
# "Python"[::0]

# IndexError — invalid sequence index

# "Python"[100]

# AttributeError — unavailable attribute

# "Python".append("!")
# (42).upper()

# ZeroDivisionError

# 10 / 0
# 10 // 0
# 10 % 0

# OverflowError

# int(float("inf"))

# UnicodeEncodeError

# "é".encode("ascii")

# UnicodeDecodeError

# b"\xff".decode("utf-8")

# EOFError — input stream ended unexpectedly

# input()

# Logic errors produce an incorrect answer without an exception.

quantity = 4

discount = 200 if quantity > 4 else 0

discount                        # => 0, incorrect for groups of four

discount = 200 if quantity >= 4 else 0

discount                        # => 200


# -----------------------------------------------------------------------------
# 26.1 Handling expected errors
# -----------------------------------------------------------------------------

# try attempts an operation.
# except handles a matching exception.

raw = "hello"

try:
    number = int(raw)
except ValueError:
    number = None

number                          # => None

raw = "42"

try:
    number = int(raw)
except ValueError:
    number = None

number                          # => 42

# Complete exception handling comes in Part 5.


# =============================================================================
# 27. INTRODUCTION TO WRITING FUNCTIONS
# =============================================================================

# def defines a function.
# Parentheses call it.
# The indented body runs when called.

def greet():
    print("Hello!")


greet()                         # Hello!
greet()                         # Hello!


# -----------------------------------------------------------------------------
# 27.1 Parameters and arguments
# -----------------------------------------------------------------------------

def greet(name):
    print(f"Hello, {name}!")


greet("Ada")                    # Hello, Ada!
greet("Grace")                  # Hello, Grace!

# name is a parameter.
# "Ada" is an argument.

def add(a, b):
    return a + b


add(2, 3)                       # => 5
add(10, 20)                     # => 30
add("Py", "thon")               # => 'Python'

add(a=2, b=3)                   # => 5
add(b=3, a=2)                   # => 5

# add(1)                        # TypeError
# add(1, 2, 3)                  # TypeError
# add(1, a=2)                   # TypeError


# -----------------------------------------------------------------------------
# 27.2 Returning values
# -----------------------------------------------------------------------------

def square(x):
    return x ** 2


square(5)                       # => 25
square(-5)                      # => 25

result = square(10)

result                          # => 100
result + 1                      # => 101

square(square(2))               # => 16


# -----------------------------------------------------------------------------
# 27.3 Printing versus returning
# -----------------------------------------------------------------------------

def print_sum(a, b):
    print(a + b)


def calculate_sum(a, b):
    return a + b


x = print_sum(2, 3)             # Prints 5
y = calculate_sum(2, 3)

x                               # => None
y                               # => 5

# x + 1                         # TypeError
y + 1                           # => 6

# Falling off the end of a function returns None.

def empty():
    pass


empty() is None                 # => True

def also_empty():
    return


also_empty() is None            # => True

# return 42                     # SyntaxError outside a function


# -----------------------------------------------------------------------------
# 27.4 Early returns
# -----------------------------------------------------------------------------

def safe_divide(a, b):
    if b == 0:
        return None

    return a / b


safe_divide(10, 2)              # => 5.0
safe_divide(10, 0)              # => None

def classify_number(n):
    if n < 0:
        return "negative"

    if n == 0:
        return "zero"

    return "positive"


classify_number(-10)            # => 'negative'
classify_number(0)              # => 'zero'
classify_number(10)             # => 'positive'

# return immediately ends the current function call.


# -----------------------------------------------------------------------------
# 27.5 Local names
# -----------------------------------------------------------------------------

x = 100

def example():
    x = 5
    return x


example()                       # => 5
x                               # => 100

# The local x belongs to the function call.


# -----------------------------------------------------------------------------
# 27.6 Default arguments
# -----------------------------------------------------------------------------

def greet(name="Guest"):
    return f"Hello, {name}!"


greet()                         # => 'Hello, Guest!'
greet("Ada")                    # => 'Hello, Ada!'

def power(number, exponent=2):
    return number ** exponent


power(5)                        # => 25
power(5, 3)                     # => 125
power(5, exponent=0)            # => 1

# def example(a=10, b):         # SyntaxError
#     pass

# Part 3 covers complete parameter syntax and default argument behavior.


# -----------------------------------------------------------------------------
# 27.7 Docstrings
# -----------------------------------------------------------------------------

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


celsius_to_fahrenheit(0)        # => 32.0
celsius_to_fahrenheit(100)      # => 212.0

celsius_to_fahrenheit.__doc__
# => 'Convert Celsius to Fahrenheit.'

help(celsius_to_fahrenheit)


# =============================================================================
# 28. PUTTING THE FOUNDATIONS TOGETHER
# =============================================================================

# -----------------------------------------------------------------------------
# Example 1 — Even or odd
# -----------------------------------------------------------------------------

def even_or_odd(number):
    return "even" if number % 2 == 0 else "odd"


even_or_odd(10)                 # => 'even'
even_or_odd(7)                  # => 'odd'
even_or_odd(-3)                 # => 'odd'
even_or_odd(0)                  # => 'even'


# -----------------------------------------------------------------------------
# Example 2 — Palindrome checker
# -----------------------------------------------------------------------------

def is_palindrome(text):
    cleaned = text.casefold().replace(" ", "")
    return cleaned == cleaned[::-1]


is_palindrome("racecar")        # => True
is_palindrome("Race Car")       # => True
is_palindrome("Python")         # => False


# -----------------------------------------------------------------------------
# Example 3 — Username validator
# -----------------------------------------------------------------------------

# Require 3–15 ASCII characters.
# Begin with a letter, followed by letters, digits or underscores.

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
valid_username("x")             # => False
valid_username("")              # => False
valid_username("user-name")      # => False


# -----------------------------------------------------------------------------
# Example 4 — Time conversion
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
# Example 5 — Money formatting
# -----------------------------------------------------------------------------

def money(cents):
    sign = "-" if cents < 0 else ""

    dollars, remainder = divmod(abs(cents), 100)

    return f"{sign}${dollars:,}.{remainder:02d}"


money(0)                        # => '$0.00'
money(5)                        # => '$0.05'
money(99)                       # => '$0.99'
money(100)                      # => '$1.00'
money(1250)                     # => '$12.50'
money(-1250)                    # => '-$12.50'
money(-5)                       # => '-$0.05'
money(123456789)                # => '$1,234,567.89'


# -----------------------------------------------------------------------------
# Example 6 — Parsing a key-value pair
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


parse_setting("name=Ada")           # => ('name', 'Ada')
parse_setting(" age = 25 ")         # => ('age', '25')
parse_setting("equation=x=y")       # => ('equation', 'x=y')
parse_setting("empty=")             # => ('empty', '')
parse_setting("=invalid")           # => None
parse_setting("invalid")            # => None


# =============================================================================
# 29. PART 1 PROJECT — OBSERVATORY TICKET CALCULATOR
# =============================================================================

# Prices
# Adult $12.50, child $7.50.
# Accept 1–8 tickets.
# Take $2.00 off an order of at least four tickets.
# Accept category:quantity, ignoring surrounding whitespace and case.
# Return integer cents or None for invalid input.


ADULT_PRICE = 1250
CHILD_PRICE = 750
GROUP_MINIMUM = 4
GROUP_DISCOUNT = 200


# Step 1 — Parse one order.

order = "  ChILD : 04 "

category, separator, quantity_text = order.partition(":")

category                            # => '  ChILD '
separator                           # => ':'
quantity_text                       # => ' 04 '


# Step 2 — Normalize the fields.

category = category.strip().casefold()
quantity_text = quantity_text.strip()

category                            # => 'child'
quantity_text                       # => '04'


# Step 3 — Validate the text.

1 <= len(quantity_text) <= 2        # => True
quantity_text.isascii()             # => True
quantity_text.isdecimal()           # => True


# Step 4 — Convert to an integer.

quantity = int(quantity_text)

quantity                            # => 4
1 <= quantity <= 8                  # => True


# Step 5 — Determine the price.

if category == "adult":
    unit_price = ADULT_PRICE
elif category == "child":
    unit_price = CHILD_PRICE
else:
    unit_price = None

unit_price                          # => 750


# Step 6 — Calculate the discount.

subtotal = unit_price * quantity

discount = GROUP_DISCOUNT if quantity >= GROUP_MINIMUM else 0

total = subtotal - discount

subtotal                            # => 3000
discount                            # => 200
total                               # => 2800

money(total)                        # => '$28.00'


# -----------------------------------------------------------------------------
# Complete implementation
# -----------------------------------------------------------------------------

def ticket_total(order):
    """Return total cents for an order string, or None if invalid."""

    category, separator, quantity_text = order.partition(":")

    if not separator:
        return None

    category = category.strip().casefold()
    quantity_text = quantity_text.strip()

    if not 1 <= len(quantity_text) <= 2:
        return None

    if not (quantity_text.isascii() and quantity_text.isdecimal()):
        return None

    quantity = int(quantity_text)

    if not 1 <= quantity <= 8:
        return None

    if category == "adult":
        unit_price = ADULT_PRICE
    elif category == "child":
        unit_price = CHILD_PRICE
    else:
        return None

    total = quantity * unit_price

    if quantity >= GROUP_MINIMUM:
        total -= GROUP_DISCOUNT

    return total


# Valid inputs

ticket_total("adult:1")             # => 1250
ticket_total("adult:2")             # => 2500
ticket_total("child:3")             # => 2250
ticket_total("child:4")             # => 2800
ticket_total("adult:4")             # => 4800
ticket_total("adult:8")             # => 9800

ticket_total("  ChILD : 04 ")       # => 2800
ticket_total("ADULT:02")            # => 2500

# Invalid inputs

ticket_total("")                    # => None
ticket_total("adult")               # => None
ticket_total("adult:")              # => None
ticket_total(":2")                  # => None

ticket_total("adult:0")             # => None
ticket_total("adult:9")             # => None
ticket_total("adult:004")           # => None

ticket_total("adult:-1")            # => None
ticket_total("adult:+2")            # => None
ticket_total("adult:2.5")           # => None

ticket_total("adult:2:3")           # => None
ticket_total("adult:²")             # => None
ticket_total("adult:٤")             # => None

ticket_total("robot:3")             # => None


# -----------------------------------------------------------------------------
# Interactive version
# -----------------------------------------------------------------------------

order = input("Enter an order, e.g. adult:3 > ")

amount = ticket_total(order)

if amount is None:
    print("Invalid order.")
else:
    print(f"Total {money(amount)}")


# =============================================================================
# 30. PART 1 MASTERY EXERCISES
# =============================================================================

# Attempt these without looking back at the corresponding examples.


# -----------------------------------------------------------------------------
# A. Predict the results before running them.
# -----------------------------------------------------------------------------

2 + 3 * 4 ** 2

-2 ** 4

2 ** 3 ** 2

17 // -5

17 % -5

int(-3.9)

round(4.5)

0.1 + 0.2 == 0.3

True + True + False

bool("False")

bool("   ".strip())

0 or "default"

"hello" and 42

None or 0 or "Python"

1 != 2 != 1

"Python"[::-2]

"Python"[5:-1:-1]

"observatory"[1:8:2]

"banana".count("ana")

"banana".find("x")

"test.txt".rstrip(".txt")

"abca".strip("ab")

" a  b ".split(" ")

" a  b ".split()

"²".isdigit()

"²".isdecimal()

f"{5 / 8:.1%}"

f"{-42:05d}"

12 & 10

12 | 10

12 ^ 10

~7

-5 >> 1

(13).bit_count()

(1.25).as_integer_ratio()

(3 + 4j).conjugate()


# -----------------------------------------------------------------------------
# B. Find and repair each bug.
# -----------------------------------------------------------------------------

# Bug 1

age = input("Age? ")
print(age + 1)


# Bug 2

word = "Python"
word[0] = "J"


# Bug 3

color = "green"

if color == "red" or "blue":
    print("Accepted")


# Bug 4

price = 0
final_price = price or 100


# Bug 5

filename = "test.txt"
filename = filename.rstrip(".txt")


# Bug 6

def calculate_total(price, quantity):
    print(price * quantity)


total = calculate_total(10, 3)
print(total + 5)


# Bug 7

text = "Python"

if text.find("P"):
    print("Found")


# Bug 8

quantity = "²"

if quantity.isdigit():
    print(int(quantity))


# Bug 9

if length := len("Python") > 3:
    print(length)               # Intended output is 6


# Bug 10

temperature = 25

if temperature > 10:
    print("Warm")
elif temperature > 20:
    print("Hot")


# -----------------------------------------------------------------------------
# C. Implement these functions independently.
# -----------------------------------------------------------------------------

# 1. Convert Celsius to Fahrenheit.

def to_fahrenheit(celsius):
    pass


to_fahrenheit(0)                # Expected 32
to_fahrenheit(100)              # Expected 212


# 2. Return the larger of two numbers without max().

def larger(a, b):
    pass


larger(5, 10)                   # Expected 10
larger(-5, -10)                 # Expected -5
larger(7, 7)                    # Expected 7


# 3. Determine whether a year is a leap year.
# Divisible by 4, except centuries unless divisible by 400.

def is_leap_year(year):
    pass


is_leap_year(2024)              # Expected True
is_leap_year(2025)              # Expected False
is_leap_year(1900)              # Expected False
is_leap_year(2000)              # Expected True


# 4. Normalize a sentence into a URL-friendly slug.

def make_slug(text):
    pass


make_slug("  Learn   Python Today  ")
# Expected 'learn-python-today'


# 5. Extract a file extension using the final dot.
# Return None for a filename without an extension.

def extension(filename):
    pass


extension("report.pdf")         # Expected 'pdf'
extension("report.2026.csv")    # Expected 'csv'
extension("README")             # Expected None
extension("file.")              # Expected None


# 6. Convert an integer to an eight-bit binary string.
# Reject values outside 0–255.

def binary_byte(number):
    pass


binary_byte(5)                  # Expected '00000101'
binary_byte(255)                # Expected '11111111'
binary_byte(256)                # Expected None
binary_byte(-1)                 # Expected None


# 7. Write a four-operation calculator.
# Reject invalid operators and division by zero.

def calculate(a, operator, b):
    pass


calculate(10, "+", 5)           # Expected 15
calculate(10, "-", 5)           # Expected 5
calculate(10, "*", 5)           # Expected 50
calculate(10, "/", 5)           # Expected 2.0
calculate(10, "/", 0)           # Expected None
calculate(10, "?", 5)           # Expected None


# -----------------------------------------------------------------------------
# D. Independent project — Telescope rental calculator
# -----------------------------------------------------------------------------

# Input format      scope:minutes
# Valid minutes     1–180
# Price             350 cents per STARTED 15-minute block
# Validation        Same formatting rules as the ticket calculator
# Return            Integer cents, or None for invalid input

def rental_total(order):
    pass


rental_total("scope:1")         # Expected 350
rental_total("scope:15")        # Expected 350
rental_total("scope:16")        # Expected 700
rental_total("scope:30")        # Expected 700
rental_total("scope:31")        # Expected 1050
rental_total("scope:180")       # Expected 4200

rental_total(" SCOPE : 015 ")   # Expected 350

rental_total("scope:0")         # Expected None
rental_total("scope:181")       # Expected None
rental_total("scope:-1")        # Expected None
rental_total("scope:1.5")       # Expected None
rental_total("camera:15")       # Expected None
rental_total("scope:")          # Expected None
rental_total("")                # Expected None

# Hint — investigate divmod(minutes, 15).


# -----------------------------------------------------------------------------
# E. Modify the ticket calculator.
# -----------------------------------------------------------------------------

# Replace the existing discount rule.
# Discount 50 cents PER TICKET for orders of FIVE or more.

ticket_total("child:4")         # New expected result 3000
ticket_total("child:5")         # New expected result 3500
ticket_total("adult:8")         # New expected result 9600

# Preserve the existing validation behavior.


# =============================================================================
# END OF PART 1 OF 6
# =============================================================================
#
# Before proceeding, independently complete sections A–E.
# Explain each result, including the errors and boundary cases.
# Rebuild both calculators without copying their implementations.
#
# NEXT — PART 2 OF 6
#
# Data structures, their complete public method inventories,
# slicing, mutation, copying, hashing, iteration, loops,
# comprehensions, pattern matching, sorting and algorithms.
# =============================================================================

