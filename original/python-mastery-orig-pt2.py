# =============================================================================
# PYTHON IN SIX PARTS
# PART 2 OF 6 — DATA STRUCTURES, ITERATION AND CONTROL FLOW
# =============================================================================
# Python 3.14
#
# Read examples individually, from top to bottom.
# => indicates a result.
# Error examples are intentional.
#
# =============================================================================
# CONTENTS
# =============================================================================
#
# 01. Collections, sequences and iterables
# 02. Lists
# 03. List indexing, slicing and mutation
# 04. All list methods
# 05. Tuples
# 06. Packing and unpacking
# 07. Ranges
# 08. Slice objects
# 09. for loops
# 10. while loops
# 11. break, continue, pass and loop else
# 12. enumerate, zip and reversed
# 13. Aggregation and iterable built-ins
# 14. Sorting
# 15. Dictionaries
# 16. Dictionary views
# 17. Hashing and hashability
# 18. Sets
# 19. Frozen sets
# 20. Comprehensions
# 21. Generator expressions
# 22. Nested data structures
# 23. References, shallow copying and deep copying
# 24. Structural pattern matching
# 25. Bytes
# 26. Bytearrays
# 27. Memory views
# 28. Specialized collections
# 29. Arrays
# 30. Stacks, queues and heaps
# 31. Binary search and sorted insertion
# 32. Searching and sorting algorithms
# 33. Trees and graphs
# 34. Time and space complexity
# 35. Practical programming patterns
# 36. Complete project
# 37. Mastery exercises


# =============================================================================
# 1. COLLECTIONS, SEQUENCES AND ITERABLES
# =============================================================================

# A collection stores multiple objects.

numbers = [10, 20, 30]
names = ("Ada", "Grace", "Alan")
person = {"name": "Ada", "age": 25}
colors = {"red", "green", "blue"}

# A sequence has an ordered arrangement of elements.

"Python"                # str
[1, 2, 3]               # list
(1, 2, 3)               # tuple
range(3)                # range
b"abc"                  # bytes
bytearray(b"abc")       # bytearray

# A mapping associates keys with values.

{"name": "Ada", "age": 25}

# A set stores distinct elements.

{1, 2, 3}
frozenset({1, 2, 3})

# An iterable can supply elements one at a time.

list("ABC")             # => ['A', 'B', 'C']
list((1, 2, 3))         # => [1, 2, 3]
list(range(4))          # => [0, 1, 2, 3]

# Common properties
#
# Type         Ordered    Mutable    Duplicates    Indexing
#
# str          Yes        No         Yes           Yes
# list         Yes        Yes        Yes           Yes
# tuple        Yes        No         Yes           Yes
# range        Yes        No         No            Yes
# dict         Yes        Yes        Values        By key
# set          No         Yes        No            No
# frozenset    No         No         No            No
# bytes        Yes        No         Yes           Yes
# bytearray    Yes        Yes        Yes           Yes
# memoryview   Yes        Depends    Yes           Yes
#
# Dictionary ordering follows insertion order.
# Set iteration order is unspecified.


# =============================================================================
# 2. LISTS — list
# =============================================================================

# Lists are ordered, mutable sequences.

numbers = [1, 2, 3, 4, 5]

numbers                         # => [1, 2, 3, 4, 5]
type(numbers)                   # => <class 'list'>

# Empty lists

empty = []
empty = list()

bool([])                        # => False
bool([0])                       # => True
bool([None])                    # => True

# Lists can contain different types.

mixed = [42, "Python", True, None, 3.14]

mixed[0]                        # => 42
mixed[1]                        # => 'Python'
mixed[2]                        # => True

# Lists can contain duplicate values.

[1, 1, 2, 2, 3, 3]

# Lists can contain other lists.

nested = [[1, 2], [3, 4]]

nested[0]                       # => [1, 2]
nested[0][1]                    # => 2

# Multiline list syntax

languages = [
    "Python",
    "JavaScript",
    "Rust",
]

# Trailing commas are permitted.

[1, 2, 3,]                     # => [1, 2, 3]
[1,]                           # => [1]

# Missing commas between string literals concatenate them.

["red" "blue"]                 # => ['redblue']
["red", "blue"]                # => ['red', 'blue']


# -----------------------------------------------------------------------------
# 2.1 The list() constructor
# -----------------------------------------------------------------------------

list()                         # => []

list("Python")                 # => ['P', 'y', 't', 'h', 'o', 'n']

list((1, 2, 3))                # => [1, 2, 3]

list(range(5))                 # => [0, 1, 2, 3, 4]

list({"a": 1, "b": 2})         # => ['a', 'b']

list(b"ABC")                   # => [65, 66, 67]

# list(42)                     # TypeError
# list(1, 2, 3)                # TypeError

# list() accepts one iterable, or no arguments.


# -----------------------------------------------------------------------------
# 2.2 List operations
# -----------------------------------------------------------------------------

a = [1, 2, 3]
b = [4, 5, 6]

len(a)                          # => 3

a + b                           # => [1, 2, 3, 4, 5, 6]

a * 2                           # => [1, 2, 3, 1, 2, 3]
2 * a                           # => [1, 2, 3, 1, 2, 3]

a * 0                           # => []
a * -1                          # => []

# a + (4, 5)                    # TypeError
# a + 4                         # TypeError
# a * 1.5                       # TypeError

a + [4]                         # => [1, 2, 3, 4]

# Concatenation creates a new list.

a                               # => [1, 2, 3]

# Membership

2 in a                          # => True
5 in a                          # => False
5 not in a                      # => True

[1, 2] in [1, 2, 3]             # => False
[1, 2] in [[1, 2], [3]]         # => True

# Unlike string membership, list membership tests whole elements.


# -----------------------------------------------------------------------------
# 2.3 List comparisons
# -----------------------------------------------------------------------------

[1, 2] == [1, 2]                # => True
[1, 2] == [2, 1]                # => False
[1, 2] == (1, 2)                # => False

[1, 2] < [1, 3]                 # => True
[1, 2] < [1, 2, 3]              # => True
[2] > [1, 1000]                 # => True

# Comparisons examine corresponding elements until they differ.

[1, "abc"] < [2, 100]           # => True

# [1, "abc"] < [1, 100]         # TypeError
# [1, 2] < (1, 2)               # TypeError


# =============================================================================
# 3. LIST INDEXING, SLICING AND MUTATION
# =============================================================================

numbers = [10, 20, 30, 40, 50]

# Value           10    20    30    40    50
# Positive         0     1     2     3     4
# Negative        -5    -4    -3    -2    -1

numbers[0]                       # => 10
numbers[2]                       # => 30
numbers[-1]                      # => 50
numbers[-3]                      # => 30

# numbers[5]                     # IndexError
# numbers[-6]                    # IndexError

numbers[1:4]                     # => [20, 30, 40]
numbers[:3]                      # => [10, 20, 30]
numbers[2:]                      # => [30, 40, 50]

numbers[::2]                     # => [10, 30, 50]
numbers[::-1]                    # => [50, 40, 30, 20, 10]
numbers[4:1:-1]                  # => [50, 40, 30]

numbers[100:]                    # => []
numbers[:100]                    # => [10, 20, 30, 40, 50]


# -----------------------------------------------------------------------------
# 3.1 Replacing individual elements
# -----------------------------------------------------------------------------

numbers = [10, 20, 30]

numbers[0] = 100

numbers                          # => [100, 20, 30]

numbers[-1] = 300

numbers                          # => [100, 20, 300]

# numbers[3] = 400               # IndexError

# An individual index must already exist.


# -----------------------------------------------------------------------------
# 3.2 Slice assignment
# -----------------------------------------------------------------------------

numbers = [10, 20, 30, 40, 50]

numbers[1:3] = [200, 300]

numbers                          # => [10, 200, 300, 40, 50]

# A regular slice can change the list's length.

numbers[1:3] = [99]

numbers                          # => [10, 99, 40, 50]

numbers[1:2] = [1, 2, 3, 4]

numbers                          # => [10, 1, 2, 3, 4, 40, 50]

# Inserting without replacing existing elements.

a = [1, 4]

a[1:1] = [2, 3]

a                                # => [1, 2, 3, 4]

a[:0] = [-1, 0]

a                                # => [-1, 0, 1, 2, 3, 4]

a[len(a):] = [5, 6]

a                                # => [-1, 0, 1, 2, 3, 4, 5, 6]

# Slice assignment accepts an iterable.

a = [1, 2, 3]

a[1:2] = "ABC"

a                                # => [1, 'A', 'B', 'C', 3]

# a[1:2] = 100                   # TypeError


# -----------------------------------------------------------------------------
# 3.3 Extended slice assignment
# -----------------------------------------------------------------------------

a = [0, 1, 2, 3, 4, 5]

a[::2] = [10, 20, 30]

a                                # => [10, 1, 20, 3, 30, 5]

a[1::2] = [100, 200, 300]

a                                # => [10, 100, 20, 200, 30, 300]

# For a step other than 1, replacement lengths must match.

# a[::2] = [99]                  # ValueError

a = [1, 2, 3]

a[::-1] = [10, 20, 30]

a                                # => [30, 20, 10]


# -----------------------------------------------------------------------------
# 3.4 Deleting elements
# -----------------------------------------------------------------------------

a = [10, 20, 30, 40, 50]

del a[0]

a                                # => [20, 30, 40, 50]

del a[-1]

a                                # => [20, 30, 40]

del a[1:3]

a                                # => [20]

# Assigning an empty iterable to a regular slice also removes elements.

a = [1, 2, 3, 4]

a[1:3] = []

a                                # => [1, 4]

a = [0, 1, 2, 3, 4, 5]

del a[::2]

a                                # => [1, 3, 5]

del a[:]

a                                # => []

del a

# a                              # NameError


# =============================================================================
# 4. ALL 11 PUBLIC LIST METHODS
# =============================================================================

# -----------------------------------------------------------------------------
# 01. append(object)
# -----------------------------------------------------------------------------

a = [1, 2]

a.append(3)

a                                # => [1, 2, 3]

a.append([4, 5])

a                                # => [1, 2, 3, [4, 5]]

# append adds exactly one object.

# a.append(6, 7)                 # TypeError

result = a.append(6)

result                           # => None


# -----------------------------------------------------------------------------
# 02. extend(iterable)
# -----------------------------------------------------------------------------

a = [1, 2]

a.extend([3, 4])

a                                # => [1, 2, 3, 4]

a.extend((5, 6))

a                                # => [1, 2, 3, 4, 5, 6]

a.extend("AB")

a                                # => [1, 2, 3, 4, 5, 6, 'A', 'B']

a.extend({"x": 1, "y": 2})

a[-2:]                           # => ['x', 'y']

# append versus extend

a = [1]
a.append([2, 3])

a                                # => [1, [2, 3]]

a = [1]
a.extend([2, 3])

a                                # => [1, 2, 3]

# += behaves like extend for ordinary lists.

a += (4, 5)

a                                # => [1, 2, 3, 4, 5]

# a + (6, 7)                     # TypeError


# -----------------------------------------------------------------------------
# 03. insert(index, object)
# -----------------------------------------------------------------------------

a = [10, 30]

a.insert(1, 20)

a                                # => [10, 20, 30]

a.insert(0, 5)

a                                # => [5, 10, 20, 30]

a.insert(-1, 25)

a                                # => [5, 10, 20, 25, 30]

# Insert positions are clipped to the list boundaries.

a.insert(999, 40)
a.insert(-999, 0)

a                                # => [0, 5, 10, 20, 25, 30, 40]


# -----------------------------------------------------------------------------
# 04. remove(value)
# -----------------------------------------------------------------------------

a = [10, 20, 20, 30]

a.remove(20)

a                                # => [10, 20, 30]

# Only the first equal element is removed.

# a.remove(999)                  # ValueError

a = [True, 1, 2]

a.remove(1)

a                                # => [1, 2]

# True == 1, so True was removed first.


# -----------------------------------------------------------------------------
# 05. pop(index=-1)
# -----------------------------------------------------------------------------

a = [10, 20, 30]

a.pop()                          # => 30
a                                # => [10, 20]

a.pop(0)                         # => 10
a                                # => [20]

a.pop(-1)                        # => 20
a                                # => []

# a.pop()                        # IndexError

# pop removes and returns an element.
# remove searches for a value and returns None.


# -----------------------------------------------------------------------------
# 06. clear()
# -----------------------------------------------------------------------------

a = [1, 2, 3]

a.clear()

a                                # => []

# Equivalent to del a[:].

a = [1, 2, 3]
b = a

a.clear()

b                                # => []

# Reassignment behaves differently.

a = [1, 2, 3]
b = a

a = []

b                                # => [1, 2, 3]


# -----------------------------------------------------------------------------
# 07. index(value, start=0, stop=len(list))
# -----------------------------------------------------------------------------

a = [10, 20, 30, 20, 40]

a.index(20)                      # => 1
a.index(20, 2)                   # => 3
a.index(20, 2, 4)                # => 3
a.index(20, -2)                  # => 3

# a.index(99)                    # ValueError
# a.index(20, 2, 3)              # ValueError

# The returned index refers to the original list.


# -----------------------------------------------------------------------------
# 08. count(value)
# -----------------------------------------------------------------------------

a = [1, 2, 2, 3, 2]

a.count(2)                       # => 3
a.count(99)                      # => 0

[True, 1, 1.0, False].count(1)   # => 3


# -----------------------------------------------------------------------------
# 09. reverse()
# -----------------------------------------------------------------------------

a = [1, 2, 3]

a.reverse()

a                                # => [3, 2, 1]

result = a.reverse()

result                           # => None
a                                # => [1, 2, 3]

a[::-1]                          # => [3, 2, 1]
a                                # => [1, 2, 3]


# -----------------------------------------------------------------------------
# 10. sort(*, key=None, reverse=False)
# -----------------------------------------------------------------------------

a = [3, 1, 4, 2]

a.sort()

a                                # => [1, 2, 3, 4]

a.sort(reverse=True)

a                                # => [4, 3, 2, 1]

words = ["elephant", "cat", "dog", "a"]

words.sort(key=len)

words                            # => ['a', 'cat', 'dog', 'elephant']

# Sorting mutates the list and returns None.

a = [3, 2, 1]

result = a.sort()

result                           # => None
a                                # => [1, 2, 3]

# a.sort(True)                   # TypeError, keyword-only options

# Avoid reading or modifying a list from its sorting callback.


# -----------------------------------------------------------------------------
# 11. copy()
# -----------------------------------------------------------------------------

a = [1, 2, 3]

b = a.copy()
c = a[:]
d = list(a)

a == b                           # => True
a is b                           # => False

b.append(4)

a                                # => [1, 2, 3]
b                                # => [1, 2, 3, 4]

# These are shallow copies. Nested objects can remain shared.


# =============================================================================
# 5. TUPLES — tuple
# =============================================================================

# Tuples are immutable ordered sequences.

point = (10, 20)

point                            # => (10, 20)
type(point)                      # => <class 'tuple'>

point[0]                         # => 10
point[-1]                        # => 20

# Parentheses are often optional.

point = 10, 20

point                            # => (10, 20)

# Empty and single-element tuples

()                               # => ()
tuple()                          # => ()

(42)                             # => 42
(42,)                            # => (42,)
42,                              # => (42,)

type((42))                       # => <class 'int'>
type((42,))                      # => <class 'tuple'>


# -----------------------------------------------------------------------------
# 5.1 Tuple construction
# -----------------------------------------------------------------------------

tuple([1, 2, 3])                 # => (1, 2, 3)
tuple("ABC")                     # => ('A', 'B', 'C')
tuple(range(4))                  # => (0, 1, 2, 3)

tuple({"a": 1, "b": 2})          # => ('a', 'b')

# tuple(1, 2, 3)                 # TypeError

a = (1, 2)

a + (3, 4)                       # => (1, 2, 3, 4)
a * 3                            # => (1, 2, 1, 2, 1, 2)

a[::-1]                          # => (2, 1)
1 in a                           # => True

# a[0] = 100                     # TypeError
# del a[0]                       # TypeError
# a.append(3)                    # AttributeError

a += (3,)

a                                # => (1, 2, 3)

# += creates a new tuple here.


# -----------------------------------------------------------------------------
# 5.2 All tuple methods
# -----------------------------------------------------------------------------

a = (1, 2, 2, 3, 2)

a.count(2)                       # => 3
a.count(99)                      # => 0

a.index(2)                       # => 1
a.index(2, 2)                    # => 2
a.index(2, 3, 5)                 # => 4

# a.index(99)                    # ValueError


# -----------------------------------------------------------------------------
# 5.3 Immutability is shallow
# -----------------------------------------------------------------------------

data = ([1, 2], [3, 4])

data[0].append(99)

data                             # => ([1, 2, 99], [3, 4])

# data[0] = []                   # TypeError

# The tuple still references the same two lists.

# A particularly subtle augmented assignment case.

t = ([1, 2],)

try:
    t[0] += [3]
except TypeError:
    pass

t                                # => ([1, 2, 3],)

# The list changed before assignment back into the tuple failed.


# =============================================================================
# 6. PACKING AND UNPACKING
# =============================================================================

# Packing combines values.

coordinates = 10, 20, 30

coordinates                     # => (10, 20, 30)

# Unpacking distributes values.

x, y, z = coordinates

x                               # => 10
y                               # => 20
z                               # => 30

# Works with any suitable iterable.

a, b = [1, 2]
x, y = "AB"
first, second = range(2)

a                               # => 1
y                               # => 'B'
second                          # => 1

# Dictionary unpacking supplies keys.

a, b = {"name": "Ada", "age": 25}

a                               # => 'name'
b                               # => 'age'


# -----------------------------------------------------------------------------
# 6.1 Extended unpacking
# -----------------------------------------------------------------------------

first, *rest = [1, 2, 3, 4]

first                           # => 1
rest                            # => [2, 3, 4]

*remaining, last = [1, 2, 3, 4]

remaining                       # => [1, 2, 3]
last                            # => 4

first, *middle, last = "Python"

first                           # => 'P'
middle                          # => ['y', 't', 'h', 'o']
last                            # => 'n'

a, *b, c = [1, 2]

b                               # => []

# The starred target receives a list, even from a tuple or string.

*a, = (1, 2, 3)

a                               # => [1, 2, 3]

# a, b = [1]                    # ValueError
# a, b = [1, 2, 3]              # ValueError
# a, *b, *c = [1, 2, 3]         # SyntaxError


