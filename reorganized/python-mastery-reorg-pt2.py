# =============================================================================
#                              PYTHON MASTERY
# =============================================================================
#          PART 2 OF 8 — WORKING EFFECTIVELY WITH DATA AND FUNCTIONS
# =============================================================================
#
# Python 3.14 | Learn by example
#
# Part 1 introduced the fundamental building blocks of Python.
#
# In this part, we revisit those building blocks and explore how they
# behave in more complicated situations.
#
# We will examine how Python handles references, mutable objects,
# collections, text, iteration, functions and argument passing.
#
# Many examples demonstrate different approaches to the same problem
# so that their behavior and practical applications become clear.
#
# Read examples individually, from top to bottom.
#
# => indicates the resulting value of an expression.
#
# Intentional errors are commented out or handled within the example.
#
# =============================================================================
# PART 2 — CONTENTS
# =============================================================================
#
# 01. References, equality, mutation and rebinding
# 02. Multiple assignment and starred unpacking
# 03. Advanced indexing, slicing and slice assignment
# 04. List operations and all 11 public methods
# 05. Tuples, ranges and slice objects
# 06. Dictionaries and all 11 public methods
# 07. Dictionary merging, views and read-only proxies
# 08. Hashing and hashable objects
# 09. Sets and frozen sets
# 10. Nested collections and matrices
# 11. Aliasing, shallow copying and deep copying
# 12. Advanced loops, assignment expressions and iterators
# 13. List, set and dictionary comprehensions
# 14. Sorting, custom keys and stable sorting
# 15. Unicode, code points and encoding
# 16. All 47 public string methods
# 17. String representations and conversions
# 18. Advanced f-strings and formatting
# 19. Operator precedence, associativity and evaluation order
# 20. Function execution, defaults and sentinel objects
# 21. Positional-only and keyword-only parameters
# 22. Variable arguments, unpacking and argument binding
# 23. Mutation, rebinding and side effects in functions
# 24. Scope and name lookup
# 25. Functions as values, callbacks and lambda expressions
# 26. Docstrings and introductory type annotations
# 27. Counter, defaultdict and deque
# 28. Practical programming patterns and complete worked examples
#
# =============================================================================


# =============================================================================
# 1. REFERENCES, EQUALITY, MUTATION AND REBINDING
# =============================================================================

# In Part 1, the observatory could calculate the price of a ticket.
#
# Now the observatory needs to track individual seats and determine
# which seats are available.
#
# Suppose two employees need access to the same seating information.

available = ["A1", "A2", "A3"]

front_desk = available

front_desk.remove("A2")

front_desk                      # => ['A1', 'A3']

available                       # => ['A1', 'A3']


# We modified front_desk.
#
# Why did available also change?
#
# Both variables refer to the same list.
#
#
# Before the reservation
#
# available  ───┐
#               ├──> ["A1", "A2", "A3"]
# front_desk ───┘
#
#
# After the reservation
#
# available  ───┐
#               ├──> ["A1", "A3"]
# front_desk ───┘
#
#
# Python created one list.
# Two names provide access to that list.
#
# An additional name referring to the same object is called an alias.


# -----------------------------------------------------------------------------
# 1.1 Assignment creates references
# -----------------------------------------------------------------------------

a = [10, 20, 30]

b = a

a is b                          # => True

id(a) == id(b)                  # => True


b.append(40)

a                               # => [10, 20, 30, 40]

b                               # => [10, 20, 30, 40]


# Both variables provide access to the same object.
# Assignment alone does not create a copy.


# -----------------------------------------------------------------------------
# 1.2 Equality and identity
# -----------------------------------------------------------------------------

a = [1, 2, 3]

b = [1, 2, 3]

c = a


# Equality compares values.

a == b                          # => True

a == c                          # => True


# Identity determines whether two references lead to the same object.

a is b                          # => False

a is c                          # => True


# Objects can have equal values while maintaining separate identities.


# -----------------------------------------------------------------------------
# 1.3 Mutation
# -----------------------------------------------------------------------------

# Mutation means changing an existing object.

numbers = [10, 20, 30]

original_id = id(numbers)

numbers.append(40)

numbers                         # => [10, 20, 30, 40]

id(numbers) == original_id      # => True


# The list contains different information while retaining its identity.


# -----------------------------------------------------------------------------
# 1.4 Rebinding
# -----------------------------------------------------------------------------

# Rebinding associates an existing name with another object.

a = [1, 2, 3]

b = a

a = [10, 20, 30]

a                               # => [10, 20, 30]

b                               # => [1, 2, 3]

a is b                          # => False


# Before reassignment
#
# a ───┐
#      ├──> [1, 2, 3]
# b ───┘
#
# After reassignment
#
# a ──────> [10, 20, 30]
#
# b ──────> [1, 2, 3]


# -----------------------------------------------------------------------------
# 1.5 The difference between + and +=
# -----------------------------------------------------------------------------

a = [1, 2]

b = a

a = a + [3]

a                               # => [1, 2, 3]

b                               # => [1, 2]

a is b                          # => False


# List concatenation created a new list.
# Assignment associated a with the new list.


a = [1, 2]

b = a

a += [3]

a                               # => [1, 2, 3]

b                               # => [1, 2, 3]

a is b                          # => True


# For lists, += normally extends the existing list in place.


# -----------------------------------------------------------------------------
# 1.6 Immutable objects
# -----------------------------------------------------------------------------

# Integers, floats, strings and tuples are immutable.
#
# Their values cannot be modified in place.

a = 10

b = a

a += 5

a                               # => 15

b                               # => 10


# The integer 10 remains unchanged.
# The name a now refers to the integer 15.


text = "Python"

original = text

text = text.upper()

text                            # => 'PYTHON'

original                        # => 'Python'


# -----------------------------------------------------------------------------
# 1.7 Accidental shared state
# -----------------------------------------------------------------------------

# Chained assignment creates multiple references to one object.

morning = evening = []

morning.append("A1")

morning                         # => ['A1']

evening                         # => ['A1']

morning is evening              # => True


# Construct separate lists when independent contents are required.

morning = []

evening = []

morning.append("A1")

morning                         # => ['A1']

evening                         # => []

morning is evening              # => False


# -----------------------------------------------------------------------------
# 1.8 Deleting references
# -----------------------------------------------------------------------------

a = [1, 2, 3]

b = a

del a

b                               # => [1, 2, 3]


# Removing a name does not necessarily destroy its object.
# The list remains accessible through b.
#
# Part 8 examines reference counting, object lifetime and garbage
# collection in greater detail.


# =============================================================================
# 2. MULTIPLE ASSIGNMENT AND STARRED UNPACKING
# =============================================================================

# Part 1 introduced assigning several values simultaneously.

x, y = 10, 20

x                               # => 10

y                               # => 20


# Python evaluates the right-hand side before assigning the targets.

a = 10

b = 20

a, b = b, a

a                               # => 20

b                               # => 10


# -----------------------------------------------------------------------------
# 2.1 Unpacking iterables
# -----------------------------------------------------------------------------

a, b, c = [10, 20, 30]

a                               # => 10
b                               # => 20
c                               # => 30


first, second = ("Ada", "Grace")

first                           # => 'Ada'
second                          # => 'Grace'


x, y, z = "ABC"

x                               # => 'A'
y                               # => 'B'
z                               # => 'C'


a, b, c = range(3)

a                               # => 0
b                               # => 1
c                               # => 2


# Ordinary unpacking requires exactly the expected number of items.

# a, b = [1, 2, 3]              # ValueError

# a, b, c = [1, 2]              # ValueError

# a, b = 42                     # TypeError


# -----------------------------------------------------------------------------
# 2.2 Extended unpacking
# -----------------------------------------------------------------------------

# A starred assignment target collects the remaining items into a list.

numbers = [10, 20, 30, 40, 50]

first, *remaining = numbers

first                           # => 10

remaining                       # => [20, 30, 40, 50]


# Collect everything except the final item.

*beginning, last = numbers

beginning                       # => [10, 20, 30, 40]

last                            # => 50


# Collect items between two fixed positions.

first, *middle, last = numbers

first                           # => 10

middle                          # => [20, 30, 40]

last                            # => 50


# The starred target can receive an empty list.

first, *middle, last = [1, 2]

first                           # => 1

middle                          # => []

last                            # => 2


# The starred result is a list even when the original iterable
# is a tuple or string.

first, *remaining = (1, 2, 3)

remaining                       # => [2, 3]


first, *remaining = "Python"

first                           # => 'P'

remaining                       # => ['y', 't', 'h', 'o', 'n']


# Only one starred target is permitted at each unpacking level.

# *a, *b = [1, 2, 3]            # SyntaxError


# A starred target needs a surrounding unpacking structure.

# *items = range(5)             # SyntaxError

*items, = range(5)

items                           # => [0, 1, 2, 3, 4]


# -----------------------------------------------------------------------------
# 2.3 Ignoring unwanted values
# -----------------------------------------------------------------------------

# The underscore is conventionally used for an unwanted value.

name, _, city = ("Ada", 25, "London")

name                            # => 'Ada'

city                            # => 'London'


# _ is still an ordinary variable in this assignment.

_                               # => 25


# Ignore everything between the first and last items.

first, *_, last = [10, 20, 30, 40, 50]

first                           # => 10

last                            # => 50


# -----------------------------------------------------------------------------
# 2.4 Nested unpacking
# -----------------------------------------------------------------------------

record = ("Ada", (25, "London"))

name, (age, city) = record

name                            # => 'Ada'

age                             # => 25

city                            # => 'London'


# Unpack nested records directly inside a loop.

records = [
    ("Ada", (25, "London")),
    ("Grace", (30, "New York")),
]

for name, (age, city) in records:
    print(name, age, city)

# Ada 25 London
# Grace 30 New York


# -----------------------------------------------------------------------------
# 2.5 Unpacking inside collection literals
# -----------------------------------------------------------------------------

# A starred expression expands an iterable into individual elements.

first = [1, 2, 3]

second = [4, 5, 6]

combined = [*first, *second]

combined                        # => [1, 2, 3, 4, 5, 6]


# Additional elements can appear anywhere.

[0, *first, 99, *second]

# => [0, 1, 2, 3, 99, 4, 5, 6]


# Tuples

(*first, *second)

# => (1, 2, 3, 4, 5, 6)


# Sets

{*first, *second, 1, 2}

# => {1, 2, 3, 4, 5, 6}


# Strings supply individual characters.

[*"ABC", *"DEF"]

# => ['A', 'B', 'C', 'D', 'E', 'F']


# -----------------------------------------------------------------------------
# 2.6 Dictionary unpacking
# -----------------------------------------------------------------------------

# Two asterisks expand the key-value pairs of a mapping.

defaults = {
    "theme": "light",
    "language": "English",
}

preferences = {
    "theme": "dark",
}

settings = {
    **defaults,
    **preferences,
}

settings

# => {'theme': 'dark', 'language': 'English'}


# When keys overlap, the later value wins.

{**{"a": 1}, **{"a": 2}}

# => {'a': 2}


# -----------------------------------------------------------------------------
# 2.7 Unpacking function arguments
# -----------------------------------------------------------------------------

def add(a, b, c):
    return a + b + c


numbers = [10, 20, 30]

add(*numbers)                   # => 60


# Equivalent to add(10, 20, 30).


arguments = {
    "a": 10,
    "b": 20,
    "c": 30,
}

add(**arguments)                # => 60


# Section 22 examines how argument binding works in detail.


# =============================================================================
# 3. ADVANCED INDEXING, SLICING AND SLICE ASSIGNMENT
# =============================================================================

# Part 1 introduced basic slicing.
#
# We will now examine the full behavior of slice boundaries,
# negative steps and modifications through slices.


numbers = [10, 20, 30, 40, 50]

# Value           10    20    30    40    50
# Positive         0     1     2     3     4
# Negative        -5    -4    -3    -2    -1


numbers[1:4]                    # => [20, 30, 40]

numbers[::2]                    # => [10, 30, 50]

numbers[::-1]                   # => [50, 40, 30, 20, 10]

numbers[4:1:-1]                 # => [50, 40, 30]


# -----------------------------------------------------------------------------
# 3.1 Negative slicing steps
# -----------------------------------------------------------------------------

word = "Python"

word[::-1]                      # => 'nohtyP'

word[::-2]                      # => 'nhy'

word[5:0:-1]                    # => 'nohty'

word[5::-1]                     # => 'nohtyP'


# An omitted stopping position and an explicit -1 have different
# meanings when the step is negative.

word[5:-1:-1]                   # => ''


# The starting position is 5.
# The explicit stopping position -1 also refers to position 5.
#
# The slice therefore contains no positions.


word[5:-7:-1]                   # => 'nohtyP'


# Common boundary cases

word[100:]                      # => ''

word[:100]                      # => 'Python'

word[-100:100]                  # => 'Python'

word[4:1]                       # => ''

word[1:4:-1]                    # => ''


# word[::0]                     # ValueError


# -----------------------------------------------------------------------------
# 3.2 Replacing a slice
# -----------------------------------------------------------------------------

numbers = [10, 20, 30, 40, 50]

numbers[1:3] = [200, 300]

numbers                         # => [10, 200, 300, 40, 50]


# A regular slice assignment can change the length of the list.

numbers[1:3] = [99]

numbers                         # => [10, 99, 40, 50]


numbers[1:2] = [1, 2, 3, 4]

numbers

# => [10, 1, 2, 3, 4, 40, 50]


# -----------------------------------------------------------------------------
# 3.3 Inserting through slice assignment
# -----------------------------------------------------------------------------

numbers = [1, 4]

numbers[1:1] = [2, 3]

numbers                         # => [1, 2, 3, 4]


# Insert at the beginning.

numbers[:0] = [-1, 0]

numbers                         # => [-1, 0, 1, 2, 3, 4]


# Insert at the end.

numbers[len(numbers):] = [5, 6]

numbers                         # => [-1, 0, 1, 2, 3, 4, 5, 6]


# -----------------------------------------------------------------------------
# 3.4 Extended slice assignment
# -----------------------------------------------------------------------------

numbers = [0, 1, 2, 3, 4, 5]

numbers[::2] = [10, 20, 30]

numbers                         # => [10, 1, 20, 3, 30, 5]


numbers[1::2] = [100, 200, 300]

numbers                         # => [10, 100, 20, 200, 30, 300]


# When the step differs from 1, the replacement must contain exactly
# as many elements as the selected positions.

# numbers[::2] = [99]          # ValueError


# Negative step assignment

numbers = [1, 2, 3]

numbers[::-1] = [10, 20, 30]

numbers                         # => [30, 20, 10]


# -----------------------------------------------------------------------------
# 3.5 Deleting slices
# -----------------------------------------------------------------------------

numbers = [10, 20, 30, 40, 50]

del numbers[1:4]

numbers                         # => [10, 50]


numbers = [0, 1, 2, 3, 4, 5]

del numbers[::2]

numbers                         # => [1, 3, 5]


# Empty slice assignment can also remove elements.

numbers = [10, 20, 30, 40]

numbers[1:3] = []

numbers                         # => [10, 40]


# Remove everything.

numbers[:] = []

numbers                         # => []


# -----------------------------------------------------------------------------
# 3.6 Replacing contents while preserving identity
# -----------------------------------------------------------------------------

seats = ["A1", "A2"]

screen = seats

seats[:] = ["B1", "B2", "B3"]

screen                          # => ['B1', 'B2', 'B3']

screen is seats                 # => True


# Replacing the contents of the list keeps existing references useful.

seats = ["C1", "C2"]

screen                          # => ['B1', 'B2', 'B3']

screen is seats                 # => False


# =============================================================================
# 4. LIST OPERATIONS AND ALL 11 PUBLIC METHODS
# =============================================================================

# Lists are ordered, mutable collections that allow duplicate elements.
#
# Their eleven public methods are
#
# append
# extend
# insert
# remove
# pop
# clear
# index
# count
# reverse
# sort
# copy


# -----------------------------------------------------------------------------
# 4.1 append(object)
# -----------------------------------------------------------------------------

items = [1, 2]

items.append(3)

items                           # => [1, 2, 3]


# append() adds one object.

items.append([4, 5])

items                           # => [1, 2, 3, [4, 5]]


# The return value is None.

result = items.append(6)

result is None                  # => True


# -----------------------------------------------------------------------------
# 4.2 extend(iterable)
# -----------------------------------------------------------------------------

items = [1, 2]

items.extend([3, 4])

items                           # => [1, 2, 3, 4]


items.extend((5, 6))

items                           # => [1, 2, 3, 4, 5, 6]