# -----------------------------------------------------------------------------
# 6.2 Nested unpacking
# -----------------------------------------------------------------------------

data = ("Ada", (25, "London"))

name, (age, city) = data

name                            # => 'Ada'
age                             # => 25
city                            # => 'London'

(a, b), (c, d) = [[1, 2], [3, 4]]

a, b, c, d                      # => (1, 2, 3, 4)

[first, *rest], last = [[1, 2, 3], 4]

first                           # => 1
rest                            # => [2, 3]
last                            # => 4

# _ conventionally indicates an unused value.

name, _, city = ("Ada", 25, "London")

name                            # => 'Ada'
city                            # => 'London'

# Outside pattern matching, _ is an ordinary variable.


# -----------------------------------------------------------------------------
# 6.3 Unpacking inside collection literals
# -----------------------------------------------------------------------------

a = [1, 2]
b = [3, 4]

[*a, *b]                        # => [1, 2, 3, 4]

[0, *a, 99, *b]                 # => [0, 1, 2, 99, 3, 4]

(*a, *b)                        # => (1, 2, 3, 4)

{*a, *b}                        # => {1, 2, 3, 4}

[*"ABC"]                        # => ['A', 'B', 'C']

[*range(3), *range(3)]          # => [0, 1, 2, 0, 1, 2]

# Multiple starred expressions are allowed in displays.

# Dictionary unpacking uses **.

a = {"x": 1}
b = {"y": 2}

{**a, **b}                      # => {'x': 1, 'y': 2}

{**a, "x": 99}                  # => {'x': 99}

# Unpacking in a call

numbers = [10, 20, 30]

print(*numbers)                 # 10 20 30
print(*numbers, sep="-")        # 10-20-30


# =============================================================================
# 7. RANGES — range
# =============================================================================

# range(stop)
# range(start, stop)
# range(start, stop, step)

range(5)                        # => range(0, 5)

list(range(5))                  # => [0, 1, 2, 3, 4]

list(range(1, 6))               # => [1, 2, 3, 4, 5]

list(range(0, 10, 2))           # => [0, 2, 4, 6, 8]

list(range(1, 10, 2))           # => [1, 3, 5, 7, 9]

# Stop is always excluded.

list(range(3, 3))               # => []
list(range(5, 2))               # => []

# Negative steps

list(range(5, 0, -1))           # => [5, 4, 3, 2, 1]
list(range(5, -1, -1))          # => [5, 4, 3, 2, 1, 0]

list(range(0, -5, -1))          # => [0, -1, -2, -3, -4]

list(range(1, 10, -1))          # => []

# range(0, 10, 0)               # ValueError
# range(1.5, 5.5)               # TypeError
# range(stop=5)                 # TypeError

# Arguments must support integer indexing via __index__.

list(range(True))               # => [0]


# -----------------------------------------------------------------------------
# 7.1 Range attributes and methods
# -----------------------------------------------------------------------------

r = range(2, 12, 2)

r.start                         # => 2
r.stop                          # => 12
r.step                          # => 2

list(r)                         # => [2, 4, 6, 8, 10]

len(r)                          # => 5

r[0]                            # => 2
r[-1]                           # => 10
r[2]                            # => 6

r.index(6)                      # => 2
r.count(6)                      # => 1
r.count(7)                      # => 0

# r.index(7)                    # ValueError

6 in r                          # => True
7 in r                          # => False

6.0 in r                        # => True

# Equality can permit non-integer membership.
# Ordinary integer membership uses efficient arithmetic.


# -----------------------------------------------------------------------------
# 7.2 Range slicing and equality
# -----------------------------------------------------------------------------

r = range(0, 10, 2)

list(r)                         # => [0, 2, 4, 6, 8]

r[1:4]                          # => range(2, 8, 2)

list(r[::-1])                   # => [8, 6, 4, 2, 0]

type(r[:2])                     # => <class 'range'>

# Ranges compare by their sequences of values.

range(5) == range(0, 5, 1)      # => True
range(0, 3, 2) == range(0, 4, 2)
# => True

range(0) == range(10, 5)        # => True

range(3) == [0, 1, 2]           # => False

# range(3) + range(3)           # TypeError
# range(3) * 2                  # TypeError


# -----------------------------------------------------------------------------
# 7.3 Memory efficiency
# -----------------------------------------------------------------------------

r = range(1_000_000_000_000)

r[0]                            # => 0
r[-1]                           # => 999999999999

999_999_999_999 in r             # => True

# range stores its parameters without materializing every integer.

huge = range(10 ** 100)

huge[5]                         # => 5

# len(huge)                     # OverflowError in CPython

# Avoid converting enormous ranges into lists.


# =============================================================================
# 8. SLICE OBJECTS — slice
# =============================================================================

# sequence[start:stop:step] creates a slice object internally.

s = slice(1, 5, 2)

s.start                         # => 1
s.stop                          # => 5
s.step                          # => 2

"Python"[s]                     # => 'yh'

[10, 20, 30, 40, 50][s]         # => [20, 40]

# Reusable slices

first_three = slice(3)
last_three = slice(-3, None)
every_other = slice(None, None, 2)
backwards = slice(None, None, -1)

"Python"[first_three]           # => 'Pyt'
"Python"[last_three]            # => 'hon'
"Python"[every_other]           # => 'Pto'
"Python"[backwards]             # => 'nohtyP'

# slice(stop) implies start=None and step=None.

slice(5).start                  # => None
slice(5).stop                   # => 5
slice(5).step                   # => None


# -----------------------------------------------------------------------------
# 8.1 slice.indices(length)
# -----------------------------------------------------------------------------

s = slice(1, 100, 2)

s.indices(5)                    # => (1, 5, 2)

list(range(*s.indices(5)))      # => [1, 3]

s = slice(-3, None)

s.indices(10)                   # => (7, 10, 1)

s = slice(None, None, -1)

s.indices(5)                    # => (4, -1, -1)

list(range(*s.indices(5)))      # => [4, 3, 2, 1, 0]

# Normalized bounds are intended for range().

"abcde"[s]                      # => 'edcba'
"abcde"[4:-1:-1]               # => ''

# Slice construction defers some validation.

bad = slice(None, None, 0)      # Construction succeeds

# "abc"[bad]                    # ValueError
# bad.indices(3)                # ValueError
# slice(3).indices(-1)          # ValueError

slice(1, 5) == slice(1, 5)      # => True

# Since Python 3.12, slices with hashable components are hashable.

hash(slice(1, 5, 2))            # => An integer


# =============================================================================
# 9. FOR LOOPS
# =============================================================================

# for target in iterable:
#     statements

for number in [10, 20, 30]:
    print(number)

# 10
# 20
# 30

for letter in "ABC":
    print(letter)

# A
# B
# C

for number in range(3):
    print(number)

# 0
# 1
# 2

for number in range(5, 0, -1):
    print(number, end=" ")

# 5 4 3 2 1


# -----------------------------------------------------------------------------
# 9.1 Accumulating results
# -----------------------------------------------------------------------------

numbers = [10, 20, 30, 40]

total = 0

for number in numbers:
    total += number

total                           # => 100

# Product

product = 1

for number in [2, 3, 4]:
    product *= number

product                         # => 24

# Counting

even_count = 0

for number in range(10):
    if number % 2 == 0:
        even_count += 1

even_count                      # => 5

# Building a new list

squares = []

for number in range(5):
    squares.append(number ** 2)

squares                         # => [0, 1, 4, 9, 16]


# -----------------------------------------------------------------------------
# 9.2 Loop variables
# -----------------------------------------------------------------------------

for x in [1, 2, 3]:
    pass

x                               # => 3

# Ordinary loops do not create a separate scope.

x = 100

for x in []:
    pass

x                               # => 100

# An empty loop never assigns its target.

numbers = [1, 2, 3]

for number in numbers:
    number *= 10

numbers                         # => [1, 2, 3]

# Rebinding the loop variable leaves the list unchanged.

for index in range(len(numbers)):
    numbers[index] *= 10

numbers                         # => [10, 20, 30]

# Mutating a referenced object changes that object.

rows = [[1], [2], [3]]

for row in rows:
    row.append(0)

rows                            # => [[1, 0], [2, 0], [3, 0]]


# -----------------------------------------------------------------------------
# 9.3 Unpacking inside loops
# -----------------------------------------------------------------------------

points = [(1, 2), (3, 4), (5, 6)]

for x, y in points:
    print(x + y)

# 3
# 7
# 11

people = [
    ("Ada", 25),
    ("Grace", 30),
]

for name, age in people:
    print(f"{name} is {age}")

# Ada is 25
# Grace is 30

records = [
    ("A", 1, 2, 3),
    ("B", 4, 5),
]

for name, *values in records:
    print(name, values)

# A [1, 2, 3]
# B [4, 5]


# -----------------------------------------------------------------------------
# 9.4 Nested loops
# -----------------------------------------------------------------------------

for row in range(2):
    for column in range(3):
        print(row, column)

# 0 0
# 0 1
# 0 2
# 1 0
# 1 1
# 1 2

# Multiplication table

for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end=" ")
    print()

# 1 2 3
# 2 4 6
# 3 6 9

# Generate seat identifiers.

seats = []

for row in "ABC":
    for number in range(1, 4):
        seats.append(f"{row}{number}")

seats
# => ['A1', 'A2', 'A3', 'B1', 'B2', 'B3', 'C1', 'C2', 'C3']


# -----------------------------------------------------------------------------
# 9.5 Modifying a list during iteration
# -----------------------------------------------------------------------------

numbers = [1, 2, 3, 4]

for number in numbers:
    numbers.remove(number)

numbers                         # => [2, 4]

# Elements shifted left while the iterator kept advancing.

# Option 1 — iterate over a copy.

numbers = [1, 2, 3, 4]

for number in numbers.copy():
    if number % 2 == 0:
        numbers.remove(number)

numbers                         # => [1, 3]

# Option 2 — build a new list.

numbers = [1, 2, 3, 4]
odds = []

for number in numbers:
    if number % 2:
        odds.append(number)

odds                            # => [1, 3]

# Appending while iterating can cause an infinite loop.

# numbers = [1]
# for number in numbers:
#     numbers.append(number)


# =============================================================================
# 10. WHILE LOOPS
# =============================================================================

# while condition:
#     statements

x = 0

while x < 5:
    print(x)
    x += 1

# 0
# 1
# 2
# 3
# 4

x                               # => 5

# A false initial condition skips the body.

while False:
    print("Unreachable")

# Countdown

n = 5

while n > 0:
    print(n, end=" ")
    n -= 1

# 5 4 3 2 1

# Factorial

n = 5
factorial = 1

while n > 1:
    factorial *= n
    n -= 1

factorial                       # => 120

# Process a list until empty.

tasks = ["A", "B", "C"]

while tasks:
    task = tasks.pop()
    print(task)

# C
# B
# A

tasks                           # => []


# -----------------------------------------------------------------------------
# 10.1 Intentional infinite loops
# -----------------------------------------------------------------------------

while True:
    command = input("Command > ")

    if command == "quit":
        break

    print(command)

# Python has no dedicated do-while statement.

while True:
    answer = input("Continue? ").strip().casefold()

    if answer in ("yes", "no"):
        break

    print("Please enter yes or no.")


# -----------------------------------------------------------------------------
# 10.2 Assignment expressions in loops
# -----------------------------------------------------------------------------

while (line := input("> ")) != "quit":
    print(line.upper())

# A blank string stops this version.

while line := input("> "):
    print(line.upper())

# Parentheses can determine the value bound to the name.

while (n := len(items)) > 0:
    items.pop()

# n receives the length.

# while n := len(items) > 0:
#     items.pop()

# In the second form, n receives a Boolean.


# =============================================================================
# 11. BREAK, CONTINUE, PASS AND LOOP ELSE
# =============================================================================

# break exits the nearest enclosing loop.

for number in range(10):
    if number == 4:
        break

    print(number, end=" ")

# 0 1 2 3


# continue skips the rest of the current iteration.

for number in range(10):
    if number % 2 == 0:
        continue

    print(number, end=" ")

# 1 3 5 7 9


# pass performs no operation.

for number in range(3):
    if number == 1:
        pass

    print(number, end=" ")

# 0 1 2

# break and continue outside loops are SyntaxError.


# -----------------------------------------------------------------------------
# 11.1 Nested break
# -----------------------------------------------------------------------------

for x in range(3):
    for y in range(3):
        if y == 1:
            break

        print(x, y)

# 0 0
# 1 0
# 2 0

# Only the inner loop ended.


# -----------------------------------------------------------------------------
# 11.2 for-else
# -----------------------------------------------------------------------------

# The else block runs when the loop finishes without break.

numbers = [1, 3, 5, 7]

for number in numbers:
    if number % 2 == 0:
        print("Found", number)
        break
else:
    print("No even number")

# No even number

numbers = [1, 3, 4, 7]

for number in numbers:
    if number % 2 == 0:
        print("Found", number)
        break
else:
    print("No even number")

# Found 4

# Zero iterations still count as normal completion.

for x in []:
    print(x)
else:
    print("Finished")

# Finished

# continue does not suppress else.

for x in range(3):
    continue
else:
    print("Finished")

# Finished


# -----------------------------------------------------------------------------
# 11.3 while-else
# -----------------------------------------------------------------------------

n = 3

while n > 0:
    n -= 1
else:
    print("Countdown complete")

# Countdown complete

n = 3

while n > 0:
    if n == 2:
        break
    n -= 1
else:
    print("Countdown complete")

# Nothing printed.

# return and unhandled exceptions also bypass loop else.


# -----------------------------------------------------------------------------
# 11.4 Practical use — primality test
# -----------------------------------------------------------------------------

def is_prime(n):
    if n < 2:
        return False

    for divisor in range(2, n):
        if n % divisor == 0:
            break
    else:
        return True

    return False


is_prime(2)                     # => True
is_prime(7)                     # => True
is_prime(12)                    # => False

# Only divisors up to the square root need checking.

import math

def is_prime(n):
    if n < 2:
        return False

    for divisor in range(2, math.isqrt(n) + 1):
        if n % divisor == 0:
            return False

    return True


is_prime(97)                    # => True
is_prime(100)                   # => False


# =============================================================================
# 12. ITERATION BUILT-INS
# =============================================================================

# -----------------------------------------------------------------------------
# 12.1 Iterables and iterators — first look
# -----------------------------------------------------------------------------

numbers = [10, 20, 30]

iterator = iter(numbers)

next(iterator)                  # => 10
next(iterator)                  # => 20
next(iterator)                  # => 30

# next(iterator)                # StopIteration

next(iterator, None)            # => None
next(iterator, "finished")      # => 'finished'

# Lists can be iterated repeatedly.

list(numbers)                   # => [10, 20, 30]
list(numbers)                   # => [10, 20, 30]

# An iterator remembers its current position.

iterator = iter(numbers)

next(iterator)                  # => 10

list(iterator)                  # => [20, 30]
list(iterator)                  # => []

iter(iterator) is iterator     # => True

# Part 3 covers the complete iterator protocol.


# -----------------------------------------------------------------------------
# 12.2 enumerate(iterable, start=0)
# -----------------------------------------------------------------------------

names = ["Ada", "Grace", "Alan"]

list(enumerate(names))

# => [(0, 'Ada'), (1, 'Grace'), (2, 'Alan')]

list(enumerate(names, start=1))

# => [(1, 'Ada'), (2, 'Grace'), (3, 'Alan')]

for index, name in enumerate(names):
    print(index, name)

# 0 Ada
# 1 Grace
# 2 Alan

for position, name in enumerate(names, 1):
    print(f"{position}. {name}")

# 1. Ada
# 2. Grace
# 3. Alan

list(enumerate("ABC", -1))

# => [(-1, 'A'), (0, 'B'), (1, 'C')]

# enumerate produces an iterator.

e = enumerate("AB")

next(e)                         # => (0, 'A')
next(e)                         # => (1, 'B')
list(e)                         # => []


# -----------------------------------------------------------------------------
# 12.3 zip(*iterables, strict=False)
# -----------------------------------------------------------------------------

names = ["Ada", "Grace", "Alan"]
ages = [25, 30, 35]

list(zip(names, ages))

# => [('Ada', 25), ('Grace', 30), ('Alan', 35)]

for name, age in zip(names, ages):
    print(f"{name} is {age}")

# Ada is 25
# Grace is 30
# Alan is 35

# More than two iterables

list(zip("ABC", [1, 2, 3], [True, False, True]))

# => [('A', 1, True), ('B', 2, False), ('C', 3, True)]

# Default behavior stops at the shortest iterable.

list(zip([1, 2, 3], ["A", "B"]))

# => [(1, 'A'), (2, 'B')]

# strict=True checks for unequal lengths during iteration.

pairs = zip([1, 2, 3], ["A", "B"], strict=True)

next(pairs)                     # => (1, 'A')
next(pairs)                     # => (2, 'B')

# next(pairs)                   # ValueError

list(zip())                     # => []

list(zip("ABC"))                # => [('A',), ('B',), ('C',)]

# Fill missing values using zip_longest.

from itertools import zip_longest

list(zip_longest([1, 2, 3], "AB"))

# => [(1, 'A'), (2, 'B'), (3, None)]

list(zip_longest([1, 2, 3], "AB", fillvalue="-"))

# => [(1, 'A'), (2, 'B'), (3, '-')]


# -----------------------------------------------------------------------------
# 12.4 Unzipping with zip(*...)
# -----------------------------------------------------------------------------

pairs = [("Ada", 25), ("Grace", 30)]

names, ages = zip(*pairs)

names                           # => ('Ada', 'Grace')
ages                            # => (25, 30)

# Transpose a matrix.

matrix = [
    [1, 2, 3],
    [4, 5, 6],
]

list(zip(*matrix))

# => [(1, 4), (2, 5), (3, 6)]

# Use strict=True to reject uneven rows.

list(zip(*matrix, strict=True))

# => [(1, 4), (2, 5), (3, 6)]


# -----------------------------------------------------------------------------
# 12.5 reversed(sequence)
# -----------------------------------------------------------------------------

list(reversed([1, 2, 3]))       # => [3, 2, 1]

list(reversed("ABC"))           # => ['C', 'B', 'A']

list(reversed(range(5)))        # => [4, 3, 2, 1, 0]

"".join(reversed("Python"))     # => 'nohtyP'

a = [1, 2, 3]

r = reversed(a)