letters = ["A"]

letters.extend("BC")

letters                         # => ['A', 'B', 'C']


# extend() accepts any suitable iterable.
# List concatenation with + requires another list.

# [1, 2] + (3, 4)              # TypeError


# -----------------------------------------------------------------------------
# 4.3 insert(index, object)
# -----------------------------------------------------------------------------

items = ["A", "C"]

items.insert(1, "B")

items                           # => ['A', 'B', 'C']


items.insert(0, "Start")

items                           # => ['Start', 'A', 'B', 'C']


# An index beyond the end inserts at the end.

items.insert(100, "End")

items                           # => ['Start', 'A', 'B', 'C', 'End']


# A very negative index inserts at the beginning.

items.insert(-100, "First")

items[0]                        # => 'First'


# -----------------------------------------------------------------------------
# 4.4 remove(value)
# -----------------------------------------------------------------------------

items = [10, 20, 20, 30]

items.remove(20)

items                           # => [10, 20, 30]


# remove() deletes the first equal value.

# items.remove(99)              # ValueError


# Safe conditional removal

if 99 in items:
    items.remove(99)


# -----------------------------------------------------------------------------
# 4.5 pop(index=-1)
# -----------------------------------------------------------------------------

items = ["A", "B", "C"]

items.pop()                     # => 'C'

items                           # => ['A', 'B']


items.pop(0)                    # => 'A'

items                           # => ['B']


# pop() removes and returns the selected item.

# [].pop()                      # IndexError


# -----------------------------------------------------------------------------
# 4.6 clear()
# -----------------------------------------------------------------------------

items = [1, 2, 3]

reference = items

items.clear()

items                           # => []

reference                       # => []


# clear() preserves list identity.


# -----------------------------------------------------------------------------
# 4.7 index(value, start, stop)
# -----------------------------------------------------------------------------

items = ["A", "B", "C", "B"]

items.index("B")                # => 1

items.index("B", 2)             # => 3

items.index("B", 0, 2)          # => 1


# index() returns the first matching position within the search bounds.

# items.index("Z")              # ValueError


# -----------------------------------------------------------------------------
# 4.8 count(value)
# -----------------------------------------------------------------------------

items = ["A", "B", "A", "C", "A"]

items.count("A")                # => 3

items.count("Z")                # => 0


# Counting uses equality.

[True, 1, 1.0].count(1)         # => 3


# -----------------------------------------------------------------------------
# 4.9 reverse()
# -----------------------------------------------------------------------------

numbers = [1, 2, 3]

result = numbers.reverse()

numbers                         # => [3, 2, 1]

result is None                  # => True


# Create a reversed copy using slicing.

numbers = [1, 2, 3]

backward = numbers[::-1]

numbers                         # => [1, 2, 3]

backward                        # => [3, 2, 1]


# -----------------------------------------------------------------------------
# 4.10 sort(*, key=None, reverse=False)
# -----------------------------------------------------------------------------

numbers = [3, 1, 4, 2]

numbers.sort()

numbers                         # => [1, 2, 3, 4]


numbers.sort(reverse=True)

numbers                         # => [4, 3, 2, 1]


words = ["elephant", "cat", "apple"]

words.sort(key=len)

words                           # => ['cat', 'apple', 'elephant']


# sort() modifies the existing list and returns None.

numbers = [3, 1, 2]

result = numbers.sort()

result is None                  # => True

numbers                         # => [1, 2, 3]


# sorted() creates a new list.

original = [3, 1, 2]

ordered = sorted(original)

original                        # => [3, 1, 2]

ordered                         # => [1, 2, 3]


# -----------------------------------------------------------------------------
# 4.11 copy()
# -----------------------------------------------------------------------------

original = [1, 2, 3]

duplicate = original.copy()

original == duplicate           # => True

original is duplicate           # => False


duplicate.append(4)

original                        # => [1, 2, 3]

duplicate                       # => [1, 2, 3, 4]


# copy() creates a shallow copy.
# Section 11 examines the consequences for nested collections.


# =============================================================================
# 5. TUPLES, RANGES AND SLICE OBJECTS
# =============================================================================

# -----------------------------------------------------------------------------
# 5.1 Tuple construction
# -----------------------------------------------------------------------------

tuple()                         # => ()

tuple([1, 2, 3])                # => (1, 2, 3)

tuple("ABC")                    # => ('A', 'B', 'C')

tuple(range(4))                 # => (0, 1, 2, 3)

tuple({"a": 1, "b": 2})         # => ('a', 'b')


# A single-item tuple requires a comma.

(42)                            # => 42

(42,)                           # => (42,)


# -----------------------------------------------------------------------------
# 5.2 Tuple operations
# -----------------------------------------------------------------------------

values = (10, 20, 30)

values[0]                       # => 10

values[-1]                      # => 30

values[:2]                      # => (10, 20)

values[::-1]                    # => (30, 20, 10)

values + (40, 50)               # => (10, 20, 30, 40, 50)

values * 2                      # => (10, 20, 30, 10, 20, 30)


# Tuples support two public methods.

values = (1, 2, 2, 3, 2)

values.count(2)                 # => 3

values.index(2)                 # => 1

values.index(2, 2)              # => 2

# values.index(99)              # ValueError


# -----------------------------------------------------------------------------
# 5.3 Tuple immutability
# -----------------------------------------------------------------------------

# A tuple prevents reassignment of the references stored inside it.

coordinates = (10, 20)

# coordinates[0] = 99           # TypeError


# A tuple can contain mutable objects.

data = ([1, 2], [3, 4])

data[0].append(99)

data                            # => ([1, 2, 99], [3, 4])


# The tuple still contains references to the same two lists.
# One of those lists has changed its contents.


# -----------------------------------------------------------------------------
# 5.4 Range objects
# -----------------------------------------------------------------------------

# range() represents an arithmetic sequence of integers.

numbers = range(2, 12, 2)

list(numbers)

# => [2, 4, 6, 8, 10]


numbers.start                   # => 2

numbers.stop                    # => 12

numbers.step                    # => 2


len(numbers)                    # => 5

numbers[0]                      # => 2

numbers[-1]                     # => 10

6 in numbers                    # => True

7 in numbers                    # => False


# Range methods

numbers.count(6)                # => 1

numbers.count(7)                # => 0

numbers.index(6)                # => 2

# numbers.index(7)              # ValueError


# -----------------------------------------------------------------------------
# 5.5 Range slicing
# -----------------------------------------------------------------------------

numbers = range(0, 20, 2)

numbers[2:5]

# => range(4, 10, 2)


list(numbers[2:5])

# => [4, 6, 8]


list(numbers[::-1])

# => [18, 16, 14, 12, 10, 8, 6, 4, 2, 0]


# Slicing a range produces another range.


# -----------------------------------------------------------------------------
# 5.6 Range equality
# -----------------------------------------------------------------------------

# Ranges compare according to the sequences they represent.

range(0, 5, 2) == range(0, 6, 2)

# => True


list(range(0, 5, 2))            # => [0, 2, 4]

list(range(0, 6, 2))            # => [0, 2, 4]


# All empty ranges represent the same sequence.

range(0) == range(10, 0)

# => True


# A range stores the information necessary to generate its values.
# It can represent an enormous sequence without constructing a list
# containing every individual integer.

large_range = range(1_000_000_000)

large_range[500_000_000]         # => 500000000


# -----------------------------------------------------------------------------
# 5.7 Slice objects
# -----------------------------------------------------------------------------

# A slice can be constructed explicitly and stored for reuse.

numbers = [10, 20, 30, 40, 50]

selection = slice(1, 4)

numbers[selection]              # => [20, 30, 40]


selection.start                 # => 1

selection.stop                  # => 4

selection.step                  # => None


# A reusable slice for every second item.

every_other = slice(None, None, 2)

numbers[every_other]            # => [10, 30, 50]

"Python"[every_other]           # => 'Pto'


# -----------------------------------------------------------------------------
# 5.8 slice.indices(length)
# -----------------------------------------------------------------------------

# indices() resolves omitted and negative slice boundaries for
# a sequence of a given length.

selection = slice(None, None, -1)

selection.indices(5)            # => (4, -1, -1)


# The resulting values can be passed to range().

list(range(*selection.indices(5)))

# => [4, 3, 2, 1, 0]


# The normalized stop of -1 is a boundary for range().
# Reusing it directly inside another slice can produce a different
# result because explicit negative slice bounds are interpreted again.


# =============================================================================
# 6. DICTIONARIES AND ALL 11 PUBLIC METHODS
# =============================================================================

# Dictionaries associate unique, hashable keys with values.
#
# Values may contain any Python objects.

customer = {
    "name": "Ada",
    "age": 25,
    "active": True,
}


# -----------------------------------------------------------------------------
# 6.1 Creating dictionaries
# -----------------------------------------------------------------------------

dict()

# => {}


dict(name="Ada", age=25)

# => {'name': 'Ada', 'age': 25}


dict([("a", 1), ("b", 2)])

# => {'a': 1, 'b': 2}


names = ["Ada", "Grace"]

scores = [90, 95]

dict(zip(names, scores, strict=True))

# => {'Ada': 90, 'Grace': 95}


# -----------------------------------------------------------------------------
# 6.2 get(key, default=None)
# -----------------------------------------------------------------------------

customer.get("name")            # => 'Ada'

customer.get("email")           # => None

customer.get("email", "Unknown")

# => 'Unknown'


# get() leaves a dictionary unchanged when a key is absent.

"email" in customer             # => False


# -----------------------------------------------------------------------------
# 6.3 keys()
# -----------------------------------------------------------------------------

list(customer.keys())

# => ['name', 'age', 'active']


# -----------------------------------------------------------------------------
# 6.4 values()
# -----------------------------------------------------------------------------

list(customer.values())

# => ['Ada', 25, True]


# -----------------------------------------------------------------------------
# 6.5 items()
# -----------------------------------------------------------------------------

list(customer.items())

# => [('name', 'Ada'), ('age', 25), ('active', True)]


# -----------------------------------------------------------------------------
# 6.6 update()
# -----------------------------------------------------------------------------

customer.update({
    "age": 26,
    "city": "London",
})

customer

# => {'name': 'Ada', 'age': 26, 'active': True, 'city': 'London'}


# Keyword arguments are also supported.

customer.update(active=False)

customer["active"]              # => False


# update() accepts an iterable of key-value pairs.

customer.update([("age", 27)])

customer["age"]                 # => 27


# -----------------------------------------------------------------------------
# 6.7 setdefault(key, default=None)
# -----------------------------------------------------------------------------

# setdefault() retrieves an existing value or inserts the default
# when the key is missing.

record = {}

record.setdefault("count", 0)

# => 0

record                          # => {'count': 0}


record.setdefault("count", 100)

# => 0


# The existing value remains unchanged.


# Grouping records

groups = {}

groups.setdefault("fruit", []).append("apple")

groups.setdefault("fruit", []).append("banana")

groups.setdefault("vegetable", []).append("carrot")

groups

# => {'fruit': ['apple', 'banana'], 'vegetable': ['carrot']}


# -----------------------------------------------------------------------------
# 6.8 pop(key, default)
# -----------------------------------------------------------------------------

customer = {"name": "Ada", "age": 25}

age = customer.pop("age")

age                             # => 25

customer                        # => {'name': 'Ada'}


customer.pop("email", None)     # => None

# customer.pop("email")         # KeyError


# -----------------------------------------------------------------------------
# 6.9 popitem()
# -----------------------------------------------------------------------------

# popitem() removes and returns the most recently inserted pair.

data = {"a": 1, "b": 2, "c": 3}

data.popitem()                  # => ('c', 3)

data.popitem()                  # => ('b', 2)

data                            # => {'a': 1}


# {}.popitem()                  # KeyError


# -----------------------------------------------------------------------------
# 6.10 clear()
# -----------------------------------------------------------------------------

data = {"a": 1, "b": 2}

data.clear()

data                            # => {}


# -----------------------------------------------------------------------------
# 6.11 copy()
# -----------------------------------------------------------------------------

original = {"name": "Ada", "age": 25}

duplicate = original.copy()

duplicate["age"] = 30

original["age"]                 # => 25

duplicate["age"]                # => 30


# Like list.copy(), dictionary copying is shallow.


# -----------------------------------------------------------------------------
# 6.12 fromkeys(iterable, value=None)
# -----------------------------------------------------------------------------

dict.fromkeys(["a", "b", "c"])

# => {'a': None, 'b': None, 'c': None}


dict.fromkeys("ABC", 0)

# => {'A': 0, 'B': 0, 'C': 0}


# Duplicate keys appear once.

dict.fromkeys("ABAC", 0)

# => {'A': 0, 'B': 0, 'C': 0}


# Be careful when using a mutable default value.

groups = dict.fromkeys(["A", "B"], [])

groups["A"].append(100)

groups

# => {'A': [100], 'B': [100]}


# Both keys refer to the same list.

groups["A"] is groups["B"]     # => True


# Construct a separate list for each key.

groups = {key: [] for key in ["A", "B"]}

groups["A"].append(100)

groups

# => {'A': [100], 'B': []}


# =============================================================================
# 7. DICTIONARY MERGING, VIEWS AND READ-ONLY PROXIES
# =============================================================================

# -----------------------------------------------------------------------------
# 7.1 Merging dictionaries
# -----------------------------------------------------------------------------

defaults = {
    "theme": "light",
    "volume": 50,
}

preferences = {
    "theme": "dark",
    "language": "English",
}


settings = defaults | preferences

settings

# => {'theme': 'dark', 'volume': 50, 'language': 'English'}


# The right-hand dictionary supplies the final value for shared keys.


# The original dictionaries remain unchanged.

defaults

# => {'theme': 'light', 'volume': 50}


# Update the existing dictionary in place.

defaults |= preferences

defaults

# => {'theme': 'dark', 'volume': 50, 'language': 'English'}


# Equivalent merging using dictionary unpacking.

settings = {**defaults, **preferences}


# -----------------------------------------------------------------------------
# 7.2 Dynamic dictionary views
# -----------------------------------------------------------------------------

data = {"a": 1, "b": 2}

keys = data.keys()

values = data.values()

items = data.items()


list(keys)                      # => ['a', 'b']

list(values)                    # => [1, 2]


# Update the original dictionary.

data["c"] = 3

data["a"] = 100


# The existing views reflect the changes.

list(keys)                      # => ['a', 'b', 'c']

list(values)                    # => [100, 2, 3]

list(items)

# => [('a', 100), ('b', 2), ('c', 3)]


# -----------------------------------------------------------------------------
# 7.3 Creating snapshots
# -----------------------------------------------------------------------------

data = {"A1": "Ada", "A2": "Grace"}

live_keys = data.keys()

snapshot = list(data)

data["A3"] = "Alan"


list(live_keys)                 # => ['A1', 'A2', 'A3']

snapshot                        # => ['A1', 'A2']


# A list snapshot preserves the keys that existed when it was created.


# -----------------------------------------------------------------------------
# 7.4 Set-like dictionary views
# -----------------------------------------------------------------------------

first = {"a": 1, "b": 2}

second = {"b": 2, "c": 3}


first.keys() & second.keys()

# => {'b'}


first.keys() | second.keys()

# => {'a', 'b', 'c'}


first.keys() - second.keys()

# => {'a'}


first.items() & second.items()

# => {('b', 2)}


# An items view supports set-like operations when the relevant
# key-value pairs are hashable.


# Values views do not implement content-based equality.

first.values() == first.values()

# => False


list(first.values()) == list(first.values())

# => True


# -----------------------------------------------------------------------------
# 7.5 Read-only mapping proxies
# -----------------------------------------------------------------------------

from types import MappingProxyType

settings = {"theme": "light"}

readonly = MappingProxyType(settings)

readonly["theme"]               # => 'light'


# readonly["theme"] = "dark"    # TypeError


# The original dictionary can still be modified.

settings["theme"] = "dark"

readonly["theme"]               # => 'dark'


# Dictionary views also expose a read-only proxy through .mapping.

proxy = settings.keys().mapping

proxy["theme"]                  # => 'dark'


# A mapping proxy prevents assignment through the proxy.
# Mutable values stored inside the mapping can still change.

data = {"customers": ["Ada"]}

readonly = MappingProxyType(data)

readonly["customers"].append("Grace")

data

# => {'customers': ['Ada', 'Grace']}


# =============================================================================
# 8. HASHING AND HASHABLE OBJECTS
# =============================================================================

# Dictionaries and sets use hashes to help locate their keys
# and elements efficiently.
#
# A hash is an integer associated with an object through its
# hashing behavior.