next(r)                         # => 3
list(r)                         # => [2, 1]
list(r)                         # => []

a                               # => [1, 2, 3]

# Comparison

a.reverse()                     # Mutates a list
a[::-1]                         # Creates a reversed slice
reversed(a)                     # Creates a reverse iterator

# reversed({1, 2, 3})           # TypeError


# =============================================================================
# 13. AGGREGATION AND ITERABLE BUILT-INS
# =============================================================================

# -----------------------------------------------------------------------------
# 13.1 len()
# -----------------------------------------------------------------------------

len([])                         # => 0
len([1, 2, 3])                  # => 3
len((10, 20))                   # => 2
len("Python")                   # => 6

len([[1, 2], [3, 4]])           # => 2

# len counts the outer elements.

# len(123)                      # TypeError
# len(iter([1, 2]))             # TypeError


# -----------------------------------------------------------------------------
# 13.2 sum(iterable, start=0)
# -----------------------------------------------------------------------------

sum([1, 2, 3])                  # => 6
sum((10, 20, 30))               # => 60
sum(range(5))                   # => 10

sum([])                         # => 0
sum([], 100)                    # => 100

sum([1, 2, 3], 10)              # => 16
sum([1, 2, 3], start=10)        # => 16

sum([True, False, True])        # => 2

# sum(["A", "B"], "")           # TypeError

"".join(["A", "B"])             # => 'AB'

# For accurate floating-point summation

import math

math.fsum([0.1] * 10)           # => 1.0

# Product

math.prod([2, 3, 4])            # => 24
math.prod([])                   # => 1
math.prod([2, 3], start=10)     # => 60


# -----------------------------------------------------------------------------
# 13.3 min() and max()
# -----------------------------------------------------------------------------

min(5, 2, 8)                    # => 2
max(5, 2, 8)                    # => 8

min([5, 2, 8])                  # => 2
max([5, 2, 8])                  # => 8

min("python")                   # => 'h'
max("python")                   # => 'y'

min([], default=None)           # => None
max([], default=0)              # => 0

# min([])                       # ValueError
# max([])                       # ValueError
# max(1, 2, default=0)          # TypeError

words = ["elephant", "cat", "dog", "horse"]

min(words, key=len)             # => 'cat'
max(words, key=len)             # => 'elephant'

# Equal keys return the first encountered winner.

min(["cat", "dog"], key=len)     # => 'cat'

max([-10, 3, 7], key=abs)       # => -10


# -----------------------------------------------------------------------------
# 13.4 all(iterable)
# -----------------------------------------------------------------------------

all([True, True, True])         # => True
all([True, False, True])        # => False

all([1, 2, 3])                  # => True
all([1, 0, 3])                  # => False

all(["A", "B"])                 # => True
all(["A", ""])                  # => False

all([])                         # => True

# An empty iterable contains no falsey elements.


# -----------------------------------------------------------------------------
# 13.5 any(iterable)
# -----------------------------------------------------------------------------

any([False, False, True])       # => True
any([False, False])             # => False

any([0, None, "", 5])           # => True
any([0, None, ""])              # => False

any([])                         # => False

# Both functions short-circuit.

values = iter([0, 0, 5, 6])

any(values)                     # => True
list(values)                    # => [6]

values = iter([1, 2, 0, 3])

all(values)                     # => False
list(values)                    # => [3]


# =============================================================================
# 14. SORTING
# =============================================================================

# sorted(iterable, *, key=None, reverse=False)

numbers = [4, 1, 3, 2]

sorted(numbers)                 # => [1, 2, 3, 4]
numbers                         # => [4, 1, 3, 2]

sorted(numbers, reverse=True)   # => [4, 3, 2, 1]

sorted((3, 1, 2))               # => [1, 2, 3]
sorted({3, 1, 2})               # => [1, 2, 3]

sorted("Python")                # => ['P', 'h', 'n', 'o', 't', 'y']

# sorted always returns a list.

type(sorted("ABC"))             # => <class 'list'>

# Missing ordering relationships cause errors.

# sorted([1, "2", 3])           # TypeError
# sorted([1, None, 3])          # TypeError

sorted([1, "2", 3], key=int)    # => [1, '2', 3]


# -----------------------------------------------------------------------------
# 14.1 Sorting by a key
# -----------------------------------------------------------------------------

words = ["banana", "fig", "apple", "kiwi"]

sorted(words, key=len)

# => ['fig', 'kiwi', 'apple', 'banana']

sorted(words, key=len, reverse=True)

# => ['banana', 'apple', 'kiwi', 'fig']

sorted([-10, 3, -2, 7], key=abs)

# => [-2, 3, 7, -10]

names = ["bob", "Alice", "charlie", "Dave"]

sorted(names)

# => ['Alice', 'Dave', 'bob', 'charlie']

sorted(names, key=str.casefold)

# => ['Alice', 'bob', 'charlie', 'Dave']

# Supply the function itself.

sorted(names, key=len)            # Correct

# sorted(names, key=len())       # TypeError


# -----------------------------------------------------------------------------
# 14.2 Sorting records
# -----------------------------------------------------------------------------

students = [
    ("Ada", 90),
    ("Grace", 95),
    ("Alan", 85),
]

def get_score(student):
    return student[1]


sorted(students, key=get_score)

# => [('Alan', 85), ('Ada', 90), ('Grace', 95)]

# A shorter anonymous function, explained fully in Part 3.

sorted(students, key=lambda student: student[1])

# => [('Alan', 85), ('Ada', 90), ('Grace', 95)]

from operator import itemgetter

sorted(students, key=itemgetter(1))

# => [('Alan', 85), ('Ada', 90), ('Grace', 95)]


# -----------------------------------------------------------------------------
# 14.3 Stable sorting
# -----------------------------------------------------------------------------

students = [
    ("Ada", 90),
    ("Grace", 90),
    ("Alan", 80),
]

sorted(students, key=itemgetter(1))

# => [('Alan', 80), ('Ada', 90), ('Grace', 90)]

# Ada remains before Grace because their sorting keys are equal.

sorted(students, key=itemgetter(1), reverse=True)

# => [('Ada', 90), ('Grace', 90), ('Alan', 80)]

# Stability survives reverse=True.


# -----------------------------------------------------------------------------
# 14.4 Multiple sorting criteria
# -----------------------------------------------------------------------------

students = [
    ("Grace", 90),
    ("Alan", 80),
    ("Ada", 90),
]

# Score ascending, then name ascending.

sorted(students, key=lambda s: (s[1], s[0]))

# => [('Alan', 80), ('Ada', 90), ('Grace', 90)]

# Score descending, then name ascending.

sorted(students, key=lambda s: (-s[1], s[0]))

# => [('Ada', 90), ('Grace', 90), ('Alan', 80)]

# Another solution using stable sorting.

students.sort(key=itemgetter(0))
students.sort(key=itemgetter(1), reverse=True)

students

# => [('Ada', 90), ('Grace', 90), ('Alan', 80)]

# Sort secondary criteria first when using multiple passes.

# A sort key is calculated once per element per sorting operation.


# =============================================================================
# 15. DICTIONARIES — dict
# =============================================================================

# Dictionaries associate unique hashable keys with values.

person = {
    "name": "Ada",
    "age": 25,
    "city": "London",
}

person["name"]                  # => 'Ada'
person["age"]                   # => 25

len(person)                     # => 3

type(person)                    # => <class 'dict'>

# Empty dictionary

{}
dict()

# Alternative constructors

dict(name="Ada", age=25)

# => {'name': 'Ada', 'age': 25}

dict([("a", 1), ("b", 2)])

# => {'a': 1, 'b': 2}

dict(zip(["a", "b"], [1, 2]))

# => {'a': 1, 'b': 2}

dict({"a": 1}, b=2)

# => {'a': 1, 'b': 2}


# -----------------------------------------------------------------------------
# 15.1 Keys and values
# -----------------------------------------------------------------------------

data = {
    "name": "Ada",
    42: "answer",
    (1, 2): "coordinates",
    None: "missing",
}

data[42]                        # => 'answer'
data[(1, 2)]                    # => 'coordinates'
data[1, 2]                      # => 'coordinates'
data[None]                      # => 'missing'

# Values can be any objects.

data = {
    "scores": [90, 95, 100],
    "address": {"city": "London"},
    "active": True,
}

data["scores"][1]               # => 95

data["address"]["city"]         # => 'London'

# Duplicate keys retain the last assigned value.

{"a": 1, "a": 2}                # => {'a': 2}

# Equal numeric keys refer to the same entry.

d = {1: "integer", True: "boolean", 1.0: "float"}

d                               # => {1: 'float'}
len(d)                          # => 1


# -----------------------------------------------------------------------------
# 15.2 Reading, adding, updating and deleting
# -----------------------------------------------------------------------------

person = {"name": "Ada", "age": 25}

person["name"]                  # => 'Ada'

# person["country"]             # KeyError

person["country"] = "UK"

person
# => {'name': 'Ada', 'age': 25, 'country': 'UK'}

person["age"] = 26

person["age"]                   # => 26

person["age"] += 1

person["age"]                   # => 27

del person["age"]

person                          # => {'name': 'Ada', 'country': 'UK'}

# del person["age"]             # KeyError


# -----------------------------------------------------------------------------
# 15.3 Membership
# -----------------------------------------------------------------------------

person = {"name": "Ada", "age": 25}

"name" in person                # => True
"Ada" in person                 # => False

"Ada" in person.values()        # => True

("name", "Ada") in person.items()
# => True

"city" not in person            # => True


# -----------------------------------------------------------------------------
# 15.4 Dictionary order
# -----------------------------------------------------------------------------

d = {}

d["b"] = 2
d["a"] = 1
d["c"] = 3

list(d)                         # => ['b', 'a', 'c']

# Updating an existing key preserves its position.

d["a"] = 100

list(d)                         # => ['b', 'a', 'c']

# Deleting and reinserting moves the key to the end.

del d["a"]
d["a"] = 100

list(d)                         # => ['b', 'c', 'a']

# Dictionary equality ignores insertion order.

{"a": 1, "b": 2} == {"b": 2, "a": 1}
# => True

# {"a": 1} < {"b": 2}          # TypeError


# -----------------------------------------------------------------------------
# 15.5 All 11 public dictionary methods
# -----------------------------------------------------------------------------

# 01. get(key, default=None)

d = {"name": "Ada", "age": 25}

d.get("name")                   # => 'Ada'
d.get("city")                   # => None
d.get("city", "Unknown")        # => 'Unknown'

d                               # => {'name': 'Ada', 'age': 25}

# get does not insert missing keys.

d = {"price": None}

d.get("price", 100)             # => None
d.get("missing", 100)           # => 100

# Distinguish a missing key from an existing None value.

missing = object()

d.get("price", missing) is missing     # => False
d.get("other", missing) is missing     # => True

# 02. keys()

d = {"a": 1, "b": 2}

d.keys()                        # => dict_keys(['a', 'b'])
list(d.keys())                  # => ['a', 'b']

# 03. values()

d.values()                      # => dict_values([1, 2])
list(d.values())                # => [1, 2]

# 04. items()

d.items()                       # => dict_items([('a', 1), ('b', 2)])

list(d.items())                 # => [('a', 1), ('b', 2)]

# 05. update()

d = {"a": 1, "b": 2}

d.update({"b": 20, "c": 30})

d                               # => {'a': 1, 'b': 20, 'c': 30}

d.update(d=40)

d["d"]                          # => 40

d.update([("e", 50), ("f", 60)])

d["e"]                          # => 50

result = d.update({"a": 100})

result                          # => None

# 06. setdefault(key, default=None)

d = {"a": 1}

d.setdefault("a", 100)          # => 1
d.setdefault("b", 200)          # => 200

d                               # => {'a': 1, 'b': 200}

d.setdefault("c")               # => None

d                               # => {'a': 1, 'b': 200, 'c': None}

# Grouping values

groups = {}

groups.setdefault("fruit", []).append("apple")
groups.setdefault("fruit", []).append("banana")
groups.setdefault("vegetable", []).append("carrot")

groups
# => {'fruit': ['apple', 'banana'], 'vegetable': ['carrot']}

# Arguments to get() and setdefault() are evaluated before the call.

# 07. pop(key, default)

d = {"a": 1, "b": 2}

d.pop("a")                      # => 1

d                               # => {'b': 2}

d.pop("missing", None)          # => None

# d.pop("missing")              # KeyError

# 08. popitem()

d = {"a": 1, "b": 2, "c": 3}

d.popitem()                     # => ('c', 3)
d.popitem()                     # => ('b', 2)
d.popitem()                     # => ('a', 1)

# d.popitem()                   # KeyError

# popitem follows last-in, first-out order.

# 09. clear()

d = {"a": 1, "b": 2}

d.clear()

d                               # => {}

# 10. copy()

d = {"a": 1}
other = d.copy()

other["a"] = 99

d                               # => {'a': 1}
other                           # => {'a': 99}

# 11. fromkeys(iterable, value=None)

dict.fromkeys(["a", "b"])
# => {'a': None, 'b': None}

dict.fromkeys("ABC", 0)
# => {'A': 0, 'B': 0, 'C': 0}

dict.fromkeys([1, 1, 2], True)
# => {1: True, 2: True}

# Mutable default values are shared.

d = dict.fromkeys(["a", "b"], [])

d["a"].append(1)

d                               # => {'a': [1], 'b': [1]}

d["a"] is d["b"]                # => True


# -----------------------------------------------------------------------------
# 15.6 Merging dictionaries
# -----------------------------------------------------------------------------

a = {"x": 1, "y": 2}
b = {"y": 20, "z": 30}

a | b                           # => {'x': 1, 'y': 20, 'z': 30}

b | a                           # => {'y': 2, 'z': 30, 'x': 1}

{**a, **b}                      # => {'x': 1, 'y': 20, 'z': 30}

a                               # => {'x': 1, 'y': 2}

a |= b

a                               # => {'x': 1, 'y': 20, 'z': 30}

# | between ordinary dicts requires dictionaries.

# {"a": 1} | [("b", 2)]         # TypeError

# |= additionally accepts iterable key-value pairs.

d = {"a": 1}
d |= [("b", 2)]

d                               # => {'a': 1, 'b': 2}


# -----------------------------------------------------------------------------
# 15.7 Dictionary iteration
# -----------------------------------------------------------------------------

person = {"name": "Ada", "age": 25}

for key in person:
    print(key)

# name
# age

for value in person.values():
    print(value)

# Ada
# 25

for key, value in person.items():
    print(key, value)

# name Ada
# age 25

for index, (key, value) in enumerate(person.items(), 1):
    print(index, key, value)

# 1 name Ada
# 2 age 25

# Changing values without changing keys is safe here.

scores = {"Ada": 90, "Grace": 95}

for name in scores:
    scores[name] += 5

scores                          # => {'Ada': 95, 'Grace': 100}

# Changing the dictionary's size during iteration can raise RuntimeError.

# for key in scores:
#     del scores[key]

# Iterate over a snapshot when deleting keys.

for key in list(scores):
    if scores[key] < 100:
        del scores[key]

scores                          # => {'Grace': 100}


# =============================================================================
# 16. DICTIONARY VIEWS
# =============================================================================

# keys(), values() and items() return live views.

d = {"a": 1, "b": 2}

keys = d.keys()
values = d.values()
items = d.items()

d["c"] = 3

list(keys)                      # => ['a', 'b', 'c']
list(values)                    # => [1, 2, 3]
list(items)                     # => [('a', 1), ('b', 2), ('c', 3)]

d["a"] = 100

list(values)                    # => [100, 2, 3]

# A list snapshot does not update.

snapshot = list(keys)

d["d"] = 4

snapshot                        # => ['a', 'b', 'c']
list(keys)                      # => ['a', 'b', 'c', 'd']

# Views have lengths but do not support ordinary sequence indexing.

len(keys)                       # => 4

# keys[0]                       # TypeError

# Dictionary views are reversible.

list(reversed(d))               # => ['d', 'c', 'b', 'a']
list(reversed(d.keys()))        # => ['d', 'c', 'b', 'a']
list(reversed(d.values()))      # => [4, 3, 2, 100]


# -----------------------------------------------------------------------------
# 16.1 Set-like dictionary views
# -----------------------------------------------------------------------------

a = {"x": 1, "y": 2}
b = {"y": 2, "z": 3}

a.keys() & b.keys()             # => {'y'}
a.keys() | b.keys()             # => {'x', 'y', 'z'}
a.keys() - b.keys()             # => {'x'}
a.keys() ^ b.keys()             # => {'x', 'z'}

a.items() & b.items()           # => {('y', 2)}

a.keys().isdisjoint({"z"})      # => True
a.items().isdisjoint({("x", 1)}) # => False

# Items support set operations when the resulting pairs are hashable.

a.keys() == {"x", "y"}          # => True

# Values views do not implement content-based equality.

a.values() == a.values()        # => False

v = a.values()

v == v                          # => True

list(a.values()) == list(a.values())
# => True


# -----------------------------------------------------------------------------
# 16.2 Read-only mapping proxies
# -----------------------------------------------------------------------------

d = {"a": 1}

proxy = d.keys().mapping

proxy["a"]                      # => 1

proxy.get("missing", 0)         # => 0

list(proxy.keys())              # => ['a']
list(proxy.values())            # => [1]
list(proxy.items())             # => [('a', 1)]

proxy.copy()                    # => {'a': 1}

# proxy["a"] = 10               # TypeError

d["a"] = 10

proxy["a"]                      # => 10

# All three views expose .mapping.

d.keys().mapping
d.values().mapping
d.items().mapping

# Construct a read-only proxy directly.

from types import MappingProxyType

settings = {"theme": "dark"}

readonly = MappingProxyType(settings)

readonly["theme"]               # => 'dark'

# Immutability is shallow. Referenced mutable values can still change.


# =============================================================================
# 17. HASHING AND HASHABILITY
# =============================================================================

# A hash is an integer used to help locate an object efficiently.

hash(42)                        # => 42
hash("Python")                  # => An integer
hash((1, 2))                    # => An integer

# String hashes may differ across Python processes.

# Equal hashable objects must have equal hashes.

1 == 1.0 == True                # => True

hash(1) == hash(1.0)            # => True
hash(True) == hash(1)           # => True

# Different values can share a hash.

hash(-1)                        # => -2 on CPython
hash(-2)                        # => -2 on CPython

-1 == -2                        # => False

# Dictionaries resolve collisions using equality checks.