# -----------------------------------------------------------------------------
# 8.1 hash()
# -----------------------------------------------------------------------------

hash(42)                        # => 42

hash(100)                       # => 100


# Hash values for strings may differ between Python processes.

hash("Python")


# A hashable object's hash must remain stable during its lifetime.
#
# Equal hashable objects must have equal hashes.
#
# Two different objects can have the same hash.


# -----------------------------------------------------------------------------
# 8.2 Hashable objects
# -----------------------------------------------------------------------------

hash(10)

hash(3.14)

hash("Python")

hash((1, 2, 3))

hash(frozenset({1, 2, 3}))


# These values can serve as dictionary keys.


# -----------------------------------------------------------------------------
# 8.3 Unhashable objects
# -----------------------------------------------------------------------------

# hash([1, 2, 3])              # TypeError

# hash({"a": 1})               # TypeError

# hash({1, 2, 3})              # TypeError


# A tuple is hashable only when all its elements are hashable.

hash((1, 2, 3))

# hash((1, [2, 3]))            # TypeError


# -----------------------------------------------------------------------------
# 8.4 Equal numeric keys
# -----------------------------------------------------------------------------

1 == True                       # => True

1 == 1.0                        # => True

hash(1) == hash(True)           # => True

hash(1) == hash(1.0)            # => True


data = {
    1: "integer",
    True: "boolean",
    1.0: "float",
}

len(data)                       # => 1

data[1]                         # => 'float'

data[True]                      # => 'float'


# All three values refer to the same dictionary entry.


# -----------------------------------------------------------------------------
# 8.5 Composite keys
# -----------------------------------------------------------------------------

# The same seat number can exist in several performances.
#
# A tuple containing the performance ID and seat label uniquely
# identifies a reservation.

reservations = {}

reservations[(101, "A1")] = "Ada"

reservations[(102, "A1")] = "Grace"


reservations[(101, "A1")]       # => 'Ada'

reservations[(102, "A1")]       # => 'Grace'


# =============================================================================
# 9. SETS AND FROZEN SETS
# =============================================================================

# A set stores unique, hashable elements.
#
# Sets support mathematical operations that are particularly useful
# when comparing groups of values.


a = {1, 2, 3, 4}

b = {3, 4, 5, 6}


# -----------------------------------------------------------------------------
# 9.1 Union
# -----------------------------------------------------------------------------

# All elements appearing in either set.

a | b

# => {1, 2, 3, 4, 5, 6}


a.union(b)

# => {1, 2, 3, 4, 5, 6}


# -----------------------------------------------------------------------------
# 9.2 Intersection
# -----------------------------------------------------------------------------

# Elements shared by both sets.

a & b                           # => {3, 4}

a.intersection(b)               # => {3, 4}


# -----------------------------------------------------------------------------
# 9.3 Difference
# -----------------------------------------------------------------------------

# Elements present in the first set and absent from the second.

a - b                           # => {1, 2}

b - a                           # => {5, 6}

a.difference(b)                 # => {1, 2}


# -----------------------------------------------------------------------------
# 9.4 Symmetric difference
# -----------------------------------------------------------------------------

# Elements belonging to exactly one of the sets.

a ^ b                           # => {1, 2, 5, 6}

a.symmetric_difference(b)       # => {1, 2, 5, 6}


# -----------------------------------------------------------------------------
# 9.5 Subsets and supersets
# -----------------------------------------------------------------------------

small = {1, 2}

large = {1, 2, 3, 4}

small <= large                  # => True

small < large                   # => True

large >= small                  # => True

large > small                   # => True


small.issubset(large)           # => True

large.issuperset(small)         # => True


# A proper subset must contain fewer elements.

small < small                   # => False

small <= small                  # => True


# Two sets can be incomparable.

{1, 2} < {2, 3}                # => False

{1, 2} > {2, 3}                # => False


# -----------------------------------------------------------------------------
# 9.6 Disjoint sets
# -----------------------------------------------------------------------------

# Two sets are disjoint when they share no elements.

{1, 2}.isdisjoint({3, 4})       # => True

{1, 2}.isdisjoint({2, 3})       # => False


# -----------------------------------------------------------------------------
# 9.7 Method syntax and operator syntax
# -----------------------------------------------------------------------------

a = {1, 2, 3}


# Set methods generally accept other iterables.

a.union([3, 4, 5])              # => {1, 2, 3, 4, 5}

a.intersection([2, 3])          # => {2, 3}


# The corresponding operators expect compatible set-like operands.

# a | [3, 4, 5]                # TypeError


# -----------------------------------------------------------------------------
# 9.8 Adding and updating elements
# -----------------------------------------------------------------------------

items = {1, 2}

items.add(3)

items                           # => {1, 2, 3}


items.add(3)

items                           # => {1, 2, 3}


items.update([4, 5, 6])

items                           # => {1, 2, 3, 4, 5, 6}


# update() accepts multiple iterables.

items.update([7, 8], (9, 10))

len(items)                      # => 10


# -----------------------------------------------------------------------------
# 9.9 Removing elements
# -----------------------------------------------------------------------------

items = {1, 2, 3}

items.remove(2)

items                           # => {1, 3}


# remove() raises KeyError for a missing element.

# items.remove(100)             # KeyError


# discard() permits a missing element.

items.discard(100)

items                           # => {1, 3}


# pop() removes an arbitrary element.

items = {10, 20, 30}

removed = items.pop()

removed in {10, 20, 30}         # => True

len(items)                      # => 2


# A set provides no guarantee about which element pop() chooses.


items.clear()

items                           # => set()


# -----------------------------------------------------------------------------
# 9.10 In-place mathematical operations
# -----------------------------------------------------------------------------

a = {1, 2, 3}

a.intersection_update({2, 3, 4})

a                               # => {2, 3}


a = {1, 2, 3}

a.difference_update({2, 3})

a                               # => {1}


a = {1, 2, 3}

a.symmetric_difference_update({3, 4})

a                               # => {1, 2, 4}


# Equivalent augmented assignment operators

a = {1, 2}

a |= {2, 3}

a                               # => {1, 2, 3}

a &= {2, 3}

a                               # => {2, 3}

a -= {2}

a                               # => {3}

a ^= {3, 4}

a                               # => {4}


# -----------------------------------------------------------------------------
# 9.11 Copying sets
# -----------------------------------------------------------------------------

original = {1, 2, 3}

duplicate = original.copy()

original == duplicate           # => True

original is duplicate           # => False


# -----------------------------------------------------------------------------
# 9.12 Frozen sets
# -----------------------------------------------------------------------------

# A frozenset is an immutable set.

a = frozenset({1, 2, 3})

b = frozenset({3, 4})


# Its eight public methods

a.copy()

a.union(b)                      # => frozenset({1, 2, 3, 4})

a.intersection(b)               # => frozenset({3})

a.difference(b)                 # => frozenset({1, 2})

a.symmetric_difference(b)       # => frozenset({1, 2, 4})

a.issubset(b)                   # => False

a.issuperset(b)                 # => False

a.isdisjoint(b)                 # => False


# Frozen sets have no methods for changing their contents.

# a.add(4)                      # AttributeError


# A frozenset can serve as a dictionary key.

routes = {
    frozenset({"London", "Paris"}): 350,
}

routes[frozenset({"Paris", "London"})]

# => 350


# =============================================================================
# 10. NESTED COLLECTIONS AND MATRICES
# =============================================================================

# A collection can contain other collections.
#
# This allows Python to represent tables, hierarchical records,
# seating charts and other structured information.


# -----------------------------------------------------------------------------
# 10.1 Matrices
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


# Update one cell.

matrix[1][2] = 60

matrix[1]                       # => [4, 5, 60]


# Count rows.

len(matrix)                     # => 3


# Count columns in a nonempty rectangular matrix.

len(matrix[0])                  # => 3


# Extract the second column.

[row[1] for row in matrix]

# => [2, 5, 8]


# Extract the main diagonal.

[row[index] for index, row in enumerate(matrix)]

# => [1, 5, 9]


# -----------------------------------------------------------------------------
# 10.2 Transposing a matrix
# -----------------------------------------------------------------------------

# Transposition converts rows into columns.

matrix = [
    [1, 2, 3],
    [4, 5, 6],
]


list(zip(*matrix))

# => [(1, 4), (2, 5), (3, 6)]


def transpose(rows):
    return [
        list(column)
        for column in zip(*rows, strict=True)
    ]


transpose(matrix)

# => [[1, 4], [2, 5], [3, 6]]


transpose([])                   # => []

transpose([[], []])             # => []


# Uneven rows are rejected.

# transpose([[1, 2], [3]])      # ValueError


# -----------------------------------------------------------------------------
# 10.3 Nested dictionaries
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


# The intermediate value must support get().
# An existing key whose value is None requires an additional check.


# -----------------------------------------------------------------------------
# 10.4 Indexing records by a related value
# -----------------------------------------------------------------------------

bookings = [
    {
        "name": "Ada",
        "seats": ["A1", "A2"],
        "cents": 2500,
    },
    {
        "name": "Grace",
        "seats": ["B1"],
        "cents": 750,
    },
]


def index_occupants(bookings):
    occupants = {}

    for booking in bookings:
        for seat in booking["seats"]:
            if seat in occupants:
                return None

            occupants[seat] = booking["name"]

    return occupants


occupants = index_occupants(bookings)

occupants

# => {'A1': 'Ada', 'A2': 'Ada', 'B1': 'Grace'}


occupants["A2"]                 # => 'Ada'


# There are two bookings and three occupied seats.

len(bookings)                   # => 2

len(occupants)                  # => 3


# Calculate revenue once per booking.

sum(booking["cents"] for booking in bookings)

# => 3250


# =============================================================================
# 11. ALIASING, SHALLOW COPYING AND DEEP COPYING
# =============================================================================

# Suppose an employee previews a change to a reservation before
# confirming it.

booking = {
    "customer": "Ada",
    "seats": ["A1", "A2"],
}

preview = booking.copy()

preview["customer"] = "Grace"

preview["seats"][0] = "B3"


booking

# => {'customer': 'Ada', 'seats': ['B3', 'A2']}


preview

# => {'customer': 'Grace', 'seats': ['B3', 'A2']}


# The dictionaries are independent.

booking is preview

# => False


# Their nested seat lists are shared.

booking["seats"] is preview["seats"]

# => True


# booking ──> dictionary 1 ──> "Ada"
#                  |
#                  +──────────> ["B3", "A2"]
#                                      ^
# preview ──> dictionary 2 ────────────+
#                  |
#                  +──────────> "Grace"


# -----------------------------------------------------------------------------
# 11.1 Shallow copying
# -----------------------------------------------------------------------------

# A shallow copy constructs a new outer collection.
# The elements inside it initially refer to the original objects.

original = [[1, 2], [3, 4]]

duplicate = original.copy()

original is duplicate           # => False

original[0] is duplicate[0]     # => True


duplicate[0].append(99)

original

# => [[1, 2, 99], [3, 4]]


# Several common ways to create a shallow list copy

import copy

a = original.copy()

b = original[:]

c = list(original)

d = copy.copy(original)


# -----------------------------------------------------------------------------
# 11.2 Deep copying
# -----------------------------------------------------------------------------

# deepcopy() recursively copies nested objects where appropriate.

original = [[1, 2], [3, 4]]

duplicate = copy.deepcopy(original)

duplicate[0].append(99)

original

# => [[1, 2], [3, 4]]


duplicate

# => [[1, 2, 99], [3, 4]]


original[0] is duplicate[0]

# => False


# -----------------------------------------------------------------------------
# 11.3 Copying only the part that changes
# -----------------------------------------------------------------------------

booking = {
    "customer": "Ada",
    "seats": ["A1", "A2"],
}

preview = booking.copy()

preview["seats"] = booking["seats"].copy()

preview["seats"][0] = "B3"

booking["seats"]                # => ['A1', 'A2']

preview["seats"]                # => ['B3', 'A2']


# This is useful when you know exactly which nested data needs
# to change.


# -----------------------------------------------------------------------------
# 11.4 The repeated-row trap
# -----------------------------------------------------------------------------

matrix = [[0] * 3] * 3

matrix

# => [[0, 0, 0], [0, 0, 0], [0, 0, 0]]


matrix[0][1] = 9

matrix

# => [[0, 9, 0], [0, 9, 0], [0, 9, 0]]


# All three positions contain references to the same inner list.

matrix[0] is matrix[1]          # => True


# Construct each row independently.

matrix = [[0] * 3 for _ in range(3)]

matrix[0][1] = 9

matrix

# => [[0, 9, 0], [0, 0, 0], [0, 0, 0]]


matrix[0] is matrix[1]          # => False


# -----------------------------------------------------------------------------
# 11.5 Mutation before an exception
# -----------------------------------------------------------------------------

# This example combines tuple immutability with list mutation.

pair = (["A1"], "evening")

try:
    pair[0] += ["A2"]
except TypeError:
    pass


pair

# => (['A1', 'A2'], 'evening')


# The operation raised TypeError, yet the inner list changed.
#
# Python performed these operations in sequence.
#
# 1. Retrieve the list stored in pair[0].
# 2. Extend that list with ["A2"].
# 3. Attempt to assign the result back into pair[0].
# 4. The tuple rejects the assignment.
#
# The list mutation had already completed.


# An explicit list method avoids the attempted tuple assignment.

pair[0].append("A3")

pair

# => (['A1', 'A2', 'A3'], 'evening')


# -----------------------------------------------------------------------------
# 11.6 Self-referential collections
# -----------------------------------------------------------------------------

a = []

a.append(a)

a                               # => [[...]]

a[0] is a                       # => True


# A shallow copy retains the reference to the original.

shallow = a.copy()

shallow[0] is a                 # => True

shallow[0] is shallow           # => False


# deepcopy() tracks objects it has already copied.

deep = copy.deepcopy(a)

deep is a                       # => False

deep[0] is deep                 # => True


# =============================================================================
# 12. ADVANCED LOOPS, ASSIGNMENT EXPRESSIONS AND ITERATORS
# =============================================================================

# -----------------------------------------------------------------------------
# 12.1 for-else
# -----------------------------------------------------------------------------

# A loop's else block executes when the loop completes normally,
# including when the iterable contains no items.
#
# A break exits the loop without executing its else block.

numbers = [1, 3, 5, 7]

for number in numbers:
    if number % 2 == 0:
        print("Found an even number")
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


# -----------------------------------------------------------------------------
# 12.2 Searching for an available seat
# -----------------------------------------------------------------------------

seats = ["A1", "A2", "A3"]

occupied = {"A1", "A2"}

for seat in seats:
    if seat in occupied:
        continue

    print("Available", seat)
    break
else:
    print("All seats occupied")

# Available A3


# -----------------------------------------------------------------------------
# 12.3 while-else
# -----------------------------------------------------------------------------

remaining = 3

while remaining > 0:
    remaining -= 1
else:
    print("Countdown complete")

# Countdown complete


# -----------------------------------------------------------------------------
# 12.4 Checking primality
# -----------------------------------------------------------------------------

def is_prime(number):
    if number < 2:
        return False

    divisor = 2

    while divisor * divisor <= number:
        if number % divisor == 0:
            break

        divisor += 1
    else:
        return True

    return False


is_prime(2)                     # => True

is_prime(17)                    # => True

is_prime(25)                    # => False

is_prime(1)                     # => False


# -----------------------------------------------------------------------------
# 12.5 Assignment expressions
# -----------------------------------------------------------------------------

# The assignment expression operator := is commonly called
# the walrus operator.
#
# It assigns a value and produces that value as an expression.

text = "Python"

if (length := len(text)) > 3:
    print(length)

# 6


# Equivalent ordinary assignment

length = len(text)

if length > 3:
    print(length)


# Parentheses control what gets assigned.

if length := len(text) > 3:
    print(length)

# True


# The comparison executes first in this version.
# The name length receives the Boolean result.


# -----------------------------------------------------------------------------
# 12.6 Iterables and iterators
# -----------------------------------------------------------------------------

# An iterable can supply items.
#
# An iterator remembers its current position and supplies successive
# items when requested.

numbers = [10, 20, 30]

iterator = iter(numbers)


next(iterator)                  # => 10

next(iterator)                  # => 20

next(iterator)                  # => 30


# next(iterator)                # StopIteration


# Supply a default when the iterator is exhausted.

next(iterator, None)            # => None

next(iterator, "Finished")      # => 'Finished'


# A list can be iterated repeatedly.

list(numbers)                   # => [10, 20, 30]

list(numbers)                   # => [10, 20, 30]


# An iterator retains its current position.