# -----------------------------------------------------------------------------
# 17.1 Hashable objects
# -----------------------------------------------------------------------------

hash(1)
hash(3.14)
hash(3 + 4j)
hash(True)
hash(None)
hash("hello")
hash(b"hello")
hash((1, 2, 3))
hash(frozenset({1, 2}))
hash(range(5))
hash(slice(1, 5))               # Python 3.12+

# Unhashable objects

# hash([1, 2])                  # TypeError
# hash({"a": 1})                # TypeError
# hash({1, 2})                  # TypeError
# hash(bytearray(b"abc"))       # TypeError

# Tuple contents must themselves be hashable.

hash((1, "A", (2, 3)))          # Valid

# hash((1, [2, 3]))             # TypeError

# Dictionary keys and set elements must be hashable.

d = {(1, 2): "Point"}

d[1, 2]                         # => 'Point'

# d[[1, 2]] = "Point"           # TypeError

# A hashable object's hash must remain stable during its lifetime.
# Custom object equality and hashing are covered in Part 4.


# =============================================================================
# 18. SETS — set
# =============================================================================

# Mutable collections of distinct hashable elements.

numbers = {1, 2, 3, 4}

type(numbers)                   # => <class 'set'>

{1, 1, 2, 2, 3}                # => {1, 2, 3}

{1, True, 1.0}                 # => {1}

# Empty set versus empty dictionary

type({})                        # => <class 'dict'>
type(set())                     # => <class 'set'>

set()                           # => set()

# Construction

set([1, 2, 2, 3])               # => {1, 2, 3}

set("banana")                   # => {'b', 'a', 'n'} in unspecified order

set(range(4))                   # => {0, 1, 2, 3}

set({"a": 1, "b": 2})           # => {'a', 'b'}

# Set display order is never a sorting guarantee.

s = {30, 10, 20}

len(s)                          # => 3
20 in s                         # => True
99 not in s                     # => True

# s[0]                          # TypeError
# s[:2]                         # TypeError

sorted(s)                       # => [10, 20, 30]


# -----------------------------------------------------------------------------
# 18.1 Set operations
# -----------------------------------------------------------------------------

a = {1, 2, 3}
b = {3, 4, 5}

# Union

a | b                           # => {1, 2, 3, 4, 5}
a.union(b)                      # => {1, 2, 3, 4, 5}

# Intersection

a & b                           # => {3}
a.intersection(b)               # => {3}

# Difference

a - b                           # => {1, 2}
b - a                           # => {4, 5}

a.difference(b)                 # => {1, 2}

# Symmetric difference

a ^ b                           # => {1, 2, 4, 5}
a.symmetric_difference(b)       # => {1, 2, 4, 5}

# These operations leave a and b unchanged.

a                               # => {1, 2, 3}
b                               # => {3, 4, 5}


# -----------------------------------------------------------------------------
# 18.2 Set relationships
# -----------------------------------------------------------------------------

a = {1, 2}
b = {1, 2, 3}

a <= b                          # => True, subset
a < b                           # => True, proper subset

b >= a                          # => True, superset
b > a                           # => True, proper superset

a.issubset(b)                   # => True
b.issuperset(a)                 # => True

a <= a                          # => True
a < a                           # => False

a.isdisjoint({3, 4})            # => True
a.isdisjoint({2, 3})            # => False

set() <= a                      # => True

{1, 2} == {2, 1}                # => True

# Set ordering is partial.

{1, 2} < {2, 3}                 # => False
{1, 2} > {2, 3}                 # => False
{1, 2} == {2, 3}                # => False


# -----------------------------------------------------------------------------
# 18.3 Method syntax versus operator syntax
# -----------------------------------------------------------------------------

a = {1, 2, 3}

a.union([3, 4])                 # => {1, 2, 3, 4}
a.intersection([2, 3])          # => {2, 3}
a.difference([2])               # => {1, 3}

a.issubset([1, 2, 3, 4])        # => True

# a | [3, 4]                    # TypeError
# a & [2, 3]                    # TypeError

# Methods accept arbitrary iterables.

a.union([4], (5,), {6})         # => {1, 2, 3, 4, 5, 6}

a.intersection([2, 3], [3, 4])  # => {3}

a.difference([1], [2])          # => {3}


# -----------------------------------------------------------------------------
# 18.4 Mutating set methods
# -----------------------------------------------------------------------------

s = {1, 2, 3}

# add(element)

s.add(4)

s                               # => {1, 2, 3, 4}

s.add(4)

s                               # => {1, 2, 3, 4}

# s.add([5, 6])                 # TypeError

# update(*iterables)

s.update([5, 6], (7, 8))

s                               # => {1, 2, 3, 4, 5, 6, 7, 8}

# add versus update

s = set()

s.add("abc")

s                               # => {'abc'}

s.update("def")

s                               # => {'abc', 'd', 'e', 'f'}

# remove(element)

s = {1, 2, 3}

s.remove(2)

s                               # => {1, 3}

# s.remove(99)                  # KeyError

# discard(element)

s.discard(99)                   # Missing element is ignored

s.discard(1)

s                               # => {3}

# pop()

s = {10, 20, 30}

removed = s.pop()

removed                         # One arbitrary element
len(s)                          # => 2

# set().pop()                   # KeyError

# clear()

s.clear()

s                               # => set()

# copy()

a = {1, 2, 3}
b = a.copy()

a == b                          # => True
a is b                          # => False


# -----------------------------------------------------------------------------
# 18.5 In-place set operations
# -----------------------------------------------------------------------------

a = {1, 2, 3}

a.intersection_update({2, 3, 4})

a                               # => {2, 3}

a.difference_update({3})

a                               # => {2}

a.symmetric_difference_update({2, 4, 5})

a                               # => {4, 5}

a.update({6})

a                               # => {4, 5, 6}

# Corresponding operators

a = {1, 2, 3}

a |= {4}                        # => {1, 2, 3, 4}
a &= {2, 3, 4}                  # => {2, 3, 4}
a -= {2}                        # => {3, 4}
a ^= {4, 5}                     # => {3, 5}

# All 17 public set methods covered.


# =============================================================================
# 19. FROZEN SETS — frozenset
# =============================================================================

# Immutable, hashable sets.

a = frozenset([1, 2, 2, 3])

a                               # => frozenset({1, 2, 3})

len(a)                          # => 3
2 in a                          # => True

hash(a)                         # => An integer

# a.add(4)                      # AttributeError
# a.remove(1)                   # AttributeError

# All eight public frozenset methods

a = frozenset({1, 2, 3})
b = frozenset({3, 4})

a.copy()                        # => frozenset({1, 2, 3})

a.union(b)                      # => frozenset({1, 2, 3, 4})
a.intersection(b)               # => frozenset({3})

a.difference(b)                 # => frozenset({1, 2})

a.symmetric_difference(b)       # => frozenset({1, 2, 4})

a.issubset({1, 2, 3, 4})        # => True
a.issuperset({1, 2})            # => True

a.isdisjoint({4, 5})            # => True

# Set and frozenset equality compares elements.

{1, 2} == frozenset({1, 2})     # => True

# For mixed binary set operations, the left operand determines the type.

type({1} | frozenset({2}))      # => <class 'set'>
type(frozenset({1}) | {2})      # => <class 'frozenset'>

# Rebinding is permitted.

a |= {4}

a                               # => frozenset({1, 2, 3, 4})

# Sets of sets require hashable inner collections.

groups = {
    frozenset({"Ada", "Grace"}),
    frozenset({"Alan", "Linus"}),
}

# Unordered combinations as dictionary keys

distances = {
    frozenset({"London", "Paris"}): 344,
}

distances[frozenset({"Paris", "London"})]
# => 344


# =============================================================================
# 20. COMPREHENSIONS
# =============================================================================

# Comprehensions construct collections from iterable expressions.


# -----------------------------------------------------------------------------
# 20.1 List comprehensions
# -----------------------------------------------------------------------------

# Ordinary loop

squares = []

for x in range(5):
    squares.append(x ** 2)

squares                         # => [0, 1, 4, 9, 16]

# Equivalent comprehension

squares = [x ** 2 for x in range(5)]

squares                         # => [0, 1, 4, 9, 16]

# [expression for variable in iterable]

[x for x in range(5)]           # => [0, 1, 2, 3, 4]

[x * 2 for x in range(5)]       # => [0, 2, 4, 6, 8]

[char.upper() for char in "abc"]

# => ['A', 'B', 'C']

words = ["python", "java", "rust"]

[len(word) for word in words]

# => [6, 4, 4]

[word.upper() for word in words]

# => ['PYTHON', 'JAVA', 'RUST']


# -----------------------------------------------------------------------------
# 20.2 Filtering
# -----------------------------------------------------------------------------

# [expression for variable in iterable if condition]

[x for x in range(10) if x % 2 == 0]

# => [0, 2, 4, 6, 8]

[x ** 2 for x in range(10) if x % 2 == 0]

# => [0, 4, 16, 36, 64]

numbers = [-2, -1, 0, 1, 2]

[x for x in numbers if x > 0]

# => [1, 2]

# Multiple filtering conditions

[x for x in range(20) if x % 2 == 0 if x % 3 == 0]

# => [0, 6, 12, 18]

[x for x in range(20) if x % 2 == 0 and x % 3 == 0]

# => [0, 6, 12, 18]


# -----------------------------------------------------------------------------
# 20.3 Conditional expressions inside comprehensions
# -----------------------------------------------------------------------------

# Filter — changes the number of elements.

[x for x in range(5) if x % 2 == 0]

# => [0, 2, 4]

# Transform — produces one result for every input.

["even" if x % 2 == 0 else "odd" for x in range(5)]

# => ['even', 'odd', 'even', 'odd', 'even']

numbers = [-3, 0, 4, -2, 8]

[x if x >= 0 else 0 for x in numbers]

# => [0, 0, 4, 0, 8]

# Combine transformation and filtering.

[x if x > 0 else -x for x in numbers if x != 0]

# => [3, 4, 2, 8]

# [x for x in numbers if x > 0 else 0]   # SyntaxError


# -----------------------------------------------------------------------------
# 20.4 Nested comprehensions
# -----------------------------------------------------------------------------

pairs = []

for x in [1, 2]:
    for y in ["A", "B"]:
        pairs.append((x, y))

pairs

# => [(1, 'A'), (1, 'B'), (2, 'A'), (2, 'B')]

# The for clauses stay in the same order.

[(x, y) for x in [1, 2] for y in ["A", "B"]]

# => [(1, 'A'), (1, 'B'), (2, 'A'), (2, 'B')]

# Cartesian product

[(x, y) for x in range(3) for y in range(3) if x != y]

# => [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]

# Flatten one level

matrix = [[1, 2], [3, 4], [5, 6]]

[value for row in matrix for value in row]

# => [1, 2, 3, 4, 5, 6]

# Construct a multiplication table

[[x * y for y in range(1, 4)] for x in range(1, 4)]

# => [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# Create independent rows

grid = [[0] * 3 for _ in range(2)]

grid[0][0] = 1

grid

# => [[1, 0, 0], [0, 0, 0]]


# -----------------------------------------------------------------------------
# 20.5 Set comprehensions
# -----------------------------------------------------------------------------

{x ** 2 for x in range(5)}

# => {0, 1, 4, 9, 16}

{x ** 2 for x in [-2, -1, 0, 1, 2]}

# => {0, 1, 4}

{char.casefold() for char in "Hello"}

# => {'h', 'e', 'l', 'o'}

# Repeated results are automatically deduplicated.


# -----------------------------------------------------------------------------
# 20.6 Dictionary comprehensions
# -----------------------------------------------------------------------------

{x: x ** 2 for x in range(5)}

# => {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

words = ["apple", "banana", "cat"]

{word: len(word) for word in words}

# => {'apple': 5, 'banana': 6, 'cat': 3}

# Filter a dictionary

prices = {"apple": 2, "banana": 1, "pear": 3}

{name: price for name, price in prices.items() if price >= 2}

# => {'apple': 2, 'pear': 3}

# Invert a dictionary

d = {"a": 1, "b": 2}

{value: key for key, value in d.items()}

# => {1: 'a', 2: 'b'}

# Duplicate output keys retain their final value.

{x % 2: x for x in range(5)}

# => {0: 4, 1: 3}

# Create independent mutable values.

d = {key: [] for key in "abc"}

d["a"].append(1)

d                               # => {'a': [1], 'b': [], 'c': []}


# -----------------------------------------------------------------------------
# 20.7 Comprehension scope
# -----------------------------------------------------------------------------

x = 100

[x for x in range(3)]           # => [0, 1, 2]

x                               # => 100

# Comprehension loop variables do not leak into the surrounding scope.

for x in range(3):
    pass

x                               # => 2

# Ordinary for loops behave differently.


# -----------------------------------------------------------------------------
# 20.8 Assignment expressions in comprehensions
# -----------------------------------------------------------------------------

words = ["a", "python", "go", "javascript"]

[(word, n) for word in words if (n := len(word)) > 3]

# => [('python', 6), ('javascript', 10)]

n                               # => 10

# A walrus target here binds in the surrounding scope.

# [(x := x + 1) for x in range(5)]
# SyntaxError, cannot rebind the comprehension iteration variable.

# [x for x in (items := range(5))]
# SyntaxError, := is forbidden in a comprehension iterable expression.

# [*row for row in matrix]
# SyntaxError in Python 3.14.

# [x, y for x, y in pairs]
# SyntaxError

[(x, y) for x, y in pairs]     # Valid


# =============================================================================
# 21. GENERATOR EXPRESSIONS
# =============================================================================

# Parenthesized comprehensions produce generators.

squares = (x ** 2 for x in range(5))

type(squares)                   # => <class 'generator'>

next(squares)                   # => 0
next(squares)                   # => 1
next(squares)                   # => 4

list(squares)                   # => [9, 16]
list(squares)                   # => []

# Generators are lazy and single-use.

# List comprehension — build immediately.

numbers = [x ** 2 for x in range(5)]

numbers                         # => [0, 1, 4, 9, 16]

# Generator expression — calculate as requested.

numbers = (x ** 2 for x in range(5))

next(numbers)                   # => 0
next(numbers)                   # => 1

# Constructing a tuple

tuple(x ** 2 for x in range(5))

# => (0, 1, 4, 9, 16)

# There is no dedicated tuple comprehension syntax.

# Generators work directly with iterable-consuming built-ins.

sum(x ** 2 for x in range(5))            # => 30

max(x ** 2 for x in range(5))            # => 16

any(x < 0 for x in [1, 2, -3])           # => True

all(x > 0 for x in [1, 2, 3])            # => True

sum(x % 2 == 0 for x in range(10))       # => 5

# Generator parentheses can be omitted for a sole argument.

sum(x for x in range(5))                 # => 10

sum((x for x in range(5)), 100)          # => 110

# sum(x for x in range(5), 100)          # SyntaxError


# -----------------------------------------------------------------------------
# 21.1 Lazy evaluation edge cases
# -----------------------------------------------------------------------------

factor = 2

g = (factor * x for x in range(3))

factor = 10

list(g)                                  # => [0, 10, 20]

# The expression uses factor when the generator runs.

numbers = [1, 2, 3]

g = (x for x in numbers)

numbers = [4, 5, 6]

list(g)                                  # => [1, 2, 3]

# The leftmost iterable was evaluated during generator creation.

# g = (x for x in 42)                    # TypeError immediately

g = (10 / x for x in [2, 0])

next(g)                                  # => 5.0

# next(g)                                # ZeroDivisionError

# Lazy short-circuiting

any(x == 0 or 10 / x > 5 for x in [0, 1, 2])
# => True

# Part 3 covers yield, yield from, generator functions and protocols.


# =============================================================================
# 22. NESTED DATA STRUCTURES
# =============================================================================

# -----------------------------------------------------------------------------
# 22.1 Matrices
# -----------------------------------------------------------------------------

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

matrix[0]                       # => [1, 2, 3]

matrix[0][0]                    # => 1
matrix[1][2]                    # => 6
matrix[-1][-1]                  # => 9

# matrix[1, 2]                  # TypeError for ordinary lists

matrix[1][2] = 60

matrix[1]                       # => [4, 5, 60]

# Row count

len(matrix)                     # => 3

# Column count for a nonempty rectangular matrix

len(matrix[0])                  # => 3

# Extract a column.

[row[1] for row in matrix]       # => [2, 5, 8]

# Extract the main diagonal.

[matrix[i][i] for i in range(3)]

# => [1, 5, 9]

# Main diagonal with simultaneous row iteration.

[row[i] for i, row in enumerate(matrix)]

# => [1, 5, 9]

# Transpose.

[list(column) for column in zip(*matrix, strict=True)]

# => [[1, 4, 7], [2, 5, 8], [3, 60, 9]]

# Sum every element.

sum(sum(row) for row in matrix)  # => 99


# -----------------------------------------------------------------------------
# 22.2 Lists of dictionaries
# -----------------------------------------------------------------------------

students = [
    {"name": "Ada", "age": 25, "score": 90},
    {"name": "Grace", "age": 30, "score": 95},
    {"name": "Alan", "age": 22, "score": 80},
]

students[0]["name"]             # => 'Ada'
students[1]["score"]            # => 95

[student["name"] for student in students]

# => ['Ada', 'Grace', 'Alan']

[student["name"] for student in students if student["score"] >= 90]

# => ['Ada', 'Grace']

max(students, key=lambda student: student["score"])["name"]

# => 'Grace'

average = sum(s["score"] for s in students) / len(students)

round(average, 2)               # => 88.33

# Index records by name.

by_name = {s["name"]: s for s in students}

by_name["Grace"]["score"]       # => 95

# Records remain shared.

by_name["Grace"]["score"] = 100

students[1]["score"]            # => 100


# -----------------------------------------------------------------------------
# 22.3 Nested dictionaries
# -----------------------------------------------------------------------------

company = {
    "engineering": {
        "manager": "Ada",
        "employees": ["Alan", "Grace"],
    },
    "design": {
        "manager": "Sam",
        "employees": ["Alex", "Jo"],
    },
}

company["engineering"]["manager"]
# => 'Ada'

company["design"]["employees"][1]
# => 'Jo'

company["engineering"]["employees"].append("Linus")

for department, details in company.items():
    print(department, len(details["employees"]))

# engineering 3
# design 2

# Optional nested lookup

company.get("sales", {}).get("manager", "Unassigned")

# => 'Unassigned'

# This pattern assumes an existing intermediate value is a mapping.