iterator = iter(numbers)

next(iterator)                  # => 10

list(iterator)                  # => [20, 30]

list(iterator)                  # => []


iter(iterator) is iterator      # => True


# -----------------------------------------------------------------------------
# 12.7 Generator expressions and exhaustion
# -----------------------------------------------------------------------------

# A generator expression produces values as they are requested.

squares = (number ** 2 for number in range(5))

sum(squares)                    # => 30


# The generator has been consumed.

list(squares)                   # => []


# max(squares)                  # ValueError


# Keep the computed values in a list when multiple passes are needed.

squares = [number ** 2 for number in range(5)]

sum(squares)                    # => 30

max(squares)                    # => 16


# A generator can observe changes made after its creation.

numbers = [1, 2, 3]

doubles = (number * 2 for number in numbers)

numbers.append(4)

list(doubles)                   # => [2, 4, 6, 8]


# The expression is evaluated when each value is requested.

factor = 2

scaled = (number * factor for number in range(1, 5))

next(scaled)                    # => 2

factor = 10

list(scaled)                    # => [20, 30, 40]


# Part 5 explores lazy evaluation and generators comprehensively.


# -----------------------------------------------------------------------------
# 12.8 Partial consumption
# -----------------------------------------------------------------------------

labels = iter(["", "A2", "A3"])

any(labels)                     # => True

list(labels)                    # => ['A3']


# any() stopped as soon as it found a truthy item.


# -----------------------------------------------------------------------------
# 12.9 Strict zip
# -----------------------------------------------------------------------------

names = ["Ada", "Grace", "Alan"]

scores = [90, 95]


list(zip(names, scores))

# => [('Ada', 90), ('Grace', 95)]


# Alan disappears from the output because the second iterable ends.


pairs = zip(names, scores, strict=True)

next(pairs)                     # => ('Ada', 90)

next(pairs)                     # => ('Grace', 95)

# next(pairs)                   # ValueError


# The error appears when Python attempts to retrieve the unmatched
# third pair.


# Collect everything before publishing the result when incomplete
# data must be rejected.

published = []

try:
    ready = list(zip(names, scores, strict=True))
except ValueError:
    message = "Missing a name or score"
else:
    published.extend(ready)


published                       # => []


# -----------------------------------------------------------------------------
# 12.10 Sharing one iterator between zip arguments
# -----------------------------------------------------------------------------

iterator = iter([1, 2, 3, 4])

next(zip(iterator, iterator))

# => (1, 2)


list(iterator)                  # => [3, 4]


# Each argument advances the same iterator.


iterator = iter([1, 2, 3])

list(zip(iterator, iterator))

# => [(1, 2)]


list(iterator)                  # => []


# The unpaired final item was consumed while Python attempted
# to construct another pair.


# -----------------------------------------------------------------------------
# 12.11 reversed()
# -----------------------------------------------------------------------------

list(reversed([1, 2, 3]))

# => [3, 2, 1]


list(reversed("ABC"))

# => ['C', 'B', 'A']


"".join(reversed("Python"))

# => 'nohtyP'


# reversed() produces a reverse iterator.

numbers = [1, 2, 3]

backward = reversed(numbers)

next(backward)                  # => 3

list(backward)                  # => [2, 1]

list(backward)                  # => []


# -----------------------------------------------------------------------------
# 12.12 Changing collections during iteration
# -----------------------------------------------------------------------------

numbers = [2, 4, 6, 8]

for number in numbers:
    numbers.remove(number)

numbers                         # => [4, 8]


# Removing an item shifts later items toward the beginning.
# The iterator continues advancing its position.
# Some values are consequently skipped.


# Iterate over a copy when necessary.

numbers = [2, 4, 6, 8]

for number in numbers.copy():
    numbers.remove(number)

numbers                         # => []


# Building a separate collection is frequently clearer.

numbers = [1, 2, 3, 4, 5, 6]

numbers = [n for n in numbers if n % 2 != 0]

numbers                         # => [1, 3, 5]


# Changing dictionary size during iteration can raise RuntimeError.

data = {"a": 1, "b": 2}

# for key in data:
#     del data[key]


for key in list(data):
    del data[key]

data                            # => {}


# =============================================================================
# 13. LIST, SET AND DICTIONARY COMPREHENSIONS
# =============================================================================

# -----------------------------------------------------------------------------
# 13.1 Mapping
# -----------------------------------------------------------------------------

numbers = [1, 2, 3, 4]

[number ** 2 for number in numbers]

# => [1, 4, 9, 16]


# -----------------------------------------------------------------------------
# 13.2 Filtering
# -----------------------------------------------------------------------------

[number for number in numbers if number % 2 == 0]

# => [2, 4]


# -----------------------------------------------------------------------------
# 13.3 Filtering and transforming
# -----------------------------------------------------------------------------

[number ** 2 for number in numbers if number % 2 == 0]

# => [4, 16]


# -----------------------------------------------------------------------------
# 13.4 Conditional expressions
# -----------------------------------------------------------------------------

numbers = [-3, -1, 0, 2, 5]

[number if number > 0 else 0 for number in numbers]

# => [0, 0, 0, 2, 5]


# A filter determines whether an item is included.
# A conditional expression determines what value represents the item.

[number for number in numbers if number > 0]

# => [2, 5]


# -----------------------------------------------------------------------------
# 13.5 Nested comprehensions
# -----------------------------------------------------------------------------

matrix = [
    [1, 2],
    [3, 4],
    [5, 6],
]


flattened = [
    value
    for row in matrix
    for value in row
]

flattened                       # => [1, 2, 3, 4, 5, 6]


# Equivalent ordinary loops

flattened = []

for row in matrix:
    for value in row:
        flattened.append(value)


# Generate seat labels.

rows = "ABC"

seats = [
    f"{row}{number}"
    for row in rows
    for number in range(1, 4)
]

seats

# => ['A1', 'A2', 'A3', 'B1', 'B2', 'B3', 'C1', 'C2', 'C3']


# -----------------------------------------------------------------------------
# 13.6 Set comprehensions
# -----------------------------------------------------------------------------

names = ["Ada", "Grace", "ADA", "Ada"]

normalized = {name.casefold() for name in names}

normalized                      # Contains 'ada' and 'grace'


{x % 3 for x in range(10)}

# => {0, 1, 2}


# -----------------------------------------------------------------------------
# 13.7 Dictionary comprehensions
# -----------------------------------------------------------------------------

squares = {
    number: number ** 2
    for number in range(5)
}

squares

# => {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}


words = ["apple", "pear", "cat"]

lengths = {
    word: len(word)
    for word in words
}

lengths

# => {'apple': 5, 'pear': 4, 'cat': 3}


# Duplicate keys retain the last supplied value.

{x % 2: x for x in range(6)}

# => {0: 4, 1: 5}


# -----------------------------------------------------------------------------
# 13.8 Comprehension scope
# -----------------------------------------------------------------------------

x = 100

[x for x in range(3)]

# => [0, 1, 2]


x                               # => 100


# The comprehension's iteration variable has its own scope.


for x in range(3):
    pass

x                               # => 2


# An ordinary for statement leaves its iteration variable bound
# in the surrounding scope.


# -----------------------------------------------------------------------------
# 13.9 Assignment expressions in comprehensions
# -----------------------------------------------------------------------------

names = [" Ada ", "", " Grace ", "   ", "Alan"]

cleaned = [
    normalized
    for name in names
    if (normalized := name.strip())
]

cleaned

# => ['Ada', 'Grace', 'Alan']


# The assignment expression avoids calling strip() twice.
#
# An assignment expression inside a comprehension can bind a name
# in the containing scope.

normalized                      # => 'Alan'


# =============================================================================
# 14. SORTING, CUSTOM KEYS AND STABLE SORTING
# =============================================================================

# -----------------------------------------------------------------------------
# 14.1 sorted() and list.sort()
# -----------------------------------------------------------------------------

numbers = [3, 1, 4, 2]

ordered = sorted(numbers)

ordered                         # => [1, 2, 3, 4]

numbers                         # => [3, 1, 4, 2]


numbers.sort()

numbers                         # => [1, 2, 3, 4]


# sorted() accepts many iterable types.

sorted((3, 1, 2))               # => [1, 2, 3]

sorted("CAB")                   # => ['A', 'B', 'C']


# -----------------------------------------------------------------------------
# 14.2 Descending order
# -----------------------------------------------------------------------------

sorted([3, 1, 2], reverse=True)

# => [3, 2, 1]


# -----------------------------------------------------------------------------
# 14.3 Custom sorting keys
# -----------------------------------------------------------------------------

words = ["elephant", "cat", "apple"]

sorted(words, key=len)

# => ['cat', 'apple', 'elephant']


# Python calls the key function once for each input item.
# The resulting keys determine the comparison order.


# Case-insensitive alphabetical sorting

names = ["bob", "Alice", "charlie"]

sorted(names)

# => ['Alice', 'bob', 'charlie']


sorted(names, key=str.casefold)

# => ['Alice', 'bob', 'charlie']


# Sorting by absolute value

numbers = [-10, 3, -2, 7]

sorted(numbers, key=abs)

# => [-2, 3, 7, -10]


# -----------------------------------------------------------------------------
# 14.4 Sorting records
# -----------------------------------------------------------------------------

students = [
    {"name": "Grace", "score": 90},
    {"name": "Ada", "score": 95},
    {"name": "Alan", "score": 80},
]


def get_score(student):
    return student["score"]


ranked = sorted(students, key=get_score, reverse=True)

[student["name"] for student in ranked]

# => ['Ada', 'Grace', 'Alan']


# Pass the function itself to key.
# Python calls it with each record.


# -----------------------------------------------------------------------------
# 14.5 Stable sorting
# -----------------------------------------------------------------------------

# Python sorting is stable.
#
# Items with equal sorting keys retain their original relative order.

records = [
    ("Ada", 90),
    ("Grace", 80),
    ("Alan", 90),
    ("Sam", 80),
]


def score(record):
    return record[1]


sorted(records, key=score)

# => [('Grace', 80), ('Sam', 80), ('Ada', 90), ('Alan', 90)]


# Grace originally appeared before Sam.
# Ada originally appeared before Alan.
#
# Both relationships remain intact within their score groups.


# -----------------------------------------------------------------------------
# 14.6 Multiple sorting criteria
# -----------------------------------------------------------------------------

students = [
    {"name": "Grace", "score": 90},
    {"name": "Ada", "score": 90},
    {"name": "Alan", "score": 95},
]


def ranking_key(student):
    return -student["score"], student["name"]


ranked = sorted(students, key=ranking_key)

[student["name"] for student in ranked]

# => ['Alan', 'Ada', 'Grace']


# Negative scores place higher scores first.
# Names break ties alphabetically.


# -----------------------------------------------------------------------------
# 14.7 Sorting seat labels numerically
# -----------------------------------------------------------------------------

seats = ["A10", "A2", "A1", "B3", "B11"]

sorted(seats)

# => ['A1', 'A10', 'A2', 'B11', 'B3']


# String comparison examines individual characters.


def seat_key(label):
    row = label[0]
    number = int(label[1:])

    return row, number


sorted(seats, key=seat_key)

# => ['A1', 'A2', 'A10', 'B3', 'B11']


# =============================================================================
# 15. UNICODE, CODE POINTS AND ENCODING
# =============================================================================

# Python strings represent Unicode text.
#
# Unicode assigns a numeric code point to each encoded character.
#
# Text can then be converted to bytes using an encoding such as UTF-8.


# -----------------------------------------------------------------------------
# 15.1 ord() and chr()
# -----------------------------------------------------------------------------

ord("A")                        # => 65

ord("a")                        # => 97

ord("0")                        # => 48

ord("é")                        # => 233


chr(65)                         # => 'A'

chr(97)                         # => 'a'

chr(233)                        # => 'é'


chr(ord("A"))                   # => 'A'


# ord() requires exactly one character.

# ord("AB")                     # TypeError

# chr(-1)                       # ValueError


# -----------------------------------------------------------------------------
# 15.2 Unicode normalization
# -----------------------------------------------------------------------------

first = "é"

second = "e\u0301"


print(first)

# é


print(second)

# é


# The strings can appear visually identical.

first == second                 # => False

len(first)                      # => 1

len(second)                     # => 2


import unicodedata

normalized_first = unicodedata.normalize("NFC", first)

normalized_second = unicodedata.normalize("NFC", second)

normalized_first == normalized_second

# => True


# Normalization is useful when text comes from different operating
# systems, applications or input methods.


# -----------------------------------------------------------------------------
# 15.3 String prefixes
# -----------------------------------------------------------------------------

"Python"                        # Ordinary Unicode string

r"Hello\nWorld"                 # Raw string

f"Result {2 + 3}"               # Formatted string

b"Python"                       # Bytes literal

u"Python"                       # Unicode string, compatibility syntax


# Raw and formatted prefixes can be combined.

folder = "reports"

rf"C:\data\{folder}"

# => 'C:\\data\\reports'


# Python 3.14 introduces template string literals.
#
# t"Hello {name}"
#
# Template strings preserve interpolation information for subsequent
# processing. Part 8 examines them in depth.


# -----------------------------------------------------------------------------
# 15.4 Encoding and decoding
# -----------------------------------------------------------------------------

text = "café"

encoded = text.encode("utf-8")

encoded                         # => b'caf\xc3\xa9'

type(encoded)                   # => <class 'bytes'>


decoded = encoded.decode("utf-8")

decoded                         # => 'café'


len(text)                       # => 4

len(encoded)                    # => 5


# The character é occupies two bytes in UTF-8.

"é".encode("utf-8")

# => b'\xc3\xa9'


"é".encode("latin-1")

# => b'\xe9'


# Encoding and decoding must agree about the representation.

# "é".encode("ascii")           # UnicodeEncodeError

# b"\xff".decode("utf-8")       # UnicodeDecodeError


# Handling unsupported characters

"café".encode("ascii", errors="replace")

# => b'caf?'


"café".encode("ascii", errors="ignore")

# => b'caf'


# Ignoring errors can silently discard information.
# Part 6 explores binary data and encoding behavior comprehensively.


# =============================================================================
# 16. ALL 47 PUBLIC STRING METHODS
# =============================================================================

# The methods are grouped by purpose.
#
# Strings are immutable. Operations that transform text return
# string results while leaving the original value unchanged.


# -----------------------------------------------------------------------------
# 16.1 Changing capitalization
# -----------------------------------------------------------------------------


# 01. lower()

"HELLO".lower()                    # => 'hello'


# 02. upper()

"hello".upper()                    # => 'HELLO'


# 03. capitalize()

"hello WORLD".capitalize()         # => 'Hello world'


# 04. title()

"hello world".title()              # => 'Hello World'

"they're here".title()             # => "They'Re Here"


# 05. swapcase()

"Hello World".swapcase()           # => 'hELLO wORLD'


# 06. casefold()

"Straße".casefold()                # => 'strasse'


# -----------------------------------------------------------------------------
# 16.2 Character classification
# -----------------------------------------------------------------------------


# 07. isalpha()

"Python".isalpha()                 # => True

"École".isalpha()                  # => True

"Python3".isalpha()                # => False

"".isalpha()                      # => False


# 08. isalnum()

"Python3".isalnum()                # => True

"abc123".isalnum()                 # => True

"abc_123".isalnum()                # => False


# 09. isascii()

"Hello".isascii()                  # => True

"café".isascii()                   # => False

"".isascii()                      # => True


# 10. isdecimal()

"123".isdecimal()                  # => True

"٤".isdecimal()                    # => True

"²".isdecimal()                    # => False


# 11. isdigit()

"123".isdigit()                    # => True

"²".isdigit()                      # => True

"½".isdigit()                      # => False


# 12. isnumeric()

"123".isnumeric()                  # => True

"²".isnumeric()                    # => True

"½".isnumeric()                    # => True

"⅓".isnumeric()                    # => True


# Decimal characters form a narrower category than digits.
# Numeric characters include additional characters such as fractions.


# 13. isidentifier()

"name".isidentifier()              # => True

"first_name".isidentifier()        # => True

"_count".isidentifier()            # => True

"2name".isidentifier()             # => False

"class".isidentifier()             # => True


# A keyword may have valid identifier spelling.

import keyword

name = "class"

name.isidentifier() and not keyword.iskeyword(name)

# => False


# 14. islower()

"hello".islower()                  # => True

"hello123".islower()               # => True

"123".islower()                    # => False


# 15. isupper()

"HELLO".isupper()                  # => True

"HELLO123".isupper()               # => True


# 16. istitle()

"Hello World".istitle()            # => True