# =============================================================================
# 23. REFERENCES, COPYING AND ALIASING
# =============================================================================

# -----------------------------------------------------------------------------
# 23.1 Assignment shares references
# -----------------------------------------------------------------------------

a = [1, 2, 3]
b = a

a is b                          # => True

b.append(4)

a                               # => [1, 2, 3, 4]

# Rebinding breaks the connection for that name.

b = [10, 20]

a                               # => [1, 2, 3, 4]
b                               # => [10, 20]


# -----------------------------------------------------------------------------
# 23.2 += versus +
# -----------------------------------------------------------------------------

a = [1, 2]
b = a

a += [3]

a                               # => [1, 2, 3]
b                               # => [1, 2, 3]

a is b                          # => True

a = [1, 2]
b = a

a = a + [3]

a                               # => [1, 2, 3]
b                               # => [1, 2]

a is b                          # => False


# -----------------------------------------------------------------------------
# 23.3 Shallow copying
# -----------------------------------------------------------------------------

import copy

original = [[1, 2], [3, 4]]

a = original.copy()
b = original[:]
c = list(original)
d = copy.copy(original)

original is a                   # => False
original[0] is a[0]             # => True

a[0].append(99)

original                        # => [[1, 2, 99], [3, 4]]
b                               # => [[1, 2, 99], [3, 4]]

# Replacing an entire row affects only the copied outer list.

a[0] = ["new"]

a                               # => [['new'], [3, 4]]
original                        # => [[1, 2, 99], [3, 4]]


# -----------------------------------------------------------------------------
# 23.4 Deep copying
# -----------------------------------------------------------------------------

original = [[1, 2], [3, 4]]

clone = copy.deepcopy(original)

original is clone               # => False
original[0] is clone[0]         # => False

clone[0].append(99)

original                        # => [[1, 2], [3, 4]]
clone                           # => [[1, 2, 99], [3, 4]]

# deepcopy preserves internal sharing relationships.

row = [0, 0]

original = [row, row]

clone = copy.deepcopy(original)

clone[0] is clone[1]            # => True
clone[0] is original[0]         # => False


# -----------------------------------------------------------------------------
# 23.5 The repeated-row trap
# -----------------------------------------------------------------------------

grid = [[0] * 3] * 3

grid
# => [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

grid[0][0] = 99

grid
# => [[99, 0, 0], [99, 0, 0], [99, 0, 0]]

grid[0] is grid[1]              # => True

# Construct each row independently.

grid = [[0] * 3 for _ in range(3)]

grid[0][0] = 99

grid
# => [[99, 0, 0], [0, 0, 0], [0, 0, 0]]

grid[0] is grid[1]              # => False


# -----------------------------------------------------------------------------
# 23.6 Self-referential data structures
# -----------------------------------------------------------------------------

a = []

a.append(a)

a                               # => [[...]]

a[0] is a                       # => True
a[0][0] is a                    # => True

b = copy.deepcopy(a)

b is a                          # => False
b[0] is b                       # => True


# =============================================================================
# 24. STRUCTURAL PATTERN MATCHING — match / case
# =============================================================================

# Introduced in Python 3.10.
# Python evaluates the subject and tries patterns in order.


# -----------------------------------------------------------------------------
# 24.1 Literal patterns
# -----------------------------------------------------------------------------

status = 404

match status:
    case 200:
        message = "OK"
    case 404:
        message = "Not found"
    case 500:
        message = "Server error"
    case _:
        message = "Unknown"

message                         # => 'Not found'

# No break is needed.
# After the first successful case, matching ends.


# -----------------------------------------------------------------------------
# 24.2 OR patterns
# -----------------------------------------------------------------------------

status = 403

match status:
    case 200 | 201 | 204:
        print("Success")
    case 400 | 401 | 403 | 404:
        print("Client error")
    case 500 | 502 | 503:
        print("Server error")
    case _:
        print("Other")

# Client error


# -----------------------------------------------------------------------------
# 24.3 Capture patterns
# -----------------------------------------------------------------------------

value = 42

match value:
    case captured:
        print(captured)

# 42

captured                        # => 42

# A bare identifier captures the subject.

EXPECTED = 100

match 42:
    case EXPECTED:
        print(EXPECTED)

# 42

EXPECTED                        # => 42

# Use a literal, dotted constant or guard to compare existing values.

expected = 100

match 42:
    case value if value == expected:
        print("Match")
    case _:
        print("Different")

# Different

# _ is a wildcard and does not bind a name.

# An unguarded capture or wildcard must be the final reachable case.


# -----------------------------------------------------------------------------
# 24.4 Sequence patterns
# -----------------------------------------------------------------------------

point = (10, 20)

match point:
    case (x, y):
        print(x, y)

# 10 20

# List and tuple pattern syntax accepts compatible sequences.

match [1, 2]:
    case (x, y):
        print(x + y)

# 3

match range(3):
    case [a, b, c]:
        print(a, b, c)

# 0 1 2

# Strings, bytes and bytearrays do not match sequence patterns.

match "AB":
    case [a, b]:
        print("Two elements")
    case _:
        print("Other")

# Other

# Ordinary generators also do not match sequence patterns.

# An exact-length sequence

match [1, 2, 3]:
    case [x, y]:
        print("Two")
    case [x, y, z]:
        print("Three")

# Three


# -----------------------------------------------------------------------------
# 24.5 Starred sequence patterns
# -----------------------------------------------------------------------------

data = [10, 20, 30, 40]

match data:
    case [first, *middle, last]:
        print(first, middle, last)

# 10 [20, 30] 40

match (1, 2, 3):
    case [first, *rest]:
        print(first, rest)

# 1 [2, 3]

# The starred capture produces a list.

match [1, 2, 3, 4]:
    case [first, *_, last]:
        print(first, last)

# 1 4

# (x) is a grouped capture.
# (x,) is a one-element sequence pattern.


# -----------------------------------------------------------------------------
# 24.6 Mapping patterns
# -----------------------------------------------------------------------------

person = {
    "name": "Ada",
    "age": 25,
    "city": "London",
}

match person:
    case {"name": name, "age": age}:
        print(name, age)

# Ada 25

# Extra keys are allowed.

match person:
    case {"name": name, **remaining}:
        print(remaining)

# {'age': 25, 'city': 'London'}

# Require an exact set of keys using a guard.

match person:
    case {"name": name, "age": age, **rest} if not rest:
        print("Exactly two fields")
    case _:
        print("Other fields present")

# Other fields present

# {} matches any mapping, including nonempty mappings.

match {"x": 1}:
    case {}:
        print("A mapping")

# A mapping

# Mapping lookup does not call defaultdict's missing-key factory.

# Mapping keys in patterns must be literals or dotted value patterns.
# **rest must come last.
# **_ is invalid syntax.


# -----------------------------------------------------------------------------
# 24.7 Guards
# -----------------------------------------------------------------------------

number = -5

match number:
    case n if n < 0:
        print("Negative")
    case 0:
        print("Zero")
    case n if n > 0:
        print("Positive")

# Negative

# Guards run after the pattern matches.

match [3, 3]:
    case [x, y] if x == y:
        print("Equal")
    case [x, y]:
        print("Different")

# Equal

# case [x, x]:                     # SyntaxError, repeated capture


# -----------------------------------------------------------------------------
# 24.8 Class patterns
# -----------------------------------------------------------------------------

def describe(value):
    match value:
        case None:
            return "missing"
        case bool():
            return "boolean"
        case int(n):
            return f"integer {n}"
        case float(n):
            return f"float {n}"
        case str(text):
            return f"text {text}"
        case list(items):
            return f"list of {len(items)}"
        case dict():
            return "dictionary"
        case _:
            return "other"


describe(True)                  # => 'boolean'
describe(42)                    # => 'integer 42'
describe(3.14)                  # => 'float 3.14'
describe("Ada")                 # => 'text Ada'
describe([1, 2])                # => 'list of 2'
describe(None)                  # => 'missing'

# bool must precede int when they require different behavior.

match True:
    case 1:
        print("Matched 1")

# Matched 1

# Numeric literal patterns use equality.
# True, False and None patterns use identity.


# -----------------------------------------------------------------------------
# 24.9 AS patterns
# -----------------------------------------------------------------------------

command = ["move", 10, 20]

match command:
    case ["move", x, y] as entire:
        print(x, y, entire)

# 10 20 ['move', 10, 20]

match ("add", 42):
    case ("add" | "remove", value):
        print(value)

# 42

match ("add", 42):
    case (("add" | "remove") as action, value):
        print(action, value)

# add 42

# OR pattern alternatives must bind the same names.

# case ("add", x) | ("remove", y):
#     pass
#
# SyntaxError


# -----------------------------------------------------------------------------
# 24.10 Nested patterns
# -----------------------------------------------------------------------------

event = {
    "type": "payment",
    "customer": {
        "name": "Ada",
    },
    "amount": 1250,
}

match event:
    case {
        "type": "payment",
        "customer": {"name": str() as name},
        "amount": int() as amount,
    } if amount > 0:
        print(name, amount)

    case _:
        print("Invalid payment")

# Ada 1250


# =============================================================================
# 25. BYTES — bytes
# =============================================================================

# bytes is an immutable sequence of integers from 0 through 255.

data = b"ABC"

type(data)                      # => <class 'bytes'>

len(data)                       # => 3
list(data)                      # => [65, 66, 67]

data[0]                         # => 65
data[-1]                        # => 67

data[:1]                        # => b'A'
data[1:]                        # => b'BC'

data[::-1]                      # => b'CBA'

65 in data                      # => True
b"A" in data                    # => True
b"AB" in data                   # => True

# "A" in data                   # TypeError
# 256 in data                   # ValueError

for value in data:
    print(value)

# 65
# 66
# 67


# -----------------------------------------------------------------------------
# 25.1 Construction
# -----------------------------------------------------------------------------

bytes()                         # => b''

bytes(3)                        # => b'\x00\x00\x00'

bytes([65, 66, 67])             # => b'ABC'

bytes((0, 1, 255))              # => b'\x00\x01\xff'

bytes(range(4))                 # => b'\x00\x01\x02\x03'

bytes("Hello", "utf-8")         # => b'Hello'

"Hello".encode()                # => b'Hello'

bytes(bytearray(b"ABC"))        # => b'ABC'

# bytes("Hello")                # TypeError, requires an encoding
# bytes(-1)                     # ValueError
# bytes([256])                  # ValueError
# bytes([-1])                   # ValueError

b"ABC" + b"DEF"                 # => b'ABCDEF'
b"AB" * 3                       # => b'ABABAB'

# b"ABC" + "DEF"                # TypeError

b"\x41\x42\x43"                 # => b'ABC'
rb"\n"                          # => b'\\n'

# b"é"                          # SyntaxError


# =============================================================================
# 25.2 ALL 42 PUBLIC BYTES METHODS
# =============================================================================

# These methods are also available on bytearray.

# 01. decode()

b"ABC".decode()                 # => 'ABC'
b"\xc3\xa9".decode("utf-8")     # => 'é'

b"\xff".decode("utf-8", errors="replace")
# => '�'

# 02. hex()

b"ABC".hex()                    # => '414243'

b"ABC".hex(":")                 # => '41:42:43'

b"\x00\x01\x02".hex(":", 2)    # => '00:0102'
b"\x00\x01\x02".hex(":", -2)   # => '0001:02'

# Positive group counts begin on the right.
# Negative group counts begin on the left.

# 03. fromhex()

bytes.fromhex("414243")         # => b'ABC'
bytes.fromhex("41 42 43")       # => b'ABC'
bytes.fromhex("41\n42\t43")     # => b'ABC'

bytes.fromhex(b"41 42")         # => b'AB', Python 3.14+

# bytes.fromhex("123")          # ValueError
# bytes.fromhex("GG")           # ValueError

# 04. count()

b"banana".count(b"a")           # => 3
b"banana".count(97)             # => 3

# 05–08. find(), rfind(), index(), rindex()

data = b"banana"

data.find(b"na")                # => 2
data.rfind(b"na")               # => 4

data.index(b"na")               # => 2
data.rindex(b"na")              # => 4

data.find(97)                   # => 1
data.find(b"x")                 # => -1

# data.index(b"x")              # ValueError

# 09–10. startswith(), endswith()

b"Python".startswith(b"Py")     # => True
b"Python".endswith(b"on")       # => True

b"Python".startswith((b"Py", b"Ja"))
# => True

# 11–13. strip(), lstrip(), rstrip()

b"  ABC  ".strip()              # => b'ABC'
b"  ABC  ".lstrip()             # => b'ABC  '
b"  ABC  ".rstrip()             # => b'  ABC'

b"---ABC---".strip(b"-")        # => b'ABC'

# 14–15. removeprefix(), removesuffix()

b"prefix_name".removeprefix(b"prefix_")
# => b'name'

b"image.png".removesuffix(b".png")
# => b'image'

# 16–20. capitalize(), lower(), upper(), title(), swapcase()

b"hELLO".capitalize()           # => b'Hello'
b"HELLO".lower()                # => b'hello'
b"hello".upper()                # => b'HELLO'

b"hello world".title()          # => b'Hello World'
b"Hello".swapcase()             # => b'hELLO'

# These operations use ASCII character rules.

b"\xc3\xa9".upper()             # => b'\xc3\xa9'
"é".upper()                     # => 'É'

# 21–28. Classification methods

b"ABC".isalpha()                # => True
b"ABC123".isalnum()             # => True
b"ABC".isascii()                # => True

b"123".isdigit()                # => True
b"abc".islower()                # => True
b"ABC".isupper()                # => True

b" \t\n".isspace()              # => True
b"Hello World".istitle()        # => True

b"\xff".isascii()               # => False
b"\xc3\xa9".isalpha()           # => False

# 29–31. split(), rsplit(), splitlines()

b"A B C".split()                # => [b'A', b'B', b'C']

b"a:b:c".split(b":", 1)         # => [b'a', b'b:c']

b"a:b:c".rsplit(b":", 1)        # => [b'a:b', b'c']

b"a\r\nb\n".splitlines()        # => [b'a', b'b']

# 32–33. partition(), rpartition()

b"a:b:c".partition(b":")
# => (b'a', b':', b'b:c')

b"a:b:c".rpartition(b":")
# => (b'a:b', b':', b'c')

# 34. join()

b"-".join([b"A", b"B", b"C"])
# => b'A-B-C'

# 35. replace()

b"hello".replace(b"l", b"L")    # => b'heLLo'

# 36–37. maketrans(), translate()

table = bytes.maketrans(b"abc", b"ABC")

b"abc123".translate(table)      # => b'ABC123'

b"abc123".translate(table, delete=b"123")
# => b'ABC'

b"a-b-c".translate(None, delete=b"-")
# => b'abc'

# 38–42. center(), ljust(), rjust(), zfill(), expandtabs()

b"A".center(5, b".")            # => b'..A..'
b"A".ljust(3, b".")             # => b'A..'
b"A".rjust(3, b".")             # => b'..A'

b"-7".zfill(4)                  # => b'-007'

b"a\tb".expandtabs(4)           # => b'a   b'

# Bytes also support percentage formatting.

b"%s %04d" % (b"ID", 7)         # => b'ID 0007'
b"%b" % b"ABC"                  # => b'ABC'

# bytes has no str-style casefold(), isdecimal() or format().


# =============================================================================
# 26. BYTEARRAYS — bytearray
# =============================================================================

# Mutable binary sequences.

data = bytearray(b"ABC")

data                            # => bytearray(b'ABC')

data[0]                         # => 65

data[0] = 90

data                            # => bytearray(b'ZBC')

data[1:3] = b"XY"

data                            # => bytearray(b'ZXY')

# Assign integer values to individual positions.

# data[0] = b"A"                # TypeError
# data[0] = 256                 # ValueError

data[0] = ord("A")

data                            # => bytearray(b'AXY')

# Slice assignment can resize.

data[1:] = b"BCDE"

data                            # => bytearray(b'ABCDE')

del data[2:4]

data                            # => bytearray(b'ABE')


# -----------------------------------------------------------------------------
# 26.1 Construction
# -----------------------------------------------------------------------------

bytearray()                     # => bytearray(b'')

bytearray(3)                    # => bytearray(b'\x00\x00\x00')

bytearray([65, 66, 67])         # => bytearray(b'ABC')

bytearray("ABC", "utf-8")       # => bytearray(b'ABC')

bytearray.fromhex("41 42 43")   # => bytearray(b'ABC')

bytearray.fromhex(b"41 42")     # Python 3.14+


# -----------------------------------------------------------------------------
# 26.2 Shared bytes methods
# -----------------------------------------------------------------------------

# All 42 bytes methods are available on bytearray.

data = bytearray(b"hello")

data.upper()                    # => bytearray(b'HELLO')

data                            # => bytearray(b'hello')

# String-like transformations return new objects.

data.replace(b"l", b"L")        # => bytearray(b'heLLo')

data.decode()                   # => 'hello'
data.hex()                      # => '68656c6c6f'

data.split(b"e")
# => [bytearray(b'h'), bytearray(b'llo')]


# -----------------------------------------------------------------------------
# 26.3 Nine additional bytearray methods
# -----------------------------------------------------------------------------

data = bytearray(b"AB")

# 43. append()

data.append(67)

data                            # => bytearray(b'ABC')

# 44. extend()

data.extend(b"DE")

data                            # => bytearray(b'ABCDE')

data.extend([70, 71])

data                            # => bytearray(b'ABCDEFG')

# 45. insert()

data.insert(0, 88)

data                            # => bytearray(b'XABCDEFG')

# 46. pop()

data.pop()                      # => 71

data                            # => bytearray(b'XABCDEF')

# 47. remove()

data.remove(88)

data                            # => bytearray(b'ABCDEF')

# 48. reverse()

data.reverse()

data                            # => bytearray(b'FEDCBA')

# 49. copy()

clone = data.copy()

clone is data                   # => False

# 50. clear()

data.clear()

data                            # => bytearray(b'')

# 51. resize() — Python 3.14+

data = bytearray(b"ABC")

data.resize(5)

data                            # => bytearray(b'ABC\x00\x00')

data.resize(2)

data                            # => bytearray(b'AB')

# data.resize(-1)               # ValueError

# All 51 public bytearray methods covered.


# =============================================================================
# 27. MEMORY VIEWS — memoryview
# =============================================================================

# A memoryview accesses an existing buffer without copying its contents.

buffer = bytearray(b"ABCA")