"Hello world".istitle()            # => False


# 17. isspace()

"   ".isspace()                    # => True

"\t\n".isspace()                   # => True

"".isspace()                      # => False


# 18. isprintable()

"Hello".isprintable()              # => True

"Hello\n".isprintable()            # => False

"".isprintable()                  # => True


# -----------------------------------------------------------------------------
# 16.3 Removing characters and affixes
# -----------------------------------------------------------------------------


# 19. strip(chars=None)

"  Hello  ".strip()                # => 'Hello'

"---Hello---".strip("-")           # => 'Hello'

"abca".strip("ab")                 # => 'c'


# 20. lstrip(chars=None)

"  Hello  ".lstrip()               # => 'Hello  '


# 21. rstrip(chars=None)

"  Hello  ".rstrip()               # => '  Hello'


# 22. removeprefix(prefix)

"unhappy".removeprefix("un")       # => 'happy'

"hello".removeprefix("un")         # => 'hello'


# 23. removesuffix(suffix)

"report.csv".removesuffix(".csv")

# => 'report'


# Compare exact suffix removal with character removal.

"test.txt".rstrip(".txt")          # => 'tes'

"test.txt".removesuffix(".txt")    # => 'test'


# -----------------------------------------------------------------------------
# 16.4 Searching and counting
# -----------------------------------------------------------------------------


# 24. startswith(prefix, start, end)

"Python".startswith("Py")          # => True

"Python".startswith("th", 2)       # => True

"report.csv".startswith(("report", "sales"))

# => True


# 25. endswith(suffix, start, end)

"report.csv".endswith(".csv")      # => True

"report.csv".endswith((".csv", ".json"))

# => True


# 26. find(sub, start, end)

"banana".find("a")                 # => 1

"banana".find("a", 2)              # => 3

"banana".find("x")                 # => -1


# 27. rfind(sub, start, end)

"banana".rfind("a")                # => 5


# 28. index(sub, start, end)

"banana".index("a")                # => 1

# "banana".index("x")              # ValueError


# 29. rindex(sub, start, end)

"banana".rindex("a")               # => 5

# "banana".rindex("x")             # ValueError


# 30. count(sub, start, end)

"banana".count("a")                # => 3

"banana".count("ana")              # => 1

"aaaa".count("aa")                 # => 2

"abc".count("")                    # => 4


# Matches counted by count() do not overlap.


# -----------------------------------------------------------------------------
# 16.5 Replacing and translating
# -----------------------------------------------------------------------------


# 31. replace(old, new, count=-1)

"Hello World".replace("World", "Python")

# => 'Hello Python'


"aaa".replace("a", "b", 2)         # => 'bba'

"abc".replace("", "-")             # => '-a-b-c-'


# Python 3.13+ supports the count keyword argument.

"aaa".replace("a", "b", count=2)

# => 'bba'


# 32. maketrans()

table = str.maketrans("abc", "123")


# 33. translate()

"cab".translate(table)             # => '312'


# Delete characters through the translation table.

table = str.maketrans("ab", "AB", "!?")

"a!b?".translate(table)            # => 'AB'


# Dictionary-based translation

table = str.maketrans({
    "a": "A",
    "b": "B",
    "x": None,
    "!": "!!!",
})

"abx!".translate(table)             # => 'AB!!!'


# -----------------------------------------------------------------------------
# 16.6 Splitting and joining
# -----------------------------------------------------------------------------


# 34. split(sep=None, maxsplit=-1)

"red green blue".split()

# => ['red', 'green', 'blue']


"a,b,c".split(",", 1)

# => ['a', 'b,c']


# 35. rsplit(sep=None, maxsplit=-1)

"a,b,c".rsplit(",", 1)

# => ['a,b', 'c']


# 36. splitlines(keepends=False)

"A\nB\nC".splitlines()

# => ['A', 'B', 'C']


"A\nB\n".splitlines(keepends=True)

# => ['A\n', 'B\n']


# 37. partition(sep)

"name=Ada".partition("=")

# => ('name', '=', 'Ada')


# 38. rpartition(sep)

"report.2026.csv".rpartition(".")

# => ('report.2026', '.', 'csv')


# 39. join(iterable)

", ".join(["Ada", "Grace", "Alan"])

# => 'Ada, Grace, Alan'


"".join(["A", "B", "C"])

# => 'ABC'


# -----------------------------------------------------------------------------
# 16.7 Alignment and padding
# -----------------------------------------------------------------------------


# 40. center(width, fillchar=" ")

"Ada".center(7, "-")               # => '--Ada--'


# 41. ljust(width, fillchar=" ")

"Ada".ljust(7, "-")                # => 'Ada----'


# 42. rjust(width, fillchar=" ")

"Ada".rjust(7, "-")                # => '----Ada'


# 43. zfill(width)

"42".zfill(5)                      # => '00042'

"-42".zfill(5)                     # => '-0042'

"+42".zfill(5)                     # => '+0042'


# 44. expandtabs(tabsize=8)

"A\tB".expandtabs(4)               # => 'A   B'

"AB\tC".expandtabs(4)              # => 'AB  C'


# Tabs expand to the next tab stop.


# -----------------------------------------------------------------------------
# 16.8 Formatting and encoding
# -----------------------------------------------------------------------------


# 45. format()

"Hello, {}!".format("Ada")

# => 'Hello, Ada!'


"{name} is {age}".format(name="Ada", age=25)

# => 'Ada is 25'


# 46. format_map(mapping)

person = {"name": "Ada", "age": 25}

"{name} is {age}".format_map(person)

# => 'Ada is 25'


# 47. encode(encoding="utf-8", errors="strict")

"Hello".encode()

# => b'Hello'


"café".encode("utf-8")

# => b'caf\xc3\xa9'


# =============================================================================
# 17. STRING REPRESENTATIONS AND CONVERSIONS
# =============================================================================

# -----------------------------------------------------------------------------
# 17.1 str()
# -----------------------------------------------------------------------------

# str() produces an object's string representation.

str(42)                            # => '42'

str(True)                          # => 'True'

str(None)                          # => 'None'

str([1, 2, 3])                     # => '[1, 2, 3]'


# -----------------------------------------------------------------------------
# 17.2 repr()
# -----------------------------------------------------------------------------

# repr() produces a representation useful for inspecting an object.

text = "Hello\nWorld"

print(text)

# Hello
# World


print(repr(text))

# 'Hello\nWorld'


# repr() makes otherwise invisible characters easier to identify.

name = "  Ada\t"

print(repr(name))

# '  Ada\t'


# -----------------------------------------------------------------------------
# 17.3 ascii()
# -----------------------------------------------------------------------------

# ascii() produces a representation with non-ASCII characters escaped.

print(ascii("café"))

# 'caf\xe9'


print(ascii("Python"))

# 'Python'


# -----------------------------------------------------------------------------
# 17.4 format()
# -----------------------------------------------------------------------------

format(3.14159, ".2f")             # => '3.14'

format(42, "05d")                  # => '00042'

format(0.875, ".1%")               # => '87.5%'


# =============================================================================
# 18. ADVANCED F-STRINGS AND FORMATTING
# =============================================================================

# -----------------------------------------------------------------------------
# 18.1 Conversion flags
# -----------------------------------------------------------------------------

name = "Ada"

f"{name!s}"                        # => 'Ada'

f"{name!r}"                        # => "'Ada'"

f"{name!a}"                        # => "'Ada'"


# !s uses str()
# !r uses repr()
# !a uses ascii()


# -----------------------------------------------------------------------------
# 18.2 Debugging expressions
# -----------------------------------------------------------------------------

x = 42

f"{x=}"                            # => 'x=42'

f"{x = }"                          # => 'x = 42'

f"{x * 2=}"                        # => 'x * 2=84'


# -----------------------------------------------------------------------------
# 18.3 Alignment and width
# -----------------------------------------------------------------------------

f"{'Ada':8}"                       # => 'Ada     '

f"{'Ada':<8}"                      # => 'Ada     '

f"{'Ada':>8}"                      # => '     Ada'

f"{'Ada':^7}"                      # => '  Ada  '

f"{'Ada':*^7}"                     # => '**Ada**'


# <     Left alignment
# >     Right alignment
# ^     Center alignment
# =     Padding after the numeric sign


f"{-42:0=6d}"                      # => '-00042'


# Width specifies a minimum.

f"{123456:3d}"                     # => '123456'


# String precision limits displayed characters.

f"{'Python':.3}"                   # => 'Pyt'


# -----------------------------------------------------------------------------
# 18.4 Signs and separators
# -----------------------------------------------------------------------------

f"{42:+d}"                         # => '+42'

f"{-42:+d}"                        # => '-42'

f"{42: d}"                         # => ' 42'

f"{1234567:,}"                     # => '1,234,567'

f"{1234567:_}"                     # => '1_234_567'

f"{1234567.89:,.2f}"               # => '1,234,567.89'


# Suppress negative zero after rounding.

f"{-0.001:.2f}"                    # => '-0.00'

f"{-0.001:z.2f}"                   # => '0.00'


# Python 3.14 supports grouping fractional digits.

value = 12345.123456789

f"{value:,.9,f}"

# => '12,345.123,456,789'


f"{value:_.9_f}"

# => '12_345.123_456_789'


# -----------------------------------------------------------------------------
# 18.5 Numeric presentation types
# -----------------------------------------------------------------------------

number = 42

f"{number:d}"                      # => '42'

f"{number:b}"                      # => '101010'

f"{number:o}"                      # => '52'

f"{number:x}"                      # => '2a'

f"{number:X}"                      # => '2A'


# Include the base prefix.

f"{number:#b}"                     # => '0b101010'

f"{number:#o}"                     # => '0o52'

f"{number:#x}"                     # => '0x2a'


# Character representation

f"{65:c}"                          # => 'A'


# Floating-point presentation

f"{1234.567:.2f}"                  # => '1234.57'

f"{1234.567:.2e}"                  # => '1.23e+03'

f"{1234.567:.2E}"                  # => '1.23E+03'

f"{1234.567:.4g}"                  # => '1235'

f"{0.75:.2%}"                      # => '75.00%'


# -----------------------------------------------------------------------------
# 18.6 Dynamic format specifications
# -----------------------------------------------------------------------------

value = 3.14159265

precision = 3

width = 10

f"{value:.{precision}f}"

# => '3.142'


f"{value:{width}.{precision}f}"

# => '     3.142'


specification = ",.2f"

f"{12345.678:{specification}}"

# => '12,345.68'


# -----------------------------------------------------------------------------
# 18.7 Formatting a table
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
# 18.8 Older percentage formatting
# -----------------------------------------------------------------------------

"Hello %s" % "Ada"

# => 'Hello Ada'


"Age %d" % 25

# => 'Age 25'


"Price %.2f" % 3.5

# => 'Price 3.50'


"%04d" % 7

# => '0007'


"Progress %d%%" % 75

# => 'Progress 75%'


# Older projects and some library APIs still use this formatting style.


# =============================================================================
# 19. OPERATOR PRECEDENCE, ASSOCIATIVITY AND EVALUATION ORDER
# =============================================================================

# Precedence determines how operators are grouped.
#
# Associativity determines how repeated operators at the same
# precedence level are grouped.
#
# Evaluation order determines when individual expressions execute.


# -----------------------------------------------------------------------------
# 19.1 Precedence reference
# -----------------------------------------------------------------------------

# Highest precedence first.
#
# (...) [...] {...}         Grouping and collection displays
# x[i] x(...) x.attr        Indexing, calls and attribute access
# await x                   Await expression
# **                        Exponentiation
# +x -x ~x                  Unary operators
# * @ / // %                Multiplicative operators
# + -                       Addition and subtraction
# << >>                     Bit shifts
# &                         Bitwise AND
# ^                         Bitwise XOR
# |                         Bitwise OR
# comparisons               == != < > <= >= in is
# not                       Logical NOT
# and                       Logical AND
# or                        Logical OR
# if ... else               Conditional expression
# lambda                    Lambda expression
# :=                        Assignment expression
#
# Later parts cover the remaining specialized operators.


# -----------------------------------------------------------------------------
# 19.2 Associativity
# -----------------------------------------------------------------------------

20 - 5 - 3                      # => 12

(20 - 5) - 3                    # => 12

20 - (5 - 3)                    # => 18


# Exponentiation associates from right to left.

2 ** 3 ** 2                     # => 512

2 ** (3 ** 2)                   # => 512


# Unary minus and powers

-2 ** 4                         # => -16

(-2) ** 4                       # => 16

2 ** -2                         # => 0.25


# -----------------------------------------------------------------------------
# 19.3 Evaluation order
# -----------------------------------------------------------------------------

def show(label, value):
    print(label)
    return value


result = show("first", 2) + show("second", 3) * 4

# first
# second


result                          # => 14


# The function calls were evaluated from left to right.
# Multiplication still has higher precedence than addition.


# -----------------------------------------------------------------------------
# 19.4 Assignment expression precedence
# -----------------------------------------------------------------------------

text = "Python"

if length := len(text) > 3:
    result = length

result                          # => True


if (length := len(text)) > 3:
    result = length

result                          # => 6


# Parentheses make the intended assignment explicit.


# =============================================================================
# 20. FUNCTION EXECUTION, DEFAULTS AND SENTINEL OBJECTS
# =============================================================================

# A function definition is an executable statement.
#
# Python creates a function object when it executes def.


def greet(name):
    return f"Hello, {name}!"


greet("Ada")                    # => 'Hello, Ada!'


# The function body executes when the function is called.


# -----------------------------------------------------------------------------
# 20.1 Default arguments are evaluated during definition
# -----------------------------------------------------------------------------

x = 10

def example(value=x):
    return value


x = 100

example()                       # => 10


# The default expression was evaluated when Python executed def.
# Reassigning x afterward does not replace the stored default.


# Compare a default argument with a global lookup.

x = 10

def compare(value=x):
    return value, x


x = 50

compare()                       # => (10, 50)


# value uses the previously evaluated default.
# x is looked up when the function body executes.


# -----------------------------------------------------------------------------
# 20.2 Mutable default arguments
# -----------------------------------------------------------------------------

# This is one of Python's most important function-related pitfalls.

def append_value(value, values=[]):
    values.append(value)
    return values


append_value(1)                 # => [1]

append_value(2)                 # => [1, 2]

append_value(3)                 # => [1, 2, 3]


# Python created the default list once.
# Each call that omits values reuses that same list.


# An explicitly supplied list is independent.

append_value(99, [])            # => [99]


# The original default list still exists.

append_value(4)                 # => [1, 2, 3, 4]


# -----------------------------------------------------------------------------
# 20.3 Creating a fresh default collection
# -----------------------------------------------------------------------------

def append_value(value, values=None):
    if values is None:
        values = []

    values.append(value)

    return values


append_value(1)                 # => [1]

append_value(2)                 # => [2]

append_value(3)                 # => [3]


# Each omitted argument now causes the function to create a fresh list.


# An explicitly supplied list is still modified.

existing = [10, 20]

append_value(30, existing)

existing                        # => [10, 20, 30]


# -----------------------------------------------------------------------------
# 20.4 Why values or [] can be incorrect
# -----------------------------------------------------------------------------

def append_incorrectly(value, values=None):
    values = values or []

    values.append(value)

    return values


existing = []

result = append_incorrectly(10, existing)

result                          # => [10]

existing                        # => []


# The empty list supplied by the caller was falsy.
# The expression created a different empty list.


# -----------------------------------------------------------------------------
# 20.5 Sentinel objects
# -----------------------------------------------------------------------------

# Sometimes None is itself a meaningful argument.
#
# In that situation, we need a separate value representing
# "the caller omitted this argument".

MISSING = object()


def describe(value=MISSING):
    if value is MISSING:
        return "No argument supplied"

    if value is None:
        return "Explicit None"

    return f"Received {value!r}"


describe()

# => 'No argument supplied'


describe(None)

# => 'Explicit None'


describe(0)

# => 'Received 0'


# A unique object is useful because ordinary input values cannot
# accidentally compare identical to it.


# =============================================================================
# 21. POSITIONAL-ONLY AND KEYWORD-ONLY PARAMETERS
# =============================================================================

# Python supports five parameter categories.
#
# 1. Positional-only
# 2. Positional or keyword
# 3. Variable positional arguments
# 4. Keyword-only
# 5. Variable keyword arguments


# -----------------------------------------------------------------------------
# 21.1 Positional-only parameters
# -----------------------------------------------------------------------------

# Parameters before / must be supplied positionally.

def divide(a, b, /):
    return a / b


divide(10, 2)                   # => 5.0

# divide(a=10, b=2)             # TypeError


# Many built-in functions use positional-only parameters.

len("Python")                   # => 6

# len(obj="Python")             # TypeError


# -----------------------------------------------------------------------------
# 21.2 Positional or keyword parameters
# -----------------------------------------------------------------------------

def multiply(a, b):
    return a * b


multiply(3, 4)                  # => 12

multiply(a=3, b=4)              # => 12

multiply(3, b=4)                # => 12


# -----------------------------------------------------------------------------
# 21.3 Keyword-only parameters
# -----------------------------------------------------------------------------

# Parameters after a bare * must be supplied by name.

def calculate_total(price, quantity, *, discount=0):
    return price * quantity - discount


calculate_total(100, 3)

# => 300


calculate_total(100, 3, discount=50)

# => 250


# calculate_total(100, 3, 50)   # TypeError


# Keyword-only parameters make the meaning of optional settings
# visible at the call site.


# -----------------------------------------------------------------------------
# 21.4 Required keyword-only parameters
# -----------------------------------------------------------------------------

def create_user(name, *, email):
    return {
        "name": name,
        "email": email,
    }


create_user("Ada", email="ada@example.com")

# => {'name': 'Ada', 'email': 'ada@example.com'}


# create_user("Ada")            # TypeError


# -----------------------------------------------------------------------------
# 21.5 Combining / and *
# -----------------------------------------------------------------------------

def calculate(a, /, b, *, c):
    return a + b + c


calculate(1, 2, c=3)            # => 6

calculate(1, b=2, c=3)          # => 6


# calculate(a=1, b=2, c=3)      # TypeError

# calculate(1, 2, 3)            # TypeError


# a must be supplied positionally.
# b accepts either argument style.
# c must be supplied by keyword.


# =============================================================================
# 22. VARIABLE ARGUMENTS, UNPACKING AND ARGUMENT BINDING
# =============================================================================

# -----------------------------------------------------------------------------
# 22.1 *args
# -----------------------------------------------------------------------------

# A parameter prefixed with * collects remaining positional arguments
# into a tuple.

def collect(*args):
    return args


collect()                       # => ()

collect(1)                      # => (1,)

collect(1, 2, 3)                # => (1, 2, 3)


def total(*numbers):
    return sum(numbers)


total(10, 20, 30)               # => 60

total()                         # => 0


# The name args is conventional.
# The asterisk provides the behavior.


# -----------------------------------------------------------------------------
# 22.2 Parameters after *args
# -----------------------------------------------------------------------------

# Parameters following *args are keyword-only.

def join_words(*words, separator=" "):
    return separator.join(words)


join_words("Hello", "World")

# => 'Hello World'


join_words("2026", "01", "15", separator="-")

# => '2026-01-15'


# -----------------------------------------------------------------------------
# 22.3 **kwargs
# -----------------------------------------------------------------------------

# A parameter prefixed with ** collects remaining keyword arguments
# into a dictionary.

def collect_keywords(**kwargs):
    return kwargs


collect_keywords()

# => {}


collect_keywords(name="Ada", age=25)

# => {'name': 'Ada', 'age': 25}


def create_record(name, **fields):
    return {
        "name": name,
        **fields,
    }


create_record("Ada", age=25, city="London")

# => {'name': 'Ada', 'age': 25, 'city': 'London'}


# -----------------------------------------------------------------------------
# 22.4 Combining *args and **kwargs
# -----------------------------------------------------------------------------

def collect_all(*args, **kwargs):
    return args, kwargs


collect_all(1, 2, 3, name="Ada", active=True)

# => ((1, 2, 3), {'name': 'Ada', 'active': True})


# -----------------------------------------------------------------------------
# 22.5 Complete function signatures
# -----------------------------------------------------------------------------

def example(a, /, b, c=30, *args, d, e=50, **kwargs):
    return a, b, c, args, d, e, kwargs


example(1, 2, 3, 100, 200, d=4, e=5, x=9)

# => (1, 2, 3, (100, 200), 4, 5, {'x': 9})


example(1, b=2, d=4, city="London")

# => (1, 2, 30, (), 4, 50, {'city': 'London'})


# Parameter categories
#
# a                 Positional-only
# b                 Positional or keyword
# c                 Positional or keyword with a default
# args              Remaining positional arguments
# d                 Required keyword-only
# e                 Keyword-only with a default
# kwargs            Remaining keyword arguments


# -----------------------------------------------------------------------------
# 22.6 Positional-only names inside **kwargs
# -----------------------------------------------------------------------------

def example(a, /, **kwargs):
    return a, kwargs


example(1, a=2)

# => (1, {'a': 2})


# The positional-only parameter receives 1.
# The keyword named a becomes an entry in kwargs.


# -----------------------------------------------------------------------------
# 22.7 Unpacking during calls
# -----------------------------------------------------------------------------

def add(a, b, c):
    return a + b + c


numbers = [10, 20, 30]

add(*numbers)                   # => 60


arguments = {"a": 10, "b": 20, "c": 30}

add(**arguments)                # => 60


# Multiple unpackings

first = [1, 2]

second = [3]

add(*first, *second)            # => 6


# -----------------------------------------------------------------------------
# 22.8 Duplicate arguments
# -----------------------------------------------------------------------------

def greet(name):
    return f"Hello, {name}"


# greet("Ada", name="Grace")    # TypeError


# A function call rejects duplicate keyword assignments.

# greet(**{"name": "Ada"}, **{"name": "Grace"})

# TypeError


# A dictionary display resolves duplicate keys using the later value.

{**{"name": "Ada"}, **{"name": "Grace"}}

# => {'name': 'Grace'}


# -----------------------------------------------------------------------------
# 22.9 Forwarding arguments
# -----------------------------------------------------------------------------

def call_function(function, *args, **kwargs):
    return function(*args, **kwargs)


call_function(pow, 2, 3)        # => 8

call_function(round, 3.14159, ndigits=2)

# => 3.14


# Forwarding arguments is particularly important when implementing
# decorators and wrappers, covered in Part 5.


# =============================================================================
# 23. MUTATION, REBINDING AND SIDE EFFECTS IN FUNCTIONS
# =============================================================================

# When calling a function, its parameters are associated with the
# objects supplied by the caller.


# -----------------------------------------------------------------------------
# 23.1 Rebinding an integer parameter
# -----------------------------------------------------------------------------

def increment(number):
    number += 1

    return number


x = 10

increment(x)                    # => 11

x                               # => 10


# The function returned a new integer.
# The caller's name x remains associated with 10.


# -----------------------------------------------------------------------------
# 23.2 Mutating a list parameter
# -----------------------------------------------------------------------------

def add_customer(customers, name):
    customers.append(name)


names = ["Ada"]

add_customer(names, "Grace")

names                           # => ['Ada', 'Grace']


# The function modified an object shared with the caller.


# -----------------------------------------------------------------------------
# 23.3 Rebinding a list parameter
# -----------------------------------------------------------------------------

def replace_customers(customers):
    customers = ["New customer"]


names = ["Ada", "Grace"]

replace_customers(names)

names                           # => ['Ada', 'Grace']


# Assignment changed only the local parameter binding.


# -----------------------------------------------------------------------------
# 23.4 Augmented assignment inside functions
# -----------------------------------------------------------------------------

def add_item(items):
    items += [99]


numbers = [1, 2, 3]

add_item(numbers)

numbers                         # => [1, 2, 3, 99]


# Compare ordinary concatenation.

def add_item(items):
    items = items + [99]


numbers = [1, 2, 3]

add_item(numbers)

numbers                         # => [1, 2, 3]


# -----------------------------------------------------------------------------
# 23.5 Avoiding unintended mutation
# -----------------------------------------------------------------------------

def with_customer(customers, name):
    result = customers.copy()

    result.append(name)

    return result


original = ["Ada"]

updated = with_customer(original, "Grace")

original                        # => ['Ada']

updated                         # => ['Ada', 'Grace']


# A shorter version

def with_customer(customers, name):
    return [*customers, name]


# -----------------------------------------------------------------------------
# 23.6 Pure functions and side effects
# -----------------------------------------------------------------------------

# A pure function produces a result determined by its inputs and
# makes no externally observable changes.

def calculate_discount(price, percentage):
    return price * percentage / 100


calculate_discount(100, 20)     # => 20.0


# Common side effects include
#
# Modifying shared collections
# Writing files
# Displaying output
# Updating a database
# Sending network requests


# Keep calculations separate from presentation when practical.

def calculate_revenue(prices):
    return sum(prices)


def display_revenue(prices):
    revenue = calculate_revenue(prices)

    print(f"Revenue {revenue}")


calculate_revenue([100, 200, 300])

# => 600


# The calculation can be reused and tested independently of the
# printing behavior.


# =============================================================================
# 24. SCOPE AND NAME LOOKUP
# =============================================================================

# A namespace associates names with objects.
#
# Scope determines where a name can be accessed.
#
# Python generally follows the LEGB lookup order when resolving
# ordinary names inside functions.
#
# L     Local
# E     Enclosing function
# G     Global
# B     Built-in


# -----------------------------------------------------------------------------
# 24.1 Local scope
# -----------------------------------------------------------------------------

def example():
    message = "Local message"

    return message


example()                       # => 'Local message'


# The local name exists during the function call.


# -----------------------------------------------------------------------------
# 24.2 Global scope
# -----------------------------------------------------------------------------

TAX_RATE = 0.10


def calculate_tax(price):
    return price * TAX_RATE


calculate_tax(100)              # => 10.0


# A module-level variable belongs to that module's global namespace.


# -----------------------------------------------------------------------------
# 24.3 Shadowing
# -----------------------------------------------------------------------------

name = "Global"


def example():
    name = "Local"

    return name


example()                       # => 'Local'

name                            # => 'Global'


# The local name hides the global name while resolving that reference.


# -----------------------------------------------------------------------------
# 24.4 Enclosing function scope
# -----------------------------------------------------------------------------

def outer():
    message = "From outer"

    def inner():
        return message

    return inner()


outer()                         # => 'From outer'


# inner() obtains message from its enclosing function.


# -----------------------------------------------------------------------------
# 24.5 Built-in scope
# -----------------------------------------------------------------------------

len("Python")                   # => 6


# len is available through Python's built-in namespace.

import builtins

builtins.len("Python")          # => 6


def example():
    len = 100

    return len, builtins.len("Python")


example()                       # => (100, 6)


# Naming a local variable len hides the ordinary built-in name.


# -----------------------------------------------------------------------------
# 24.6 All four lookup levels
# -----------------------------------------------------------------------------

global_value = "Global"


def outer():
    enclosing_value = "Enclosing"

    def inner():
        local_value = "Local"

        return (
            local_value,
            enclosing_value,
            global_value,
            len("Python"),
        )

    return inner()


outer()

# => ('Local', 'Enclosing', 'Global', 6)


# -----------------------------------------------------------------------------
# 24.7 UnboundLocalError
# -----------------------------------------------------------------------------

count = 10


def broken_increment():
    count += 1

    return count


# broken_increment()            # UnboundLocalError


# The assignment makes count a local name throughout the function.
#
# Python attempts to read that local name before it has been assigned
# a local value.


# One solution is to supply the original value explicitly.

def increment(count):
    return count + 1


count = increment(count)

count                           # => 11


# Part 5 examines global, nonlocal, namespaces and closures in depth.


# =============================================================================
# 25. FUNCTIONS AS VALUES, CALLBACKS AND LAMBDA EXPRESSIONS
# =============================================================================

# Python functions are first-class objects.
#
# They can be assigned to variables, stored in collections,
# passed to other functions and returned as results.


# -----------------------------------------------------------------------------
# 25.1 Functions can be assigned to variables
# -----------------------------------------------------------------------------

def double(number):
    return number * 2


operation = double

operation(5)                    # => 10

operation is double             # => True


# The parentheses determine whether the function is called.

function = double

result = double(5)

callable(function)              # => True

callable(result)                # => False


# -----------------------------------------------------------------------------
# 25.2 callable()
# -----------------------------------------------------------------------------

callable(print)                 # => True

callable(len)                   # => True

callable(str)                   # => True

callable(42)                    # => False

callable("Hello")               # => False


# A callable object may still require particular arguments.


# -----------------------------------------------------------------------------
# 25.3 Functions inside collections
# -----------------------------------------------------------------------------

def square(number):
    return number ** 2


def cube(number):
    return number ** 3


operations = [double, square, cube]

[operation(3) for operation in operations]

# => [6, 9, 27]


# -----------------------------------------------------------------------------
# 25.4 Function dispatch tables
# -----------------------------------------------------------------------------

# A dictionary can associate an operation name with a function.

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
}


operations["+"](10, 5)          # => 15

operations["-"](10, 5)          # => 5

operations["*"](10, 5)          # => 50


def calculate(a, operator, b):
    operation = operations.get(operator)

    if operation is None:
        return None

    return operation(a, b)


calculate(10, "+", 5)           # => 15

calculate(10, "?", 5)           # => None


# -----------------------------------------------------------------------------
# 25.5 Higher-order functions
# -----------------------------------------------------------------------------

# A higher-order function accepts another function or returns
# a function as its result.

def apply_twice(function, value):
    return function(function(value))


apply_twice(double, 3)          # => 12

apply_twice(square, 3)          # => 81


# Apply an operation a configurable number of times.

def repeat_call(function, value, times):
    if times < 0:
        raise ValueError("times must be nonnegative")

    for _ in range(times):
        value = function(value)

    return value


repeat_call(double, 3, 4)       # => 48

repeat_call(double, 3, 0)       # => 3


# -----------------------------------------------------------------------------
# 25.6 Transforming collections
# -----------------------------------------------------------------------------

def transform(function, items):
    return [function(item) for item in items]


transform(square, [1, 2, 3, 4])

# => [1, 4, 9, 16]


transform(str.upper, ["hello", "world"])

# => ['HELLO', 'WORLD']


transform(str.strip, [" Ada ", " Grace "])

# => ['Ada', 'Grace']


# map() provides a related operation and returns an iterator.

values = map(int, ["10", "20", "30"])

sum(values)                     # => 60

list(values)                    # => []


# -----------------------------------------------------------------------------
# 25.7 Predicates
# -----------------------------------------------------------------------------

# A predicate is a function used to test a condition.

def is_even(number):
    return number % 2 == 0


def select(predicate, items):
    return [
        item
        for item in items
        if predicate(item)
    ]


select(is_even, range(10))

# => [0, 2, 4, 6, 8]


select(str.isalpha, ["abc", "123", "Hello", "A1"])

# => ['abc', 'Hello']


# filter() also selects matching values.

list(filter(is_even, range(10)))

# => [0, 2, 4, 6, 8]


list(filter(None, [0, 1, None, False, "0", [], [0]]))

# => [1, '0', [0]]


# -----------------------------------------------------------------------------
# 25.8 Returning functions
# -----------------------------------------------------------------------------

def make_multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply


double_value = make_multiplier(2)

triple_value = make_multiplier(3)


double_value(10)                # => 20

triple_value(10)                # => 30


# Each returned function retains access to its own factor.
#
# This behavior is known as a closure and is covered in Part 5.


# -----------------------------------------------------------------------------
# 25.9 Lambda expressions
# -----------------------------------------------------------------------------

# A lambda expression creates a function using a single expression.

square = lambda x: x ** 2

square(5)                       # => 25


# Equivalent named function

def square(x):
    return x ** 2


# Multiple parameters

add = lambda a, b: a + b

add(2, 3)                       # => 5


# Default arguments

power = lambda x, exponent=2: x ** exponent

power(3)                        # => 9

power(3, 3)                     # => 27


# Conditional expression

classify = lambda x: "even" if x % 2 == 0 else "odd"

classify(7)                     # => 'odd'


# Variadic arguments

total = lambda *args: sum(args)

total(1, 2, 3)                  # => 6


# Lambdas are commonly supplied directly to another function.


# -----------------------------------------------------------------------------
# 25.10 Sorting with lambda expressions
# -----------------------------------------------------------------------------

students = [
    {"name": "Grace", "grade": 90},
    {"name": "Ada", "grade": 90},
    {"name": "Alan", "grade": 85},
]


ranked = sorted(
    students,
    key=lambda student: (-student["grade"], student["name"]),
)


[student["name"] for student in ranked]

# => ['Ada', 'Grace', 'Alan']


# -----------------------------------------------------------------------------
# 25.11 Late binding
# -----------------------------------------------------------------------------

functions = [lambda: i for i in range(4)]

[function() for function in functions]

# => [3, 3, 3, 3]