view = memoryview(buffer)

view[0]                         # => 65
view[1]                         # => 66

view[0] = 90

buffer                          # => bytearray(b'ZBCA')

buffer[1] = 88

view.tobytes()                  # => b'ZXCA'

# Changes are visible through both objects.


# -----------------------------------------------------------------------------
# 27.1 Views versus copies
# -----------------------------------------------------------------------------

buffer = bytearray(b"ABCDE")

copied = buffer[1:4]

view = memoryview(buffer)
section = view[1:4]

section[0] = 90

buffer                          # => bytearray(b'AZCDE')
copied                          # => bytearray(b'BCD')
section.tobytes()               # => b'ZCD'

# Slicing a memoryview generally creates another view.


# -----------------------------------------------------------------------------
# 27.2 Public attributes
# -----------------------------------------------------------------------------

buffer = bytearray(b"ABCA")

v = memoryview(buffer)

v.obj is buffer                 # => True

v.readonly                      # => False
v.format                        # => 'B', unsigned bytes

v.itemsize                      # => 1
v.nbytes                        # => 4
v.ndim                          # => 1

v.shape                         # => (4,)
v.strides                       # => (1,)
v.suboffsets                    # => ()

v.c_contiguous                  # => True
v.f_contiguous                  # => True
v.contiguous                    # => True

len(v)                          # => 4

# A strided view skips bytes.

every_other = v[::2]

every_other.tolist()            # => [65, 67]
every_other.strides             # => (2,)
every_other.contiguous          # => False


# -----------------------------------------------------------------------------
# 27.3 Public methods
# -----------------------------------------------------------------------------

v.tobytes()                     # => b'ABCA'
v.tolist()                      # => [65, 66, 67, 65]
v.hex()                         # => '41424341'
v.hex(":")                      # => '41:42:43:41'

# count() and index() — Python 3.14+

v.count(65)                     # => 2
v.index(65)                     # => 0
v.index(65, 1)                  # => 3
v.index(66, 1, 3)               # => 1

v.count(b"A")                   # => 0, elements are integers

# v.index(255)                  # ValueError

# toreadonly()

readonly = v.toreadonly()

readonly.readonly               # => True

# readonly[0] = 42              # TypeError

v[0] = 90

readonly[0]                     # => 90

# Read-only views still reflect changes made through other references.


# -----------------------------------------------------------------------------
# 27.4 cast()
# -----------------------------------------------------------------------------

v = memoryview(bytearray(b"ABCD"))

grid = v.cast("B", shape=(2, 2))

grid.ndim                       # => 2
grid.shape                      # => (2, 2)
grid.strides                    # => (2, 1)

grid.tolist()                   # => [[65, 66], [67, 68]]

grid[0, 0]                      # => 65
grid[1, 0]                      # => 67

len(grid)                       # => 2
grid.nbytes                     # => 4

grid[1, 1] = 90

v.tobytes()                     # => b'ABCZ'

flat = grid.cast("B")

flat.tolist()                   # => [65, 66, 67, 90]

# A cast reinterprets the same underlying bytes.

raw = memoryview(b"\x01\x00\x02\x00")

words = raw.cast("H")

words.itemsize                  # Commonly 2 bytes
words.tolist()                  # Depends on native byte order

# Casts require compatible lengths, formats and contiguous storage.


# -----------------------------------------------------------------------------
# 27.5 release() and buffer management
# -----------------------------------------------------------------------------

buffer = bytearray(b"ABC")

v = memoryview(buffer)

# buffer.append(68)             # BufferError while the view is active

v.release()

buffer.append(68)

buffer                          # => bytearray(b'ABCD')

# v[0]                          # ValueError, released memoryview

# Context managers automatically release their views.

with memoryview(buffer) as v:
    v[0] = 90
    print(v.tobytes())

# b'ZBCD'

buffer.append(69)               # Allowed after the view is released

# Any remaining active child views must also be released before resizing.


# -----------------------------------------------------------------------------
# 27.6 Read-only buffers
# -----------------------------------------------------------------------------

v = memoryview(b"ABC")

v.readonly                      # => True

# v[0] = 90                     # TypeError

hash(v)                         # Valid for this read-only byte view

# Writable memoryviews are unhashable.

# All 20 public memoryview methods and attributes covered.


# =============================================================================
# 28. SPECIALIZED COLLECTIONS — collections
# =============================================================================

# -----------------------------------------------------------------------------
# 28.1 Counter
# -----------------------------------------------------------------------------

from collections import Counter

counts = Counter("banana")

counts                          # => Counter({'a': 3, 'n': 2, 'b': 1})

counts["a"]                     # => 3
counts["z"]                     # => 0

"z" in counts                   # => False

counts.most_common()

# => [('a', 3), ('n', 2), ('b', 1)]

counts.most_common(2)

# => [('a', 3), ('n', 2)]

counts.total()                  # => 6

list(counts.elements())

# => ['b', 'a', 'a', 'a', 'n', 'n']

# update adds counts.

counts.update("aa")

counts["a"]                     # => 5

counts.subtract("aaaaaa")

counts["a"]                     # => -1

# elements() ignores nonpositive counts.

list(counts.elements())         # => ['b', 'n', 'n']

# Counter arithmetic

a = Counter(a=3, b=1)
b = Counter(a=1, b=2)

a + b                           # => Counter({'a': 4, 'b': 3})
a - b                           # => Counter({'a': 2})

a & b                           # Minimum positive counts
a | b                           # Maximum positive counts

a & b                           # => Counter({'a': 1, 'b': 1})
a | b                           # => Counter({'a': 3, 'b': 2})

# Arithmetic operations discard nonpositive results.

c = Counter(a=2, b=-3, c=0)

+c                              # => Counter({'a': 2})
-c                              # => Counter({'b': 3})

Counter(a=1) == Counter(a=1, b=0)
# => True

# Counter.fromkeys(["a", "b"]) # NotImplementedError


# -----------------------------------------------------------------------------
# 28.2 defaultdict
# -----------------------------------------------------------------------------

from collections import defaultdict

groups = defaultdict(list)

groups["fruit"].append("apple")
groups["fruit"].append("banana")
groups["vegetable"].append("carrot")

dict(groups)

# => {'fruit': ['apple', 'banana'], 'vegetable': ['carrot']}

groups.default_factory          # => <class 'list'>

# Accessing a missing key creates a value.

groups["drink"]                 # => []

"drink" in groups               # => True

# get() does not invoke the default factory.

groups.get("dessert")           # => None

"dessert" in groups             # => False

# Counting

counts = defaultdict(int)

for letter in "banana":
    counts[letter] += 1

dict(counts)                    # => {'b': 1, 'a': 3, 'n': 2}

# Group distinct values

groups = defaultdict(set)

groups["admin"].add("Ada")
groups["admin"].add("Ada")

groups["admin"]                 # => {'Ada'}

# Custom default

balances = defaultdict(lambda: 100)

balances["Ada"]                 # => 100

# Disable automatic generation of missing values.

balances.default_factory = None

# balances["Unknown"]           # KeyError


# -----------------------------------------------------------------------------
# 28.3 deque
# -----------------------------------------------------------------------------

from collections import deque

q = deque([1, 2, 3])

q.append(4)
q.appendleft(0)

list(q)                         # => [0, 1, 2, 3, 4]

q.pop()                         # => 4
q.popleft()                     # => 0

list(q)                         # => [1, 2, 3]

q.extend([4, 5])

list(q)                         # => [1, 2, 3, 4, 5]

q.extendleft([0, -1])

list(q)                         # => [-1, 0, 1, 2, 3, 4, 5]

# extendleft reverses incoming order.

q = deque([1, 2, 3, 4])

q.rotate(1)

list(q)                         # => [4, 1, 2, 3]

q.rotate(-2)

list(q)                         # => [2, 3, 4, 1]

q.reverse()

list(q)                         # => [1, 4, 3, 2]

q.count(4)                      # => 1
q.index(4)                      # => 1

q.insert(1, 99)
q.remove(99)

copy_of_q = q.copy()

q.clear()

q                               # => deque([])

# Bounded deque

recent = deque(maxlen=3)

recent.extend([1, 2, 3])

recent.append(4)

list(recent)                    # => [2, 3, 4]

recent.appendleft(1)

list(recent)                    # => [1, 2, 3]

recent.maxlen                   # => 3

# recent.insert(1, 99)          # IndexError, bounded deque is full

recent[0]                       # => 1
recent[-1]                      # => 3

# recent[1:3]                   # TypeError, no direct slicing


# -----------------------------------------------------------------------------
# 28.4 namedtuple
# -----------------------------------------------------------------------------

from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])

p = Point(10, 20)

p.x                             # => 10
p.y                             # => 20

p[0]                            # => 10
p[1]                            # => 20

x, y = p

p == (10, 20)                   # => True

# p.x = 100                     # AttributeError

p._fields                       # => ('x', 'y')

p._asdict()                     # => {'x': 10, 'y': 20}

p._replace(x=99)                # => Point(x=99, y=20)

Point._make([3, 4])             # => Point(x=3, y=4)

# Default values apply to the rightmost fields.

User = namedtuple("User", "name active", defaults=[True])

User("Ada")                     # => User(name='Ada', active=True)

User._field_defaults            # => {'active': True}


# -----------------------------------------------------------------------------
# 28.5 OrderedDict
# -----------------------------------------------------------------------------

from collections import OrderedDict

# Ordinary dictionaries preserve insertion order.
# OrderedDict additionally supports efficient explicit reordering.

d = OrderedDict([("a", 1), ("b", 2), ("c", 3)])

d.move_to_end("a")

list(d)                         # => ['b', 'c', 'a']

d.move_to_end("a", last=False)

list(d)                         # => ['a', 'b', 'c']

d.popitem(last=False)           # => ('a', 1)
d.popitem(last=True)            # => ('c', 3)

a = OrderedDict([("x", 1), ("y", 2)])
b = OrderedDict([("y", 2), ("x", 1)])

a == b                          # => False

dict(a) == dict(b)              # => True

a == {"y": 2, "x": 1}           # => True


# -----------------------------------------------------------------------------
# 28.6 ChainMap
# -----------------------------------------------------------------------------

from collections import ChainMap

defaults = {"theme": "light", "language": "en"}
settings = {"theme": "dark"}

config = ChainMap(settings, defaults)

config["theme"]                 # => 'dark'
config["language"]              # => 'en'

# Lookup searches mappings from first to last.

config["language"] = "fr"

settings                        # => {'theme': 'dark', 'language': 'fr'}
defaults                        # => {'theme': 'light', 'language': 'en'}

# Ordinary writes and deletions affect the first mapping.

del config["language"]

config["language"]              # => 'en'

child = config.new_child({"theme": "blue"})

child["theme"]                  # => 'blue'

child.parents["theme"]          # => 'dark'

child.maps                      # Underlying mappings

dict(child)                     # Combined visible values


# -----------------------------------------------------------------------------
# 28.7 Other collection helpers
# -----------------------------------------------------------------------------

from collections import UserDict, UserList, UserString

UserList([1, 2, 3]).data         # => [1, 2, 3]
UserDict({"a": 1}).data          # => {'a': 1}
UserString("Python").data        # => 'Python'

# These wrappers are convenient starting points for custom collections.

from collections.abc import (
    Iterable,
    Iterator,
    Sequence,
    MutableSequence,
    Mapping,
    MutableMapping,
    Set,
    Hashable,
)

isinstance([1, 2], Iterable)       # => True
isinstance([1, 2], Iterator)       # => False

isinstance(iter([1, 2]), Iterator) # => True

isinstance("abc", Sequence)       # => True
isinstance([], MutableSequence)   # => True

isinstance({}, Mapping)           # => True
isinstance({}, MutableMapping)    # => True

isinstance(set(), Set)            # => True
isinstance(42, Hashable)          # => True

# Part 4 covers these abstract base classes and custom implementations.


# =============================================================================
# 29. TYPED ARRAYS — array
# =============================================================================

from array import array

# Arrays store elements of one specified machine-level type.

numbers = array("i", [10, 20, 30])

numbers[0]                       # => 10
numbers.tolist()                 # => [10, 20, 30]

numbers.typecode                 # => 'i'
numbers.itemsize                 # Bytes per element, platform-dependent

# Common type codes

# b    Signed char
# B    Unsigned char
# h    Signed short
# H    Unsigned short
# i    Signed int
# I    Unsigned int
# l    Signed long
# L    Unsigned long
# q    Signed long long
# Q    Unsigned long long
# f    Floating-point
# d    Double precision
# w    Unicode character, Python 3.13+
# u    Older Unicode representation, deprecated

numbers.append(40)
numbers.extend([50, 60])
numbers.insert(0, 5)

numbers.tolist()                 # => [5, 10, 20, 30, 40, 50, 60]

numbers.remove(5)
numbers.pop()                    # => 60

numbers.index(20)                # => 1
numbers.count(30)                # => 1

numbers.reverse()

numbers.tolist()                 # => [50, 40, 30, 20, 10]

# numbers.append("A")           # TypeError

small = array("B", [0, 255])

# small.append(256)             # OverflowError

# An array slice assignment requires a compatible array.

numbers[0:2] = array("i", [1, 2])

# numbers[0:2] = [1, 2]        # TypeError


# -----------------------------------------------------------------------------
# 29.1 Array conversion and binary storage
# -----------------------------------------------------------------------------

a = array("B", [1, 2])

a.fromlist([3])

a.frombytes(b"\x04\x05")

a.tolist()                      # => [1, 2, 3, 4, 5]

a.tobytes()                     # => b'\x01\x02\x03\x04\x05'

address, length = a.buffer_info()

length                          # => 5

# byteswap() reverses byte order within supported element widths.

values = array("H", [1, 2])

values.byteswap()
values.byteswap()

values.tolist()                 # => [1, 2]

# Binary file-like objects

from io import BytesIO

stream = BytesIO()

a.tofile(stream)

stream.seek(0)

b = array("B")

b.fromfile(stream, 5)

b.tolist()                      # => [1, 2, 3, 4, 5]

# Unicode arrays

letters = array("w")

letters.fromunicode("ABC")

letters.tounicode()             # => 'ABC'

a.clear()                       # Python 3.13+


# =============================================================================
# 30. STACKS, QUEUES AND HEAPS
# =============================================================================

# -----------------------------------------------------------------------------
# 30.1 Stack — last in, first out
# -----------------------------------------------------------------------------

stack = []

stack.append("A")
stack.append("B")
stack.append("C")

stack[-1]                       # => 'C'

stack.pop()                     # => 'C'
stack.pop()                     # => 'B'
stack.pop()                     # => 'A'

# Undo history is a common stack application.

history = []

history.append("typed A")
history.append("typed B")
history.append("deleted A")

last_action = history.pop()

last_action                     # => 'deleted A'


# -----------------------------------------------------------------------------
# 30.2 Queue — first in, first out
# -----------------------------------------------------------------------------

from collections import deque

queue = deque()

queue.append("Ada")
queue.append("Grace")
queue.append("Alan")

queue[0]                        # => 'Ada'

queue.popleft()                 # => 'Ada'
queue.popleft()                 # => 'Grace'
queue.popleft()                 # => 'Alan'

# list.pop(0) requires shifting remaining elements.
# deque.popleft() is designed for efficient front removal.


# -----------------------------------------------------------------------------
# 30.3 Priority queues and min-heaps
# -----------------------------------------------------------------------------

import heapq

heap = [5, 1, 3]

heapq.heapify(heap)

heap[0]                         # => 1

heapq.heappush(heap, 2)

heapq.heappop(heap)             # => 1

heap[0]                         # => 2

# Only the smallest element is guaranteed at index 0.
# Iterating over a heap does not guarantee sorted order.

# Push then remove the smallest.

heapq.heappushpop(heap, 0)      # => 0

# Remove the current smallest, then insert the new item.

heapq.heapreplace(heap, 7)      # => 2

sorted(heap)                    # => [3, 5, 7]

# heapq.heappop([])             # IndexError
# heapq.heapreplace([], 1)      # IndexError

heapq.heappushpop([], 10)       # => 10


# -----------------------------------------------------------------------------
# 30.4 Selecting largest and smallest values
# -----------------------------------------------------------------------------

numbers = [9, 2, 5, 1, 8, 4]

heapq.nsmallest(3, numbers)     # => [1, 2, 4]
heapq.nlargest(3, numbers)      # => [9, 8, 5]

words = ["a", "python", "hello", "go"]

heapq.nlargest(2, words, key=len)

# => ['python', 'hello']

# Merge already-sorted iterables lazily.

list(heapq.merge([1, 3, 5], [2, 4, 6]))

# => [1, 2, 3, 4, 5, 6]


# -----------------------------------------------------------------------------
# 30.5 Max-heaps — Python 3.14+
# -----------------------------------------------------------------------------

heap = [5, 1, 3]

heapq.heapify_max(heap)

heap[0]                         # => 5

heapq.heappush_max(heap, 7)

heapq.heappop_max(heap)         # => 7

heapq.heappushpop_max(heap, 10) # => 10

heapq.heapreplace_max(heap, 0)  # => 5

sorted(heap)                    # => [0, 1, 3]


# -----------------------------------------------------------------------------
# 30.6 Priority queues with records
# -----------------------------------------------------------------------------

tasks = []

heapq.heappush(tasks, (3, "Low priority"))
heapq.heappush(tasks, (1, "Urgent"))
heapq.heappush(tasks, (2, "Normal"))

heapq.heappop(tasks)            # => (1, 'Urgent')
heapq.heappop(tasks)            # => (2, 'Normal')

# Equal priorities compare subsequent tuple elements.
# A unique counter prevents comparing incompatible task objects.

from itertools import count

sequence = count()

tasks = []

heapq.heappush(tasks, (1, next(sequence), {"task": "A"}))
heapq.heappush(tasks, (1, next(sequence), {"task": "B"}))

heapq.heappop(tasks)

# => (1, 0, {'task': 'A'})


# =============================================================================
# 31. BINARY SEARCH AND SORTED INSERTION — bisect
# =============================================================================

import bisect

numbers = [10, 20, 20, 20, 30, 40]

# bisect_left returns the leftmost insertion position.

bisect.bisect_left(numbers, 20)     # => 1

# bisect_right returns the rightmost insertion position.

bisect.bisect_right(numbers, 20)    # => 4

bisect.bisect(numbers, 20)          # => 4