# Each lambda looks up the shared loop variable when called.
# By that point, the final value is 3.


# Capture the current value using a default argument.

functions = [lambda i=i: i for i in range(4)]

[function() for function in functions]

# => [0, 1, 2, 3]


# Each default was evaluated when its corresponding function
# was created.


# =============================================================================
# 26. DOCSTRINGS AND INTRODUCTORY TYPE ANNOTATIONS
# =============================================================================

# -----------------------------------------------------------------------------
# 26.1 Docstrings
# -----------------------------------------------------------------------------

def area(width, height):
    """Return the area of a rectangle."""
    return width * height


area.__doc__

# => 'Return the area of a rectangle.'


# A docstring must be the first statement inside the function body.


def divide(a, b):
    """Divide two numbers.

    Return their quotient.
    Raise ZeroDivisionError when b is zero.
    """
    return a / b


# help(divide)


# -----------------------------------------------------------------------------
# 26.2 Type annotations
# -----------------------------------------------------------------------------

# Type annotations describe intended input and output types.

def add(a: int, b: int) -> int:
    return a + b


add(10, 20)                     # => 30


# A static type checker can identify calls that conflict with the
# annotations before the program runs.
#
# Python does not automatically enforce ordinary type annotations.

add("Py", "thon")               # => 'Python'


# The + operation accepts these two strings.
# A static type checker can still flag this call.


# -----------------------------------------------------------------------------
# 26.3 Annotating collections
# -----------------------------------------------------------------------------

def total_prices(prices: list[int]) -> int:
    return sum(prices)


total_prices([1250, 750, 1000])

# => 3000


def customer_names(customers: list[dict[str, str]]) -> list[str]:
    return [customer["name"] for customer in customers]


customer_names([
    {"name": "Ada"},
    {"name": "Grace"},
])

# => ['Ada', 'Grace']


# -----------------------------------------------------------------------------
# 26.4 Optional results
# -----------------------------------------------------------------------------

# A union type allows more than one possible type.

def first(items: list[int]) -> int | None:
    if not items:
        return None

    return items[0]


first([10, 20])                 # => 10

first([])                       # => None


# int | None describes the possible return values.
# The caller must still supply the items argument.


# -----------------------------------------------------------------------------
# 26.5 Annotating variable arguments
# -----------------------------------------------------------------------------

def total(*numbers: int) -> int:
    return sum(numbers)


total(10, 20, 30)               # => 60


# Each positional argument is expected to be an integer.
# Inside the function, numbers is a tuple of integers.


def settings(**options: str) -> dict[str, str]:
    return options


settings(language="English", theme="dark")

# => {'language': 'English', 'theme': 'dark'}


# -----------------------------------------------------------------------------
# 26.6 Callable and iterable annotations
# -----------------------------------------------------------------------------

from collections.abc import Callable, Iterable


def transform_numbers(
    function: Callable[[int], int],
    numbers: Iterable[int],
) -> list[int]:
    return [function(number) for number in numbers]


transform_numbers(lambda x: x * 2, [1, 2, 3])

# => [2, 4, 6]


# Iterable[int] permits lists, tuples, ranges and other compatible
# objects that supply integers.


# -----------------------------------------------------------------------------
# 26.7 Deferred annotations in Python 3.14
# -----------------------------------------------------------------------------

# Python 3.14 normally evaluates function annotations when they
# are requested.

def clean_label(label: SeatCode) -> SeatCode:
    return label.strip().upper()


SeatCode = str


clean_label(" b4 ")             # => 'B4'

clean_label.__annotations__["label"] is str

# => True


# The name SeatCode was available by the time Python evaluated
# the annotations.
#
# This timing differs from ordinary default arguments, which are
# evaluated when the function is defined.


# -----------------------------------------------------------------------------
# 26.8 Revisiting the Part 1 ticket calculation
# -----------------------------------------------------------------------------

def price_tickets(category: str, quantity: int, /) -> int | None:
    """Return the total in cents for one through eight tickets.

    Adult tickets cost 1250 cents.
    Child tickets cost 750 cents.
    Apply one 200-cent discount to orders of four or more.
    Return None for invalid arguments.
    """

    prices = {
        "adult": 1250,
        "child": 750,
    }

    if not isinstance(category, str):
        return None

    if type(quantity) is not int:
        return None

    if not 1 <= quantity <= 8:
        return None

    key = category.strip().casefold()

    if key not in prices:
        return None

    discount = 200 if quantity >= 4 else 0

    return prices[key] * quantity - discount


price_tickets("adult", 2)       # => 2500

price_tickets(" ChILD ", 4)     # => 2800

price_tickets("adult", 8)       # => 9800

price_tickets("unknown", 1)     # => None

price_tickets("adult", 9)       # => None

price_tickets("adult", True)    # => None


# bool is a subclass of int.
# The exact type check prevents True from becoming an order for
# one ticket.


# =============================================================================
# 27. COUNTER, DEFAULTDICT AND DEQUE
# =============================================================================

# Python provides specialized collections for recurring problems.

from collections import Counter, defaultdict, deque


# Suppose the observatory receives five requests for three seats.

requests = [
    ("Mia", "A1"),
    ("Noor", "A2"),
    ("Ivy", "A1"),
    ("Leo", "A1"),
    ("Sam", "B1"),
]


# How many requests did each seat receive?

demand = Counter(seat for name, seat in requests)

demand.most_common()

# => [('A1', 3), ('A2', 1), ('B1', 1)]


# Who requested each seat?

by_seat = defaultdict(list)

for name, seat in requests:
    by_seat[seat].append(name)


by_seat["A1"]

# => ['Mia', 'Ivy', 'Leo']


# Who receives the next available seat?

line = deque(by_seat["A1"])

line.popleft()                  # => 'Mia'

list(line)                      # => ['Ivy', 'Leo']


# -----------------------------------------------------------------------------
# 27.1 Counter
# -----------------------------------------------------------------------------

counts = Counter("banana")

counts

# => Counter({'a': 3, 'n': 2, 'b': 1})


counts["a"]                     # => 3

counts["z"]                     # => 0

"z" in counts                   # => False


# Reading a missing count produces zero without inserting the key.


counts.most_common(2)

# => [('a', 3), ('n', 2)]


counts.total()                  # => 6


list(counts.elements())

# => ['b', 'a', 'a', 'a', 'n', 'n']


# update() adds to existing counts.

counts.update("aa")

counts["a"]                     # => 5


# subtract() can produce negative counts.

counts.subtract("aaaaaa")

counts["a"]                     # => -1


# elements() ignores nonpositive counts.

list(counts.elements())

# => ['b', 'n', 'n']


# -----------------------------------------------------------------------------
# 27.2 Counter arithmetic
# -----------------------------------------------------------------------------

a = Counter(a=3, b=1)

b = Counter(a=1, b=2)


a + b

# => Counter({'a': 4, 'b': 3})


a - b

# => Counter({'a': 2})


a & b

# => Counter({'a': 1, 'b': 1})


a | b

# => Counter({'a': 3, 'b': 2})


# Intersection keeps minimum positive counts.
# Union keeps maximum positive counts.
#
# These arithmetic operations discard nonpositive results.


c = Counter(a=2, b=-3, c=0)

+c                              # => Counter({'a': 2})

-c                              # => Counter({'b': 3})


# -----------------------------------------------------------------------------
# 27.3 defaultdict
# -----------------------------------------------------------------------------

# defaultdict automatically creates values for missing keys when
# accessed through square brackets.

groups = defaultdict(list)

groups["fruit"].append("apple")

groups["fruit"].append("banana")

groups["vegetable"].append("carrot")


dict(groups)

# => {'fruit': ['apple', 'banana'], 'vegetable': ['carrot']}


# Each missing key receives a new list.

groups["fruit"] is groups["vegetable"]

# => False


# Accessing a missing key creates it.

groups["drink"]                 # => []

"drink" in groups               # => True


# get() does not invoke the default factory.

groups.get("dessert")           # => None

"dessert" in groups             # => False


# -----------------------------------------------------------------------------
# 27.4 Common default factories
# -----------------------------------------------------------------------------

# Counting with int

counts = defaultdict(int)

for letter in "banana":
    counts[letter] += 1


dict(counts)

# => {'b': 1, 'a': 3, 'n': 2}


# Grouping distinct values with set

roles = defaultdict(set)

roles["admin"].add("Ada")

roles["admin"].add("Ada")

roles["admin"]                  # => {'Ada'}


# Custom defaults

balances = defaultdict(lambda: 100)

balances["Ada"]                 # => 100


# Disable automatic generation of missing values.

balances.default_factory = None

# balances["Unknown"]           # KeyError


# -----------------------------------------------------------------------------
# 27.5 deque
# -----------------------------------------------------------------------------

# A deque is a double-ended queue.
#
# It supports efficient addition and removal at either end.
#
# Left                                        Right
#
#   1                   2                       3
#   ^                                           ^
#   appendleft / popleft              append / pop


queue = deque([1, 2, 3])

queue.append(4)

queue.appendleft(0)

list(queue)                     # => [0, 1, 2, 3, 4]


queue.pop()                     # => 4

queue.popleft()                 # => 0

list(queue)                     # => [1, 2, 3]


# Extend at the right.

queue.extend([4, 5])

list(queue)

# => [1, 2, 3, 4, 5]


# extendleft() inserts successive items at the left.
# This reverses their incoming order.

queue.extendleft([0, -1])

list(queue)

# => [-1, 0, 1, 2, 3, 4, 5]


# -----------------------------------------------------------------------------
# 27.6 Rotating a deque
# -----------------------------------------------------------------------------

queue = deque([1, 2, 3, 4])

queue.rotate(1)

list(queue)                     # => [4, 1, 2, 3]


queue.rotate(-2)

list(queue)                     # => [2, 3, 4, 1]


queue.reverse()

list(queue)                     # => [1, 4, 3, 2]


queue.count(4)                  # => 1

queue.index(4)                  # => 1


queue.insert(1, 99)

queue.remove(99)


duplicate = queue.copy()

queue.clear()

list(queue)                     # => []

list(duplicate)                 # => [1, 4, 3, 2]


# -----------------------------------------------------------------------------
# 27.7 Bounded deques
# -----------------------------------------------------------------------------

recent = deque(maxlen=3)

recent.extend([1, 2, 3])

recent.append(4)

list(recent)                    # => [2, 3, 4]


# Adding a new item to a full bounded deque discards an item from
# the opposite end.

recent.appendleft(1)

list(recent)                    # => [1, 2, 3]


recent.maxlen                   # => 3

recent[0]                       # => 1

recent[-1]                      # => 3


# recent.insert(1, 99)          # IndexError

# recent[1:3]                   # TypeError


# A bounded deque is useful for recent activity and rolling history.
#
# A customer waiting list should normally retain every person until
# they receive service or cancel. An unbounded deque fits that rule.


# =============================================================================
# 28. PRACTICAL PROGRAMMING PATTERNS AND COMPLETE WORKED EXAMPLES
# =============================================================================

# The following examples combine the concepts from Parts 1 and 2.


# -----------------------------------------------------------------------------
# 28.1 Removing duplicates while preserving order
# -----------------------------------------------------------------------------

numbers = [3, 1, 3, 2, 1, 4]

list(dict.fromkeys(numbers))

# => [3, 1, 2, 4]


# Explicit implementation

def unique(items):
    seen = set()

    result = []

    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result


unique([3, 1, 3, 2, 1])

# => [3, 1, 2]


# -----------------------------------------------------------------------------
# 28.2 Finding duplicate elements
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
# 28.3 Frequency counting
# -----------------------------------------------------------------------------

sentence = "python is fun and python is powerful"

words = sentence.casefold().split()

counts = Counter(words)

counts.most_common(2)

# => [('python', 2), ('is', 2)]


# Equivalent dictionary implementation

def frequencies(items):
    result = {}

    for item in items:
        result[item] = result.get(item, 0) + 1

    return result


frequencies("banana")

# => {'b': 1, 'a': 3, 'n': 2}


# -----------------------------------------------------------------------------
# 28.4 Finding common elements
# -----------------------------------------------------------------------------

first = [3, 1, 3, 2, 4]

second = [3, 4, 5, 6]


# Unique common elements

set(first) & set(second)

# => {3, 4}


# Preserve duplicates and original order from the first list.

allowed = set(second)

[x for x in first if x in allowed]

# => [3, 3, 4]


# Limit each result to the number of copies available in both lists.

remaining = Counter(second)

matched = []

for item in first:
    if remaining[item] > 0:
        matched.append(item)
        remaining[item] -= 1


matched                         # => [3, 4]


# -----------------------------------------------------------------------------
# 28.5 Grouping records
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
# 28.6 Inverting a dictionary without losing values
# -----------------------------------------------------------------------------

roles = {
    "Ada": "admin",
    "Grace": "user",
    "Alan": "admin",
}


# A simple inversion loses one administrator.

{role: name for name, role in roles.items()}

# => {'admin': 'Alan', 'user': 'Grace'}


# Group the original keys under their associated values.

by_role = defaultdict(list)

for name, role in roles.items():
    by_role[role].append(name)


dict(by_role)

# => {'admin': ['Ada', 'Alan'], 'user': ['Grace']}


# -----------------------------------------------------------------------------
# 28.7 Finding the most frequent item
# -----------------------------------------------------------------------------

def most_frequent(items):
    counts = Counter(items)

    if not counts:
        return None

    return counts.most_common(1)[0][0]


most_frequent([3, 1, 2, 3, 4, 3, 2])

# => 3


most_frequent([])               # => None


# -----------------------------------------------------------------------------
# 28.8 Finding the second-largest distinct value
# -----------------------------------------------------------------------------

def second_largest(numbers):
    distinct = sorted(set(numbers), reverse=True)

    if len(distinct) < 2:
        return None

    return distinct[1]


second_largest([5, 5, 4, 3])    # => 4

second_largest([-5, -2, -3])    # => -3

second_largest([7, 7])          # => None

second_largest([])              # => None


# -----------------------------------------------------------------------------
# 28.9 Chunking a sequence
# -----------------------------------------------------------------------------

# Divide a sequence into groups containing up to three items.

numbers = list(range(10))

size = 3

chunks = [
    numbers[index:index + size]
    for index in range(0, len(numbers), size)
]

chunks

# => [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9]]


# Python 3.12 introduced itertools.batched.

from itertools import batched

list(batched(numbers, 3))

# => [(0, 1, 2), (3, 4, 5), (6, 7, 8), (9,)]


# Python 3.13 added strict=True.

# list(batched(numbers, 3, strict=True))

# ValueError because the final batch is incomplete.


# -----------------------------------------------------------------------------
# 28.10 Sliding windows
# -----------------------------------------------------------------------------

numbers = [1, 2, 3, 4, 5]

size = 3

windows = [
    numbers[index:index + size]
    for index in range(len(numbers) - size + 1)
]

windows

# => [[1, 2, 3], [2, 3, 4], [3, 4, 5]]


[sum(window) for window in windows]

# => [6, 9, 12]


# Adjacent windows share most of their contents.
# Reuse the previous sum by removing the outgoing item and adding
# the incoming item.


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


rolling_sums([4, 5], 1)        # => [4, 5]

rolling_sums([4, 5], 2)        # => [9]

rolling_sums([4, 5], 3)        # => []


# -----------------------------------------------------------------------------
# 28.11 Adjacent pairs
# -----------------------------------------------------------------------------

from itertools import pairwise

numbers = [10, 15, 12, 20]

list(pairwise(numbers))

# => [(10, 15), (15, 12), (12, 20)]


[b - a for a, b in pairwise(numbers)]

# => [5, -3, 8]


# Determine whether a sequence is already sorted.

all(a <= b for a, b in pairwise([1, 2, 2, 4]))

# => True


# -----------------------------------------------------------------------------
# 28.12 Flattening nested lists
# -----------------------------------------------------------------------------

matrix = [[1, 2], [3], [], [4, 5]]

[value for row in matrix for value in row]

# => [1, 2, 3, 4, 5]


from itertools import chain

list(chain.from_iterable(matrix))

# => [1, 2, 3, 4, 5]


# -----------------------------------------------------------------------------
# 28.13 Finding the first matching element
# -----------------------------------------------------------------------------

numbers = [1, 3, 7, 10, 12]

next((n for n in numbers if n % 2 == 0), None)

# => 10


next((n for n in numbers if n > 100), None)

# => None


# next() can stop as soon as the first matching value is produced.


# -----------------------------------------------------------------------------
# 28.14 Comparing dictionaries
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
# 28.15 Running totals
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
# 28.16 Balanced brackets
# -----------------------------------------------------------------------------

# A stack follows a last-in, first-out order.
#
# The most recently opened bracket must be closed first.

def balanced(text):
    closing = {
        ")": "(",
        "]": "[",
        "}": "{",
    }

    stack = []

    for character in text:
        if character in "([{":
            stack.append(character)

        elif character in closing:
            if not stack:
                return False

            if stack.pop() != closing[character]:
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
# 28.17 OBSERVATORY SEAT RESERVATIONS
# =============================================================================

# We can now extend the observatory example introduced in Part 1.
#
# The box office needs to
#
# Generate seat labels.
# Assign available seats.
# Prevent duplicate reservations.
# Maintain a first-in, first-out waiting list.
# Support cancellations.
# Promote waiting customers.
# Display a seating chart.
# Produce booking summaries.


# -----------------------------------------------------------------------------
# Generate the seating layout
# -----------------------------------------------------------------------------

rows = "ABC"

seats_per_row = 4

layout = [
    f"{row}{number}"
    for row in rows
    for number in range(1, seats_per_row + 1)
]

layout

# [
#     'A1', 'A2', 'A3', 'A4',
#     'B1', 'B2', 'B3', 'B4',
#     'C1', 'C2', 'C3', 'C4'
# ]


len(layout)                     # => 12


seat_ids = set(layout)

"A3" in seat_ids                # => True

"D1" in seat_ids                # => False


# -----------------------------------------------------------------------------
# Model the current reservations
# -----------------------------------------------------------------------------

booked = {
    "Ada": "A1",
    "Grace": "A2",
}

waiting = deque()

occupied = set(booked.values())

available = seat_ids - occupied

len(available)                  # => 10


# Find the first available seat according to the seating layout.

next(seat for seat in layout if seat in available)

# => 'A3'


# Reverse the mapping for seat-based lookup.

occupants = {
    seat: name
    for name, seat in booked.items()
}

occupants["A1"]                 # => 'Ada'


# -----------------------------------------------------------------------------
# Display a seating chart
# -----------------------------------------------------------------------------

def seating_chart(layout, booked, width):
    if width <= 0:
        raise ValueError("Width must be positive")

    occupied = set(booked.values())

    lines = []

    for index in range(0, len(layout), width):
        row = layout[index:index + width]

        cells = [
            "[XX]" if seat in occupied else f"[{seat}]"
            for seat in row
        ]

        lines.append(" ".join(cells))

    return "\n".join(lines)


print(seating_chart(layout, booked, 4))

# [XX] [XX] [A3] [A4]
# [B1] [B2] [B3] [B4]
# [C1] [C2] [C3] [C4]


# =============================================================================
# 28.18 RECOGNIZING STRUCTURED REQUESTS
# =============================================================================

# A request contains an action and a customer name.
#
# ("book", "Ada")
# ("cancel", "Ada")
#
# Below is a first look at structural pattern matching.
# Part 6 covers match and case comprehensively.


def parse_request(request):
    match request:
        case ["book", str() as name] if name.strip():
            return "book", name.strip()

        case ["cancel", str() as name] if name.strip():
            return "cancel", name.strip()

        case _:
            return None


parse_request(("book", " Ada "))

# => ('book', 'Ada')


parse_request(("cancel", "Grace"))

# => ('cancel', 'Grace')


parse_request(("book",))           # => None

parse_request(("book", ""))        # => None

parse_request(("book", 42))        # => None

parse_request(("unknown", "Ada"))  # => None


# The pattern checks the shape of the request.
#
# str() inside a pattern checks whether the supplied object is a string.
# The guard after if checks that useful text remains after stripping.
#
# case _ handles everything else.


# Combine the two successful patterns.

def parse_action(request):
    match request:
        case [("book" | "cancel") as action, str() as name] if name.strip():
            return action, name.strip()

        case _:
            return None


# =============================================================================
# 28.19 ASSIGNING, CANCELLING AND PROMOTING RESERVATIONS
# =============================================================================

# Each customer may hold one seat.
#
# booked stores confirmed reservations.
# waiting stores people who could not receive a seat.
# events records every operation and its outcome.


def process_bookings(layout, requests):
    if len(layout) != len(set(layout)):
        raise ValueError("Duplicate seat identifiers")

    booked = {}

    waiting = deque()

    events = []

    for request in requests:
        parsed = parse_action(request)

        if parsed is None:
            events.append(("invalid", request))
            continue

        action, name = parsed

        if action == "book":

            # A customer cannot book twice or join the queue twice.

            if name in booked or name in waiting:
                events.append(("duplicate", name))
                continue


            # Find the first unoccupied seat.

            occupied = set(booked.values())

            free_seat = next(
                (
                    seat
                    for seat in layout
                    if seat not in occupied
                ),
                None,
            )


            # Add the customer to the waiting list when full.

            if free_seat is None:
                waiting.append(name)

                events.append(("waiting", name))


            # Otherwise, assign the seat.

            else:
                booked[name] = free_seat

                events.append(("booked", name, free_seat))


        # Cancel an existing reservation.

        elif name in booked:
            seat = booked.pop(name)

            events.append(("cancelled", name, seat))


            # Give the released seat to the first waiting person.

            if waiting:
                promoted = waiting.popleft()

                booked[promoted] = seat

                events.append(("promoted", promoted, seat))


        # A waiting customer can also cancel.

        elif name in waiting:
            waiting.remove(name)

            events.append(("removed from waitlist", name))


        # The customer has no reservation and is not waiting.

        else:
            events.append(("unknown", name))


    return booked, list(waiting), events


# -----------------------------------------------------------------------------
# Follow a small example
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


# First request

booked, waiting, events = process_bookings(layout, requests[:1])

booked                          # => {'Mia': 'A1'}

waiting                         # => []


# Second request

booked, waiting, events = process_bookings(layout, requests[:2])

booked

# => {'Mia': 'A1', 'Noor': 'A2'}


# Third request

booked, waiting, events = process_bookings(layout, requests[:3])

waiting                         # => ['Ivy']


# The seating layout is full, so Ivy joins the queue.


# First five requests

booked, waiting, events = process_bookings(layout, requests[:5])

booked

# => {'Mia': 'A1', 'Noor': 'A2'}


waiting

# => ['Ivy', 'Leo']


# The second request from Ivy was recognized as a duplicate.


# Sixth request

booked, waiting, events = process_bookings(layout, requests[:6])

booked

# => {'Noor': 'A2', 'Ivy': 'A1'}


waiting                         # => ['Leo']


# Mia cancelled A1.
# Ivy received A1 because she was first in the waiting list.


# -----------------------------------------------------------------------------
# Process all requests
# -----------------------------------------------------------------------------

booked, waiting, events = process_bookings(layout, requests)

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


len(requests)                   # => 8

len(events)                     # => 9


# One cancellation produced two events.
#
# The original reservation was cancelled.
# A waiting customer was promoted.


# =============================================================================
# 28.20 VERIFYING THE RESERVATION RULES
# =============================================================================

# An invariant is a condition that must remain true throughout
# a process.


# Every assigned seat must belong to the seating layout.

set(booked.values()) <= set(layout)

# => True


# No seat may belong to two different people.

len(booked) == len(set(booked.values()))

# => True


# Nobody can be both confirmed and waiting.

set(booked).isdisjoint(waiting)

# => True


# Nobody should appear twice on the waiting list.

len(waiting) == len(set(waiting))

# => True


# A waiting list can exist only when all seats are occupied.

not waiting or len(booked) == len(layout)

# => True


# Collect these checks inside a reusable function.

def check_bookings(layout, booked, waiting):
    seats = list(booked.values())

    assert set(seats) <= set(layout)

    assert len(seats) == len(set(seats))

    assert set(booked).isdisjoint(waiting)

    assert len(waiting) == len(set(waiting))

    assert not waiting or len(booked) == len(layout)


# Check the state after every request.

for stop in range(len(requests) + 1):
    reserved, line, _ = process_bookings(layout, requests[:stop])

    check_bookings(layout, reserved, line)


# -----------------------------------------------------------------------------
# Booking summary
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
# Empty seating layout
# -----------------------------------------------------------------------------

booked, waiting, events = process_bookings(
    [],
    [("book", "Ada")],
)

booked                          # => {}

waiting                         # => ['Ada']


# No division-by-zero error occurs when generating the summary.

booking_summary([], booked, waiting)["occupancy"]

# => 0


# =============================================================================
# 28.21 APPLYING THE SAME IDEAS TO A LIBRARY
# =============================================================================

# The observatory manages individual seats.
#
# A library manages multiple copies of each book.
#
# Both systems have limited resources, recorded assignments,
# waiting lists and automatic promotions.
#
# This library uses the following rules.
#
# A member can borrow up to three books simultaneously.
# A member can hold only one copy of any particular title.
# Each title has an independent waiting list.
# A returned book goes to the next eligible waiting member.


def new_library():
    return {
        "books": {},
        "members": set(),
        "loans": {},
        "waiting": defaultdict(deque),
        "counts": Counter(),
    }


library = new_library()


# -----------------------------------------------------------------------------
# Registering members
# -----------------------------------------------------------------------------

def register_member(library, name):
    if not isinstance(name, str):
        return False

    name = name.strip()

    if not name:
        return False

    if name in library["members"]:
        return False

    library["members"].add(name)

    library["loans"][name] = set()

    return True


register_member(library, "Ada")         # => True

register_member(library, "Grace")       # => True

register_member(library, "Alan")        # => True

register_member(library, "Sam")         # => True

register_member(library, "Ada")         # => False


# -----------------------------------------------------------------------------
# Adding books
# -----------------------------------------------------------------------------

def add_book(library, book_id, title, copies):
    if not isinstance(book_id, str) or not book_id.strip():
        return False

    if not isinstance(title, str) or not title.strip():
        return False

    if type(copies) is not int or copies < 1:
        return False

    book_id = book_id.strip()

    if book_id in library["books"]:
        return False

    library["books"][book_id] = {
        "title": title.strip(),
        "copies": copies,
    }

    return True


add_book(library, "B001", "The Art of Programming", 3)

# => True


add_book(library, "B002", "Learning Algorithms", 2)

# => True


add_book(library, "B001", "Duplicate", 10)

# => False


add_book(library, "B003", "Invalid Copies", 0)

# => False


# -----------------------------------------------------------------------------
# Calculating availability
# -----------------------------------------------------------------------------

def available_copies(library, book_id):
    book = library["books"][book_id]

    borrowed = sum(
        book_id in books
        for books in library["loans"].values()
    )

    return book["copies"] - borrowed


def member_loans(library, member):
    return sorted(library["loans"][member])


available_copies(library, "B001")       # => 3

member_loans(library, "Ada")            # => []


# =============================================================================
# 28.22 BORROWING, RETURNING AND PROMOTING MEMBERS
# =============================================================================

# Every successful loan updates the member's holdings and the
# historical borrowing count.


def issue_copy(library, member, book_id):
    library["loans"][member].add(book_id)

    library["counts"][book_id] += 1


# The caller checks eligibility before using issue_copy().


def borrow_book(library, member, book_id):
    member = member.strip()

    book_id = book_id.strip()

    if member not in library["members"]:
        return "unknown member"

    if book_id not in library["books"]:
        return "unknown book"

    held = library["loans"][member]

    if book_id in held:
        return "already borrowed"

    queue = library["waiting"][book_id]

    if member in queue:
        return "already waiting"

    if len(held) >= 3:
        return "loan limit"

    if available_copies(library, book_id) == 0:
        queue.append(member)

        return "waiting"

    issue_copy(library, member, book_id)

    return "borrowed"


# -----------------------------------------------------------------------------
# Automatically promoting waiting members
# -----------------------------------------------------------------------------

# A member can be eligible when joining a queue and reach their
# three-book limit before a copy becomes available.
#
# This library allows temporarily ineligible members to keep their
# place while the next eligible member receives the available book.


def fill_waiting_lists(library):
    promotions = []

    for book_id, queue in library["waiting"].items():
        free = available_copies(library, book_id)

        if not free or not queue:
            continue

        for _ in range(len(queue)):
            member = queue.popleft()

            if free and len(library["loans"][member]) < 3:
                issue_copy(library, member, book_id)

                promotions.append((member, book_id))

                free -= 1

            else:
                queue.append(member)

    return promotions


# The loop examines each original queue entry once.
# Waiting members who remain ineligible retain their relative order.


def return_book(library, member, book_id):
    member = member.strip()

    book_id = book_id.strip()

    if book_id not in library["loans"].get(member, set()):
        return None

    library["loans"][member].remove(book_id)

    return fill_waiting_lists(library)


# -----------------------------------------------------------------------------
# Following a complete borrowing sequence
# -----------------------------------------------------------------------------

borrow_book(library, "Ada", "B001")

# => 'borrowed'


borrow_book(library, "Grace", "B001")

# => 'borrowed'


borrow_book(library, "Alan", "B001")

# => 'borrowed'


available_copies(library, "B001")

# => 0


# All three copies are currently borrowed.


borrow_book(library, "Sam", "B001")

# => 'waiting'


borrow_book(library, "Sam", "B001")

# => 'already waiting'


# Ada returns her copy.

return_book(library, "Ada", "B001")

# => [('Sam', 'B001')]


# Sam receives the returned copy.

member_loans(library, "Sam")

# => ['B001']


available_copies(library, "B001")

# => 0


# Repeating the return cannot create an additional copy.

return_book(library, "Ada", "B001")

# => None


# =============================================================================
# 28.23 SEARCHING AND REPORTING
# =============================================================================

def search_titles(library, query):
    needle = query.strip().casefold()

    return [
        book_id
        for book_id, book in library["books"].items()
        if needle in book["title"].casefold()
    ]


search_titles(library, "PROGRAMMING")

# => ['B001']


search_titles(library, "algo")

# => ['B002']


# -----------------------------------------------------------------------------
# Generate a library summary
# -----------------------------------------------------------------------------

def library_summary(library):
    total = sum(
        book["copies"]
        for book in library["books"].values()
    )

    borrowed = sum(
        len(books)
        for books in library["loans"].values()
    )

    return {
        "total": total,
        "available": total - borrowed,
        "borrowed": borrowed,
        "popular": library["counts"].most_common(3),
    }


report = library_summary(library)

report["total"]                 # => 5

report["available"]             # => 2

report["borrowed"]              # => 3

report["popular"]               # => [('B001', 4)]


# Three copies are currently borrowed.
# Four successful loans have occurred throughout the history.
#
# The sets of current loans answer the first question.
# The Counter preserves the historical information needed for
# the second question.


# =============================================================================
# 28.24 HOW THE COLLECTIONS WORK TOGETHER
# =============================================================================
#
# Library
#
#     books
#         |
#         +---- Dictionary
#         |
#         +---- Book ID -> title and number of copies
#
#     members
#         |
#         +---- Set
#         |
#         +---- Unique registered members
#
#     loans
#         |
#         +---- Dictionary containing sets
#         |
#         +---- Member -> currently borrowed book IDs
#
#     waiting
#         |
#         +---- defaultdict containing deques
#         |
#         +---- Book ID -> waiting members in arrival order
#
#     counts
#         |
#         +---- Counter
#         |
#         +---- Book ID -> historical number of loans
#
#
# Each collection represents a different relationship.
#
# Dictionaries provide lookups.
# Sets enforce uniqueness.
# Lists preserve ordered records.
# Tuples group related values.
# Deques maintain waiting lists.
# Counters preserve frequencies.
#
# Functions organize how the collections are accessed and modified.
#
# Explicit parameters indicate which information a function needs.
# Return values communicate the outcome.
# Validation prevents invalid operations from changing the state.
#
# The type of collection we choose determines which operations
# are easy to express and which constraints Python can help enforce.
#
#
# =============================================================================
# END OF PART 2 OF 8 — WORKING EFFECTIVELY WITH DATA AND FUNCTIONS
# =============================================================================
#
# PART 3 — PRACTICAL PYTHON PROGRAMMING
#
# Modules and packages
# Program organization
# Classes and objects
# Constructors and instance methods
# Introductory dataclasses
# Practical type annotations
# Exception handling
# Tracebacks and warnings
# Context managers
# Filesystem paths
# Text files and directories
# JSON and CSV processing
# Regular expressions
# Decimal arithmetic
# Dates, times and time zones
# Environment variables and configuration
# Command-line applications
# Logging and debugging
# Automated testing
#
# The observatory and library currently store their information
# in memory. Restarting the program loses that information.
#
# In Part 3, we will begin organizing these programs into reusable
# modules, representing records with classes, saving information
# to files and handling failures reliably.
#
# =============================================================================