bisect.bisect_left(numbers, 25)     # => 4
bisect.bisect_left(numbers, 5)      # => 0
bisect.bisect_left(numbers, 100)    # => 6

# Count occurrences in a sorted list.

left = bisect.bisect_left(numbers, 20)
right = bisect.bisect_right(numbers, 20)

right - left                        # => 3

numbers[left:right]                 # => [20, 20, 20]

# Insert while maintaining sorted order.

numbers = [10, 20, 40]

bisect.insort(numbers, 30)

numbers                             # => [10, 20, 30, 40]

bisect.insort_left(numbers, 20)
bisect.insort_right(numbers, 20)

numbers                             # => [10, 20, 20, 20, 30, 40]


# -----------------------------------------------------------------------------
# 31.1 Binary search on records
# -----------------------------------------------------------------------------

records = [
    ("Ada", 70),
    ("Grace", 80),
    ("Alan", 90),
]

def score(record):
    return record[1]


bisect.bisect_left(records, 85, key=score)

# => 2

# bisect expects the search value already expressed as a key.

bisect.insort(records, ("Sam", 85), key=score)

records

# => [('Ada', 70), ('Grace', 80), ('Sam', 85), ('Alan', 90)]

# insort computes the new record's key during the search.


# =============================================================================
# 32. SEARCHING AND SORTING ALGORITHMS
# =============================================================================

# -----------------------------------------------------------------------------
# 32.1 Linear search — O(n)
# -----------------------------------------------------------------------------

def linear_search(items, target):
    for index, item in enumerate(items):
        if item == target:
            return index

    return None


linear_search([4, 1, 8, 3], 8)     # => 2
linear_search([4, 1, 8, 3], 99)    # => None


# -----------------------------------------------------------------------------
# 32.2 Binary search — O(log n)
# -----------------------------------------------------------------------------

# Requires sorted input.

def binary_search(items, target):
    left = 0
    right = len(items) - 1

    while left <= right:
        middle = (left + right) // 2

        if items[middle] == target:
            return middle

        if items[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return None


binary_search([1, 3, 5, 7, 9], 7)     # => 3
binary_search([1, 3, 5, 7, 9], 6)     # => None
binary_search([], 10)                 # => None

# Each iteration eliminates approximately half the remaining search area.


# -----------------------------------------------------------------------------
# 32.3 Bubble sort — O(n²) worst case
# -----------------------------------------------------------------------------

def bubble_sort(items):
    items = list(items)

    for end in range(len(items) - 1, 0, -1):
        swapped = False

        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True

        if not swapped:
            break

    return items


bubble_sort([5, 2, 8, 1])

# => [1, 2, 5, 8]


# -----------------------------------------------------------------------------
# 32.4 Selection sort — O(n²)
# -----------------------------------------------------------------------------

def selection_sort(items):
    items = list(items)

    for i in range(len(items)):
        smallest = i

        for j in range(i + 1, len(items)):
            if items[j] < items[smallest]:
                smallest = j

        items[i], items[smallest] = items[smallest], items[i]

    return items


selection_sort([5, 2, 8, 1])

# => [1, 2, 5, 8]


# -----------------------------------------------------------------------------
# 32.5 Insertion sort — O(n²) worst case
# -----------------------------------------------------------------------------

def insertion_sort(items):
    items = list(items)

    for i in range(1, len(items)):
        value = items[i]
        j = i - 1

        while j >= 0 and items[j] > value:
            items[j + 1] = items[j]
            j -= 1

        items[j + 1] = value

    return items


insertion_sort([5, 2, 8, 1])

# => [1, 2, 5, 8]

# For ordinary application code, use Python's optimized stable sorting.

sorted([5, 2, 8, 1])              # => [1, 2, 5, 8]


# =============================================================================
# 33. TREES AND GRAPHS
# =============================================================================

# -----------------------------------------------------------------------------
# 33.1 Trees
# -----------------------------------------------------------------------------

# A tree can be represented using an adjacency mapping.

tree = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": [],
}

#               A
#             /   \
#            B     C
#           / \     \
#          D   E     F

tree["A"]                       # => ['B', 'C']
tree["B"]                       # => ['D', 'E']

# Leaf nodes have no children.

[node for node, children in tree.items() if not children]

# => ['D', 'E', 'F']


# -----------------------------------------------------------------------------
# 33.2 Depth-first traversal
# -----------------------------------------------------------------------------

def depth_first(graph, start):
    stack = [start]
    visited = set()
    result = []

    while stack:
        node = stack.pop()

        if node in visited:
            continue

        visited.add(node)
        result.append(node)

        stack.extend(reversed(graph.get(node, [])))

    return result


depth_first(tree, "A")

# => ['A', 'B', 'D', 'E', 'C', 'F']


# -----------------------------------------------------------------------------
# 33.3 Breadth-first traversal
# -----------------------------------------------------------------------------

from collections import deque

def breadth_first(graph, start):
    queue = deque([start])
    visited = {start}
    result = []

    while queue:
        node = queue.popleft()
        result.append(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result


breadth_first(tree, "A")

# => ['A', 'B', 'C', 'D', 'E', 'F']


# -----------------------------------------------------------------------------
# 33.4 Graphs with cycles
# -----------------------------------------------------------------------------

graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"],
}

#       A
#      / \
#     B   C
#      \ /
#       D

breadth_first(graph, "A")

# => ['A', 'B', 'C', 'D']

depth_first(graph, "A")

# => ['A', 'B', 'D', 'C']

# visited prevents repeated processing and infinite cycles.


# -----------------------------------------------------------------------------
# 33.5 Shortest path in an unweighted graph
# -----------------------------------------------------------------------------

def shortest_path(graph, start, destination):
    queue = deque([start])
    previous = {start: None}

    while queue:
        node = queue.popleft()

        if node == destination:
            path = []

            while node is not None:
                path.append(node)
                node = previous[node]

            return path[::-1]

        for neighbor in graph.get(node, []):
            if neighbor not in previous:
                previous[neighbor] = node
                queue.append(neighbor)

    return None


shortest_path(graph, "A", "D")

# => ['A', 'B', 'D']

shortest_path(graph, "A", "A")

# => ['A']

shortest_path(graph, "A", "Z")

# => None

# This example reserves None as the starting-node marker.


# =============================================================================
# 34. TIME AND SPACE COMPLEXITY
# =============================================================================

# Big O describes how resource requirements grow with input size.
#
# n = number of elements
# k = number of selected or inserted elements


# -----------------------------------------------------------------------------
# 34.1 O(1) — constant time
# -----------------------------------------------------------------------------

numbers = [10, 20, 30, 40]

numbers[0]
numbers[-1]
len(numbers)

# The number of list elements barely affects the work required.


# -----------------------------------------------------------------------------
# 34.2 O(log n) — logarithmic time
# -----------------------------------------------------------------------------

# Repeatedly halve the search area.

n = 1024

steps = 0

while n > 1:
    n //= 2
    steps += 1

steps                           # => 10

# Binary search uses this idea.


# -----------------------------------------------------------------------------
# 34.3 O(n) — linear time
# -----------------------------------------------------------------------------

def total(numbers):
    result = 0

    for number in numbers:
        result += number

    return result


# Double the number of elements, approximately double the iterations.


# -----------------------------------------------------------------------------
# 34.4 O(n log n)
# -----------------------------------------------------------------------------

sorted([5, 3, 2, 4, 1])

# Python's built-in sorting has O(n log n) worst-case time.
# Existing ordered runs can substantially improve performance.


# -----------------------------------------------------------------------------
# 34.5 O(n²) — quadratic time
# -----------------------------------------------------------------------------

numbers = [1, 2, 3]

pairs = []

for a in numbers:
    for b in numbers:
        pairs.append((a, b))

len(pairs)                      # => 9

# 10 elements produce 100 pairs.
# 100 elements produce 10,000 pairs.


# -----------------------------------------------------------------------------
# 34.6 Space complexity
# -----------------------------------------------------------------------------

# O(n) additional storage

squares = [x * x for x in range(1000)]

# O(1) additional working storage for this streaming calculation,
# ignoring the size of numeric results.

total = sum(x * x for x in range(1000))

# The generator avoids constructing a list of squares.


# -----------------------------------------------------------------------------
# 34.7 Common operation costs in CPython
# -----------------------------------------------------------------------------

# Operation                         Typical time
#
# list[index]                       O(1)
# list[index] = value               O(1)
# len(list)                         O(1)
# list.append()                     O(1) amortized
# list.extend(k items)              O(k)
# list.pop()                        O(1) amortized
# list.pop(0)                       O(n)
# list.insert(0, value)             O(n)
# list.remove(value)                O(n)
# list.index(value)                 O(n)
# list.count(value)                 O(n)
# value in list                     O(n)
# list.copy()                       O(n)
# list[a:b]                         O(k)
# list.reverse()                    O(n)
# list.sort()                       O(n log n) worst case
#
# tuple[index]                      O(1)
# value in tuple                    O(n)
#
# dict[key]                         O(1) average
# dict[key] = value                 O(1) average
# key in dict                       O(1) average
# value in dict.values()            O(n)
# dict.copy()                       O(n)
#
# value in set                      O(1) average
# set.add(value)                    O(1) average
# set.remove(value)                 O(1) average
# set union                         O(n + m) average
# set intersection                  O(min(n, m)) average for sets
#
# deque.append()                    O(1)
# deque.appendleft()                O(1)
# deque.pop()                       O(1)
# deque.popleft()                   O(1)
# deque middle access               O(n)
#
# heapq.heapify()                   O(n)
# heapq.heappush()                  O(log n)
# heapq.heappop()                   O(log n)
# heap[0]                           O(1)
#
# bisect search                     O(log n)
# bisect insertion into list        O(n)
#
# Graph BFS                         O(V + E)
# Graph DFS                         O(V + E)
#
# V = vertices, E = edges.
#
# Hash operations can degrade to O(n) in unfavorable cases.
# These costs assume reasonably bounded comparison and hashing costs.


# -----------------------------------------------------------------------------
# 34.8 Choosing the right structure
# -----------------------------------------------------------------------------

# Preserve ordering and modify values

items = []

# Fixed collection of related values

point = (10, 20)

# Associate unique keys with values

users = {}

# Efficient repeated membership checks

blocked_users = set()

# Immutable unordered combination

permissions = frozenset({"read", "write"})

# Sequential integers without materializing a list

indices = range(1_000_000)

# Count frequencies

frequencies = Counter()

# Group records

groups = defaultdict(list)

# First-in, first-out processing

queue = deque()

# Last-in, first-out processing

stack = []

# Priority processing

priority_queue = []

# Immutable binary content

data = bytes()

# Mutable binary content

buffer = bytearray()

# Access a buffer without copying

view = memoryview(buffer)

view.release()


# =============================================================================
# 35. PRACTICAL PROGRAMMING PATTERNS
# =============================================================================

# -----------------------------------------------------------------------------
# 35.1 Remove duplicates while preserving order
# -----------------------------------------------------------------------------

numbers = [3, 1, 3, 2, 1, 4]

list(dict.fromkeys(numbers))

# => [3, 1, 2, 4]

# Explicit method

seen = set()
unique = []

for number in numbers:
    if number not in seen:
        seen.add(number)
        unique.append(number)

unique                          # => [3, 1, 2, 4]


# -----------------------------------------------------------------------------
# 35.2 Find duplicates
# -----------------------------------------------------------------------------

numbers = [1, 2, 3, 2, 4, 1, 5]

counts = Counter(numbers)

duplicates = {
    number
    for number, frequency in counts.items()
    if frequency > 1
}

duplicates                      # => {1, 2}


# -----------------------------------------------------------------------------
# 35.3 Frequency counting
# -----------------------------------------------------------------------------

sentence = "python is fun and python is powerful"

words = sentence.casefold().split()

counts = Counter(words)

counts.most_common(2)

# => [('python', 2), ('is', 2)]

# Without Counter

counts = {}

for word in words:
    counts[word] = counts.get(word, 0) + 1

counts["python"]                # => 2


# -----------------------------------------------------------------------------
# 35.4 Find common elements
# -----------------------------------------------------------------------------

first = [1, 2, 3, 4]
second = [3, 4, 5, 6]

set(first) & set(second)

# => {3, 4}

# Preserve the ordering and duplicates of the first sequence.

first = [3, 1, 3, 2, 4]

allowed = set(second)

[x for x in first if x in allowed]

# => [3, 3, 4]


# -----------------------------------------------------------------------------
# 35.5 Group records by a property
# -----------------------------------------------------------------------------

people = [
    {"name": "Ada", "city": "London"},
    {"name": "Grace", "city": "New York"},
    {"name": "Alan", "city": "London"},
]

by_city = defaultdict(list)

for person in people:
    by_city[person["city"]].append(person["name"])

dict(by_city)

# => {'London': ['Ada', 'Alan'], 'New York': ['Grace']}


# -----------------------------------------------------------------------------
# 35.6 Invert a dictionary containing duplicate values
# -----------------------------------------------------------------------------

roles = {
    "Ada": "admin",
    "Grace": "user",
    "Alan": "admin",
}

# A simple inversion loses duplicate roles.

{role: name for name, role in roles.items()}

# => {'admin': 'Alan', 'user': 'Grace'}

# Group the original keys instead.

by_role = defaultdict(list)

for name, role in roles.items():
    by_role[role].append(name)

dict(by_role)

# => {'admin': ['Ada', 'Alan'], 'user': ['Grace']}


# -----------------------------------------------------------------------------
# 35.7 Find the most frequent item
# -----------------------------------------------------------------------------

numbers = [3, 1, 2, 3, 4, 3, 2]

Counter(numbers).most_common(1)

# => [(3, 3)]

def most_frequent(items):
    counts = Counter(items)

    if not counts:
        return None

    return counts.most_common(1)[0][0]


most_frequent(numbers)          # => 3
most_frequent([])               # => None


# -----------------------------------------------------------------------------
# 35.8 Chunk a sequence
# -----------------------------------------------------------------------------

numbers = list(range(10))

size = 3

chunks = [
    numbers[i:i + size]
    for i in range(0, len(numbers), size)
]

chunks

# => [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9]]

# itertools.batched — Python 3.12+

from itertools import batched

list(batched(numbers, 3))

# => [(0, 1, 2), (3, 4, 5), (6, 7, 8), (9,)]

# list(batched(numbers, 3, strict=True))
# ValueError since the final batch is incomplete, Python 3.13+.


# -----------------------------------------------------------------------------
# 35.9 Sliding windows
# -----------------------------------------------------------------------------

numbers = [1, 2, 3, 4, 5]

size = 3

windows = [
    numbers[i:i + size]
    for i in range(len(numbers) - size + 1)
]

windows

# => [[1, 2, 3], [2, 3, 4], [3, 4, 5]]

[sum(window) for window in windows]

# => [6, 9, 12]

# More efficient rolling sums

def rolling_sums(numbers, size):
    if size <= 0:
        raise ValueError("Window size must be positive")

    if size > len(numbers):
        return []

    current = sum(numbers[:size])
    result = [current]

    for index in range(size, len(numbers)):
        current += numbers[index]
        current -= numbers[index - size]
        result.append(current)

    return result


rolling_sums([1, 2, 3, 4, 5], 3)

# => [6, 9, 12]


# -----------------------------------------------------------------------------
# 35.10 Adjacent pairs
# -----------------------------------------------------------------------------

from itertools import pairwise

numbers = [10, 15, 12, 20]

list(pairwise(numbers))

# => [(10, 15), (15, 12), (12, 20)]

[b - a for a, b in pairwise(numbers)]

# => [5, -3, 8]

# Determine whether a sequence is sorted.

all(a <= b for a, b in pairwise([1, 2, 2, 4]))

# => True


# -----------------------------------------------------------------------------
# 35.11 Flatten nested lists by one level
# -----------------------------------------------------------------------------

matrix = [[1, 2], [3], [], [4, 5]]

[value for row in matrix for value in row]

# => [1, 2, 3, 4, 5]

from itertools import chain

list(chain.from_iterable(matrix))

# => [1, 2, 3, 4, 5]


# -----------------------------------------------------------------------------
# 35.12 Find the first matching element
# -----------------------------------------------------------------------------

numbers = [1, 3, 7, 10, 12]

next((n for n in numbers if n % 2 == 0), None)

# => 10

next((n for n in numbers if n > 100), None)

# => None


# -----------------------------------------------------------------------------
# 35.13 Compare dictionaries
# -----------------------------------------------------------------------------

old = {
    "name": "Ada",
    "age": 25,
    "city": "London",
}

new = {
    "name": "Ada",
    "age": 26,
    "country": "UK",
}

added = new.keys() - old.keys()

removed = old.keys() - new.keys()

shared = old.keys() & new.keys()

changed = {
    key: (old[key], new[key])
    for key in shared
    if old[key] != new[key]
}

added                           # => {'country'}
removed                         # => {'city'}
changed                         # => {'age': (25, 26)}


# -----------------------------------------------------------------------------
# 35.14 Calculate a running total
# -----------------------------------------------------------------------------

numbers = [10, 20, 30, 40]

running = []
total = 0

for number in numbers:
    total += number
    running.append(total)

running                         # => [10, 30, 60, 100]

from itertools import accumulate

list(accumulate(numbers))

# => [10, 30, 60, 100]

list(accumulate(numbers, initial=0))

# => [0, 10, 30, 60, 100]


# -----------------------------------------------------------------------------
# 35.15 Check balanced brackets using a stack
# -----------------------------------------------------------------------------

def balanced(text):
    closing = {
        ")": "(",
        "]": "[",
        "}": "{",
    }

    stack = []

    for char in text:
        if char in "([{":
            stack.append(char)

        elif char in closing:
            if not stack:
                return False

            if stack.pop() != closing[char]:
                return False

    return not stack


balanced("()")                  # => True
balanced("([]{})")              # => True
balanced("([)]")                # => False
balanced("(((")                 # => False
balanced(")")                   # => False
balanced("")                    # => True

# This checks bracket structure in plain text.
# Parsing source code also requires recognizing strings and comments.


# =============================================================================
# 36. PART 2 PROJECT — OBSERVATORY SEAT RESERVATION SYSTEM
# =============================================================================

# Extend the ticket system from Part 1.
#
# Requirements
#   Generate seat identifiers.
#   Assign available seats.
#   Prevent duplicate reservations.
#   Maintain a first-in, first-out waiting list.
#   Support cancellations.
#   Automatically promote waiting customers.
#   Process structured commands.
#   Display a seating chart and booking summary.


# -----------------------------------------------------------------------------
# 36.1 Generate the seating layout
# -----------------------------------------------------------------------------

rows = "ABC"
seats_per_row = 4

layout = [
    f"{row}{number}"
    for row in rows
    for number in range(1, seats_per_row + 1)
]

layout

# => ['A1', 'A2', 'A3', 'A4',
#     'B1', 'B2', 'B3', 'B4',
#     'C1', 'C2', 'C3', 'C4']

len(layout)                     # => 12

seat_ids = set(layout)

"A3" in seat_ids                # => True
"D1" in seat_ids                # => False


# -----------------------------------------------------------------------------
# 36.2 Model the current state
# -----------------------------------------------------------------------------

from collections import deque

booked = {
    "Ada": "A1",
    "Grace": "A2",
}

waiting = deque()

occupied = set(booked.values())

available = seat_ids - occupied

len(available)                  # => 10

# Find the first available seat following layout order.

next(seat for seat in layout if seat in available)

# => 'A3'

# Reverse the mapping for seat-based lookup.

occupants = {
    seat: name
    for name, seat in booked.items()
}

occupants["A1"]                 # => 'Ada'


# -----------------------------------------------------------------------------
# 36.3 Display a seating chart
# -----------------------------------------------------------------------------

def seating_chart(layout, booked, width):
    if width <= 0:
        raise ValueError("Width must be positive")

    occupied = set(booked.values())

    for index in range(0, len(layout), width):
        row = layout[index:index + width]

        cells = [
            f"[{'XX' if seat in occupied else seat}]"
            for seat in row
        ]

        print(" ".join(cells))


seating_chart(layout, booked, 4)

# [XX] [XX] [A3] [A4]
# [B1] [B2] [B3] [B4]
# [C1] [C2] [C3] [C4]


# -----------------------------------------------------------------------------
# 36.4 Build the booking processor
# -----------------------------------------------------------------------------

# Each customer can hold one seat.
# Customer names are case-sensitive after trimming whitespace.

def process_bookings(layout, requests):
    if len(layout) != len(set(layout)):
        raise ValueError("Duplicate seat identifiers")

    booked = {}
    waiting = deque()
    events = []

    for request in requests:

        match request:
            case [("book" | "cancel") as action, str() as raw] if raw.strip():
                name = raw.strip()

            case _:
                events.append(("invalid", request))
                continue

        if action == "book":

            if name in booked or name in waiting:
                events.append(("duplicate", name))
                continue

            occupied = set(booked.values())

            free_seat = next(
                (seat for seat in layout if seat not in occupied),
                None,
            )

            if free_seat is None:
                waiting.append(name)
                events.append(("waiting", name))

            else:
                booked[name] = free_seat
                events.append(("booked", name, free_seat))

        elif name in booked:

            seat = booked.pop(name)

            events.append(("cancelled", name, seat))

            if waiting:
                promoted = waiting.popleft()

                booked[promoted] = seat

                events.append(("promoted", promoted, seat))

        elif name in waiting:

            waiting.remove(name)

            events.append(("removed from waitlist", name))

        else:
            events.append(("unknown", name))

    return booked, list(waiting), events


# -----------------------------------------------------------------------------
# 36.5 Simulate a small theater
# -----------------------------------------------------------------------------

layout = ["A1", "A2"]

requests = [
    ("book", "Mia"),
    ("book", "Noor"),
    ("book", "Ivy"),
    ("book", " Ivy "),
    ("book", "Leo"),
    ("cancel", "Mia"),
    ("cancel", "Zoe"),
    ("book",),
]

booked, waiting, events = process_bookings(layout, requests)

booked

# => {'Noor': 'A2', 'Ivy': 'A1'}

waiting

# => ['Leo']

for event in events:
    print(event)

# ('booked', 'Mia', 'A1')
# ('booked', 'Noor', 'A2')
# ('waiting', 'Ivy')
# ('duplicate', 'Ivy')
# ('waiting', 'Leo')
# ('cancelled', 'Mia', 'A1')
# ('promoted', 'Ivy', 'A1')
# ('unknown', 'Zoe')
# ('invalid', ('book',))

seating_chart(layout, booked, 2)

# [XX] [XX]


# -----------------------------------------------------------------------------
# 36.6 Verify the system's invariants
# -----------------------------------------------------------------------------

# An invariant is a condition that must remain true.

# Every assigned seat belongs to the layout.

set(booked.values()) <= set(layout)

# => True

# No seat is assigned to two customers.

len(booked) == len(set(booked.values()))

# => True

# Nobody is both booked and waiting.

set(booked).isdisjoint(waiting)

# => True

# Nobody appears twice in the waiting list.

len(waiting) == len(set(waiting))

# => True

# A waiting list should only exist when all seats are occupied.

not waiting or len(booked) == len(layout)

# => True


# -----------------------------------------------------------------------------
# 36.7 Generate a summary
# -----------------------------------------------------------------------------

def booking_summary(layout, booked, waiting):
    capacity = len(layout)
    occupied = len(booked)

    return {
        "capacity": capacity,
        "occupied": occupied,
        "available": capacity - occupied,
        "waiting": len(waiting),
        "occupancy": occupied / capacity if capacity else 0,
    }


summary = booking_summary(layout, booked, waiting)

summary

# => {
#     'capacity': 2,
#     'occupied': 2,
#     'available': 0,
#     'waiting': 1,
#     'occupancy': 1.0,
# }

print(f"Capacity     {summary['capacity']}")
print(f"Occupied     {summary['occupied']}")
print(f"Available    {summary['available']}")
print(f"Waiting      {summary['waiting']}")
print(f"Occupancy    {summary['occupancy']:.1%}")

# Capacity     2
# Occupied     2
# Available    0
# Waiting      1
# Occupancy    100.0%


# -----------------------------------------------------------------------------
# 36.8 Edge cases to investigate
# -----------------------------------------------------------------------------

process_bookings([], [("book", "Ada")])

# Ada should join the waiting list.

process_bookings(
    ["A1"],
    [
        ("book", "Ada"),
        ("book", "Grace"),
        ("cancel", "Grace"),
        ("cancel", "Ada"),
    ],
)

# Both booked and waiting should end empty.

process_bookings(
    ["A1"],
    [
        ("book", "Ada"),
        ("book", "Ada"),
        ("book", ""),
        ("book", 123),
        ("unknown", "Ada"),
    ],
)

# Only the first request should create a reservation.

# This is an in-memory, sequential implementation.
# Persistent storage comes in Part 5.
# Simultaneous booking requests and synchronization come in Part 6.


# =============================================================================
# 37. PART 2 MASTERY EXERCISES
# =============================================================================

# Predict the results before executing the examples.


# -----------------------------------------------------------------------------
# A. Lists, tuples and slicing
# -----------------------------------------------------------------------------

[1, 2, 3] * 2

[1, 2, 3][-2:]

[1, 2, 3][::-1]

[1, 2, 3][10:100]

[1, 2] == (1, 2)

[1, 2] < [1, 2, 0]

(1)

(1,)

tuple("abc")

[True, 1, 1.0].count(1)

a = [1, 2, 3, 4]
a[1:3] = [99]

a

a = [1, 2, 3]
b = a
a += [4]

b

a = [1, 2, 3]
b = a
a = a + [4]

b

a = [[0]] * 3
a[0].append(1)

a

a = [[0] for _ in range(3)]
a[0].append(1)

a

first, *middle, last = range(5)

first, middle, last


# -----------------------------------------------------------------------------
# B. Ranges, loops and iterators
# -----------------------------------------------------------------------------

list(range(10, 0, -3))

list(range(0, 10, -1))

range(0, 5, 2) == range(0, 6, 2)

list(enumerate("ABC", 5))

list(zip([1, 2, 3], ["a", "b"]))

list(zip(*[(1, 2), (3, 4)]))

all([])

any([])

sum([True, True, False])

x = 100

for x in range(3):
    pass

x

x = 100

[x for x in range(3)]

x

for n in range(5):
    if n == 3:
        break
else:
    print("Finished")

for n in []:
    print(n)
else:
    print("Finished")

iterator = iter([10, 20, 30])

next(iterator)
list(iterator)
list(iterator)


# -----------------------------------------------------------------------------
# C. Dictionaries, sets and comprehensions
# -----------------------------------------------------------------------------

{1: "A", True: "B", 1.0: "C"}

len({1, True, 1.0})

dict.fromkeys("aba", 0)

{"a": 1} | {"a": 2}

{"a": 1}.get("b", 100)

{1, 2, 3} ^ {2, 3, 4}

{1, 2} <= {1, 2, 3}

{1, 2} < {1, 2}

{1, 2} == frozenset({2, 1})

[x ** 2 for x in range(6) if x % 2 == 0]

[x if x > 0 else 0 for x in [-2, 0, 3]]

{x % 3 for x in range(10)}

{x % 2: x for x in range(6)}

[(x, y) for x in range(2) for y in range(3)]

d = dict.fromkeys("abc", [])

d["a"].append(10)

d


# -----------------------------------------------------------------------------
# D. Binary data
# -----------------------------------------------------------------------------

bytes(4)

bytes([65, 66, 67])

b"ABC"[1]

b"ABC"[1:2]

bytes.fromhex("41 42 43")

b"ABC".hex()

b"abc".count(97)

len("é")

len("é".encode("utf-8"))

a = bytearray(b"ABC")
b = memoryview(a)

b[0] = 90

a


# -----------------------------------------------------------------------------
# E. Find and correct the bugs
# -----------------------------------------------------------------------------

# Bug 1 — Unexpected None

numbers = [3, 1, 2]

numbers = numbers.sort()


# Bug 2 — Shared rows

matrix = [[0] * 5] * 5

matrix[0][0] = 100


# Bug 3 — Skipped elements

numbers = [2, 4, 6, 8]

for number in numbers:
    numbers.remove(number)


# Bug 4 — Dictionary changed size

data = {"a": 1, "b": 2}

for key in data:
    del data[key]


# Bug 5 — Unexpected shared lists

groups = dict.fromkeys(["A", "B"], [])

groups["A"].append(100)


# Bug 6 — Unexpected iterator exhaustion

numbers = (x ** 2 for x in range(5))

total = sum(numbers)
maximum = max(numbers)


# Bug 7 — Wrong membership test

person = {"name": "Ada"}

if "Ada" in person:
    print("Found")


# Bug 8 — Missing records

names = ["Ada", "Grace", "Alan"]
scores = [90, 95]

records = list(zip(names, scores))


# Bug 9 — Invalid dictionary key

coordinates = {}

coordinates[[1, 2]] = "Point"


# Bug 10 — Infinite processing

# queue = [1, 2, 3]
#
# for item in queue:
#     queue.append(item)


# -----------------------------------------------------------------------------
# F. Implement these functions independently.
# -----------------------------------------------------------------------------

# 1. Remove duplicate hashable values while preserving insertion order.

def unique(items):
    pass


unique([3, 1, 3, 2, 1])            # Expected [3, 1, 2]


# 2. Return a frequency dictionary without Counter.

def frequencies(items):
    pass


frequencies("banana")

# Expected {'b': 1, 'a': 3, 'n': 2}


# 3. Return the second-largest distinct number.
# Return None if fewer than two distinct numbers exist.

def second_largest(numbers):
    pass


second_largest([5, 5, 4, 3])        # Expected 4
second_largest([-5, -2, -3])        # Expected -3
second_largest([7, 7])              # Expected None


# 4. Flatten one level of nested lists.

def flatten(rows):
    pass


flatten([[1, 2], [], [3, 4]])

# Expected [1, 2, 3, 4]


# 5. Transpose a rectangular matrix.
# Reject unequal row lengths.

def transpose(matrix):
    pass


transpose([[1, 2, 3], [4, 5, 6]])

# Expected [[1, 4], [2, 5], [3, 6]]


# 6. Rotate a sequence to the right by k places.

def rotate(items, k):
    pass


rotate([1, 2, 3, 4, 5], 2)

# Expected [4, 5, 1, 2, 3]

rotate([1, 2, 3], 4)

# Expected [3, 1, 2]

rotate([], 4)

# Expected []


# 7. Group words that contain the same letters.

def group_anagrams(words):
    pass


group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])

# Expected groups
# [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]


# 8. Return the positions of two numbers adding to a target.
# Each position can be used at most once.
# Aim for O(n) average time.

def two_sum(numbers, target):
    pass


two_sum([2, 7, 11, 15], 9)        # Expected (0, 1)
two_sum([3, 3], 6)                # Expected (0, 1)
two_sum([1, 2, 3], 100)           # Expected None


# 9. Find the intersection of two lists, preserving multiplicity.

def common_items(first, second):
    pass


common_items([1, 2, 2, 3], [2, 2, 4])

# Expected [2, 2]


# 10. Determine whether two strings are anagrams.
# Ignore spaces and letter case.

def are_anagrams(a, b):
    pass


are_anagrams("Listen", "Silent")          # Expected True
are_anagrams("Dormitory", "Dirty room")   # Expected True
are_anagrams("Python", "Java")            # Expected False


# 11. Produce a running total without itertools.accumulate.

def running_total(numbers):
    pass


running_total([2, 4, 6, 8])

# Expected [2, 6, 12, 20]


# 12. Find the longest consecutive sequence of integers.
# Ignore duplicates and original ordering.

def longest_consecutive(numbers):
    pass


longest_consecutive([100, 4, 200, 1, 3, 2])

# Expected 4, representing 1, 2, 3, 4


# 13. Implement binary search returning the leftmost matching position.

def first_position(numbers, target):
    pass


first_position([1, 2, 2, 2, 3], 2)       # Expected 1
first_position([1, 2, 3], 5)             # Expected None


# 14. Count the number of connected groups in an undirected graph.

def connected_components(graph):
    pass


connected_components({
    "A": ["B"],
    "B": ["A"],
    "C": ["D"],
    "D": ["C"],
    "E": [],
})

# Expected 3


# -----------------------------------------------------------------------------
# G. Independent project — Library management system
# -----------------------------------------------------------------------------

# Build an in-memory library using only Parts 1 and 2.

books = {
    "B001": {
        "title": "The Art of Programming",
        "copies": 3,
    },
    "B002": {
        "title": "Learning Algorithms",
        "copies": 2,
    },
}

members = set()

loans = {}

waiting_lists = defaultdict(deque)

# Implement the following operations.

def register_member(name):
    pass


def add_book(book_id, title, copies):
    pass


def borrow_book(member, book_id):
    pass


def return_book(member, book_id):
    pass


def available_copies(book_id):
    pass


def member_loans(member):
    pass


def library_summary():
    pass


# Requirements
#
# 01. Reject duplicate member registrations.
# 02. Reject duplicate book identifiers.
# 03. Reject invalid copy counts.
# 04. Prevent borrowing nonexistent books.
# 05. Prevent borrowing the same book twice.
# 06. Allow each member at most three simultaneous loans.
# 07. Maintain a separate FIFO waiting list for each book.
# 08. Prevent duplicate waiting-list entries.
# 09. Promote the next eligible member when a book is returned.
# 10. Never allow available copies to become negative.
# 11. Support searching titles without case sensitivity.
# 12. Display the most frequently borrowed books.
# 13. Calculate the number of available and borrowed copies.
# 14. Process commands using match/case.
# 15. Keep the calculation logic separate from printed output.


# Example interaction

register_member("Ada")
register_member("Grace")
register_member("Alan")
register_member("Sam")

borrow_book("Ada", "B001")
borrow_book("Grace", "B001")
borrow_book("Alan", "B001")

available_copies("B001")            # Expected 0

borrow_book("Sam", "B001")          # Sam joins waiting list

return_book("Ada", "B001")          # Sam receives the returned copy

member_loans("Sam")                 # Should contain B001

available_copies("B001")            # Expected 0


# -----------------------------------------------------------------------------
# H. Advanced challenges
# -----------------------------------------------------------------------------

# 01. Implement a queue using two stacks.
# 02. Implement a stack supporting constant-time minimum lookup.
# 03. Implement a basic least-recently-used cache using OrderedDict.
# 04. Merge two sorted lists without sorted() or heapq.merge().
# 05. Find the k most frequent elements using Counter and heapq.
# 06. Validate a completed Sudoku board using sets.
# 07. Implement a breadth-first maze solver.
# 08. Rotate a square matrix clockwise by 90 degrees.
# 09. Create an inventory system using dictionaries and sets.
# 10. Implement binary file header parsing using bytes and memoryview.
# 11. Build an undo-redo system using two stacks.
# 12. Detect cycles in a directed graph.
# 13. Implement a sparse matrix using tuple dictionary keys.
# 14. Build a leaderboard supporting sorted insertion.
# 15. Optimize your booking system for thousands of seats and customers.


# =============================================================================
# PART 2 — COVERAGE CHECKLIST
# =============================================================================

# Built-in types
#
# list          All 11 public methods
# tuple         Both public methods
# range         Both public methods and three attributes
# slice         indices() and all three attributes
# dict          All 11 public methods
# dict views    Keys, values, items, mapping and set operations
# set           All 17 public methods
# frozenset     All eight public methods
# bytes         All 42 public methods
# bytearray     All 51 public methods, including inherited equivalents
# memoryview    All 20 public methods and attributes

# Built-ins assigned to Part 2
#
# all           any           bytearray      bytes
# dict          enumerate     frozenset      hash
# list          max           memoryview     min
# range         reversed      set            slice
# sorted        sum           tuple          zip

# Language constructs
#
# Sequence operations          Indexing and slicing
# Mutable slice assignment     Extended unpacking
# Membership                   Hashing
# for                          while
# break                        continue
# pass                         Loop else
# List comprehensions          Set comprehensions
# Dictionary comprehensions    Generator expressions
# Assignment expressions       Structural pattern matching

# Standard library
#
# collections                  collections.abc
# array                        copy
# heapq                        bisect
# itertools                    operator

# Algorithms and data structures
#
# Stacks                       Queues
# Priority queues              Heaps
# Trees                        Graphs
# Breadth-first search         Depth-first search
# Binary search                Linear search
# Sorting                      Big O complexity


# =============================================================================
# END OF PART 2 OF 6
# =============================================================================
#
# NEXT — PART 3
#
# Functions, parameters, positional-only and keyword-only arguments,
# *args, **kwargs, scope, namespaces, recursion, closures, lambda,
# higher-order functions, decorators, iterators, generators, yield,
# yield from, itertools, functools, modules, imports and packages.
#
# =============================================================================