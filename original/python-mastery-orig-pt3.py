# =============================================================================
# PYTHON IN SIX PARTS
# PART 3 OF 6 — FUNCTIONS, FUNCTIONAL PROGRAMMING, ITERATION AND MODULES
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
# 01. Function definitions and execution
# 02. Parameters, arguments and return values
# 03. Positional and keyword arguments
# 04. Default arguments
# 05. Positional-only and keyword-only parameters
# 06. *args and **kwargs
# 07. Argument unpacking and binding rules
# 08. Object references, mutation and side effects
# 09. Scope and the LEGB rule
# 10. global, nonlocal, globals() and locals()
# 11. Functions as first-class objects
# 12. Higher-order functions
# 13. Lambda expressions
# 14. Nested functions and closures
# 15. Recursion
# 16. Docstrings, annotations and introspection
# 17. Decorators
# 18. Parameterized and stacked decorators
# 19. Iterables and iterators
# 20. The iterator protocol
# 21. Generator functions
# 22. yield, return and yield from
# 23. Generator send(), throw() and close()
# 24. Lazy evaluation and processing pipelines
# 25. map(), filter() and reduce()
# 26. The operator module
# 27. The functools module
# 28. The itertools module
# 29. Modules and imports
# 30. Packages and namespaces
# 31. Import internals
# 32. Program entry points
# 33. Functional programming patterns
# 34. Complete streaming application project
# 35. Mastery exercises


# =============================================================================
# 1. FUNCTION DEFINITIONS AND EXECUTION
# =============================================================================

# A function packages reusable behavior under a name.

def greet():
    print("Hello!")


greet()                         # Hello!
greet()                         # Hello!
greet()                         # Hello!

# def creates a function object.
# Calling the function executes its body.

def example():
    print("Inside the function")


print("Before")
example()
print("After")

# Before
# Inside the function
# After


# -----------------------------------------------------------------------------
# 1.1 Function definition syntax
# -----------------------------------------------------------------------------

def function_name():
    statement = 42
    return statement


function_name()                 # => 42

# A function body must contain at least one statement.

def unfinished():
    pass


def also_unfinished():
    ...


unfinished()                    # => None
also_unfinished()               # => None

# ... evaluates the Ellipsis object and discards it here.

def return_ellipsis():
    return ...


return_ellipsis()               # => Ellipsis

# Single-line functions are legal.

def square(x): return x ** 2

square(5)                       # => 25

# Multiple simple statements can share a line.

def double(x): x *= 2; return x

double(5)                       # => 10


# -----------------------------------------------------------------------------
# 1.2 Function definitions are executable statements
# -----------------------------------------------------------------------------

def hello():
    return "First"


hello()                         # => 'First'

def hello():
    return "Second"


hello()                         # => 'Second'

# A later definition rebinds the name.

def greet():
    return "Original"


original = greet

def greet():
    return "Replacement"


greet()                         # => 'Replacement'
original()                      # => 'Original'

# Python does not automatically overload functions by parameter count.

def add(a, b):
    return a + b


def add(a, b, c):
    return a + b + c


add(1, 2, 3)                    # => 6

# add(1, 2)                     # TypeError


# -----------------------------------------------------------------------------
# 1.3 Conditional function definitions
# -----------------------------------------------------------------------------

language = "English"

if language == "English":
    def greeting():
        return "Hello"
else:
    def greeting():
        return "Bonjour"


greeting()                      # => 'Hello'

# A name must exist when execution reaches the call.

# unknown_function()            # NameError

# Names referenced inside function bodies are generally resolved
# when the body executes.

def first():
    return second()


def second():
    return 42


first()                         # => 42


# =============================================================================
# 2. PARAMETERS, ARGUMENTS AND RETURN VALUES
# =============================================================================

# Parameters are names in the definition.
# Arguments are values supplied during a call.

def greet(name):
    return f"Hello, {name}!"


greet("Ada")                    # => 'Hello, Ada!'
greet("Grace")                  # => 'Hello, Grace!'

# name is a parameter.
# "Ada" is an argument.


# -----------------------------------------------------------------------------
# 2.1 Multiple parameters
# -----------------------------------------------------------------------------

def multiply(a, b):
    return a * b


multiply(3, 4)                  # => 12
multiply(2.5, 4)                # => 10.0
multiply("Hi", 3)               # => 'HiHiHi'
multiply([1, 2], 2)             # => [1, 2, 1, 2]

# The operation determines which argument types work.

# multiply("A", "B")            # TypeError

# Missing and excess arguments

# multiply(5)                   # TypeError
# multiply(1, 2, 3)             # TypeError


# -----------------------------------------------------------------------------
# 2.2 Returning values
# -----------------------------------------------------------------------------

def add(a, b):
    return a + b


result = add(2, 3)

result                          # => 5
result * 10                     # => 50

add(add(1, 2), add(3, 4))       # => 10

# return immediately ends the current function call.

def example():
    return "Finished"
    print("Unreachable")


example()                       # => 'Finished'


# -----------------------------------------------------------------------------
# 2.3 Implicit and explicit None
# -----------------------------------------------------------------------------

def nothing():
    pass


def empty_return():
    return


def explicit_none():
    return None


nothing() is None               # => True
empty_return() is None          # => True
explicit_none() is None         # => True

# A function can return None on some execution paths.

def positive(number):
    if number > 0:
        return True


positive(5)                     # => True
positive(-5)                    # => None

# Returning the condition handles both outcomes.

def positive(number):
    return number > 0


positive(-5)                    # => False


# -----------------------------------------------------------------------------
# 2.4 Returning multiple values
# -----------------------------------------------------------------------------

def calculate(a, b):
    return a + b, a - b, a * b


calculate(10, 3)                # => (13, 7, 30)

total, difference, product = calculate(10, 3)

total                           # => 13
difference                      # => 7
product                         # => 30

# Multiple returned values are packed into a tuple.

type(calculate(10, 3))          # => <class 'tuple'>

def single_tuple(x):
    return x,


single_tuple(42)                # => (42,)

def divide(a, b):
    return divmod(a, b)


quotient, remainder = divide(17, 5)

quotient                        # => 3
remainder                       # => 2


# -----------------------------------------------------------------------------
# 2.5 Returning different data structures
# -----------------------------------------------------------------------------

def coordinates():
    return (10, 20)


def numbers():
    return [1, 2, 3]


def user():
    return {
        "name": "Ada",
        "age": 25,
    }


coordinates()[0]                # => 10
numbers()[-1]                   # => 3
user()["name"]                  # => 'Ada'


# -----------------------------------------------------------------------------
# 2.6 Early returns and guard clauses
# -----------------------------------------------------------------------------

def ticket_price(age):
    if age < 0:
        return None

    if age < 5:
        return 0

    if age < 18:
        return 750

    if age >= 65:
        return 900

    return 1250


ticket_price(-1)                # => None
ticket_price(3)                 # => 0
ticket_price(12)                # => 750
ticket_price(30)                # => 1250
ticket_price(70)                # => 900

# return exits the entire function, including nested loops.

def find_first_even(rows):
    for row in rows:
        for number in row:
            if number % 2 == 0:
                return number

    return None


find_first_even([[1, 3], [5, 8], [2]])

# => 8


# =============================================================================
# 3. POSITIONAL AND KEYWORD ARGUMENTS
# =============================================================================

def introduce(name, age, city):
    return f"{name}, {age}, {city}"


# Positional arguments bind from left to right.

introduce("Ada", 25, "London")

# => 'Ada, 25, London'

introduce("London", 25, "Ada")

# => 'London, 25, Ada'

# Keyword arguments bind by parameter name.

introduce(name="Ada", age=25, city="London")

# => 'Ada, 25, London'

introduce(city="London", name="Ada", age=25)

# => 'Ada, 25, London'

# Mixing positional and keyword arguments

introduce("Ada", age=25, city="London")

introduce("Ada", 25, city="London")

introduce("Ada", city="London", age=25)

# Invalid calls

# introduce(name="Ada", 25, "London")
# SyntaxError, ordinary positional argument after keyword argument.

# introduce("Ada", name="Grace", age=25, city="London")
# TypeError, multiple values for name.

# introduce("Ada", 25, country="UK")
# TypeError, unexpected keyword argument.

# introduce("Ada", 25)
# TypeError, missing city.

# introduce(name="Ada", name="Grace", age=25, city="London")
# SyntaxError, repeated explicit keyword.


# -----------------------------------------------------------------------------
# 3.1 Keyword argument names are case-sensitive
# -----------------------------------------------------------------------------

def greet(name):
    return name


greet(name="Ada")               # => 'Ada'

# greet(Name="Ada")             # TypeError


# -----------------------------------------------------------------------------
# 3.2 Multiline calls and definitions
# -----------------------------------------------------------------------------

def calculate_total(
    price,
    quantity,
    discount,
):
    return price * quantity - discount


calculate_total(
    price=100,
    quantity=3,
    discount=20,
)

# => 280


# =============================================================================
# 4. DEFAULT ARGUMENTS
# =============================================================================

def greet(name="Guest"):
    return f"Hello, {name}!"


greet()                         # => 'Hello, Guest!'
greet("Ada")                    # => 'Hello, Ada!'
greet(name="Grace")             # => 'Hello, Grace!'

# Supplying None explicitly overrides the default.

greet(None)                     # => 'Hello, None!'
greet("")                       # => 'Hello, !'


# -----------------------------------------------------------------------------
# 4.1 Multiple defaults
# -----------------------------------------------------------------------------

def power(base, exponent=2):
    return base ** exponent


power(5)                        # => 25
power(5, 3)                     # => 125
power(5, exponent=0)            # => 1

def connect(host, port=443, timeout=30):
    return host, port, timeout


connect("example.com")

# => ('example.com', 443, 30)

connect("example.com", 8080)

# => ('example.com', 8080, 30)

connect("example.com", timeout=10)

# => ('example.com', 443, 10)

# Required positional parameters cannot follow defaulted ones.

# def invalid(a=10, b):
#     pass
#
# SyntaxError


# -----------------------------------------------------------------------------
# 4.2 Defaults are evaluated when def executes
# -----------------------------------------------------------------------------

x = 10

def get_value(value=x):
    return value


x = 100

get_value()                     # => 10

# The default was evaluated when x was 10.

def announce():
    print("Evaluating default")
    return 42


def example(value=announce()):
    return value

# Evaluating default

example()                       # => 42
example()                       # => 42

# announce() is not called again by these calls.


# -----------------------------------------------------------------------------
# 4.3 The mutable default argument trap
# -----------------------------------------------------------------------------

def add_item(item, items=[]):
    items.append(item)
    return items


add_item("A")                   # => ['A']
add_item("B")                   # => ['A', 'B']
add_item("C")                   # => ['A', 'B', 'C']

# All three calls reused the same default list.

add_item.__defaults__

# => (['A', 'B', 'C'],)

# Create a new list inside the function instead.

def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items


add_item("A")                   # => ['A']
add_item("B")                   # => ['B']

existing = [1, 2]

add_item(3, existing)           # => [1, 2, 3]

existing                        # => [1, 2, 3]

# Avoid this replacement when an empty input list must be preserved.

def incorrect(item, items=None):
    items = items or []
    items.append(item)
    return items


original = []

incorrect(1, original)          # => [1]

original                        # => []

# The original empty list was falsey and got replaced.


# -----------------------------------------------------------------------------
# 4.4 Sentinel objects
# -----------------------------------------------------------------------------

# A sentinel distinguishes omission from an explicit None.

MISSING = object()

def describe(value=MISSING):
    if value is MISSING:
        return "omitted"

    if value is None:
        return "explicit None"

    return f"received {value}"


describe()                      # => 'omitted'
describe(None)                  # => 'explicit None'
describe(0)                     # => 'received 0'
describe(False)                 # => 'received False'

# Use identity to compare unique sentinel objects.

object() is object()            # => False


# =============================================================================
# 5. POSITIONAL-ONLY AND KEYWORD-ONLY PARAMETERS
# =============================================================================

# Python supports five parameter kinds.
#
# 1. Positional-only
# 2. Positional or keyword
# 3. Variable positional arguments
# 4. Keyword-only
# 5. Variable keyword arguments


# -----------------------------------------------------------------------------
# 5.1 Positional-only parameters — /
# -----------------------------------------------------------------------------

def divide(a, b, /):
    return a / b


divide(10, 2)                   # => 5.0

# divide(a=10, b=2)             # TypeError
# divide(10, b=2)               # TypeError

# Everything before / is positional-only.

def example(a, b, /, c):
    return a, b, c


example(1, 2, 3)                # => (1, 2, 3)
example(1, 2, c=3)              # => (1, 2, 3)

# example(a=1, b=2, c=3)        # TypeError

# Many built-ins use positional-only arguments.

len("Python")                   # => 6

# len(obj="Python")             # TypeError


# -----------------------------------------------------------------------------
# 5.2 Keyword-only parameters — *
# -----------------------------------------------------------------------------

def create_user(name, *, active=True, admin=False):
    return name, active, admin


create_user("Ada")

# => ('Ada', True, False)

create_user("Ada", admin=True)

# => ('Ada', True, True)

create_user("Ada", active=False, admin=True)

# => ('Ada', False, True)

# create_user("Ada", False, True)
# TypeError


# -----------------------------------------------------------------------------
# 5.3 Required keyword-only parameters
# -----------------------------------------------------------------------------

def connect(host, *, port):
    return host, port


connect("localhost", port=8000)

# => ('localhost', 8000)

# connect("localhost")          # TypeError
# connect("localhost", 8000)    # TypeError

# Required keyword-only parameters can follow optional ones.

def configure(*, debug=False, filename):
    return debug, filename


configure(filename="data.txt")

# => (False, 'data.txt')


# -----------------------------------------------------------------------------
# 5.4 Combining / and *
# -----------------------------------------------------------------------------

def example(a, b, /, c, d=4, *, e, f=6):
    return a, b, c, d, e, f


example(1, 2, 3, e=5)

# => (1, 2, 3, 4, 5, 6)

example(1, 2, c=3, e=5)

# => (1, 2, 3, 4, 5, 6)

example(1, 2, 3, 40, e=50, f=60)

# => (1, 2, 3, 40, 50, 60)

# a, b     Positional-only
# c, d     Positional or keyword
# e, f     Keyword-only


# -----------------------------------------------------------------------------
# 5.5 Signature syntax restrictions
# -----------------------------------------------------------------------------

# def f(/, a): pass
# SyntaxError, / requires a preceding positional parameter.

# def f(a, /, b, /): pass
# SyntaxError, / can appear only once.

# def f(*, /, a): pass
# SyntaxError, / must precede *.

# def f(a, *): pass
# SyntaxError, a bare * requires named keyword-only parameters.

# def f(a=1, /, b): pass
# SyntaxError, required positional parameter after a default.

# def f(a, a): pass
# SyntaxError, duplicate parameter name.

# def f((x, y)): pass
# SyntaxError, tuple parameters are unsupported.

def coordinates(point):
    x, y = point
    return x + y


coordinates((10, 20))           # => 30


# =============================================================================
# 6. VARIABLE-LENGTH ARGUMENTS
# =============================================================================

# -----------------------------------------------------------------------------
# 6.1 *args
# -----------------------------------------------------------------------------

# *args collects additional positional arguments into a tuple.

def show_args(*args):
    return args


show_args()                     # => ()
show_args(1)                    # => (1,)
show_args(1, 2, 3)              # => (1, 2, 3)
show_args("A", True, None)       # => ('A', True, None)

type(show_args(1, 2))           # => <class 'tuple'>

def total(*numbers):
    return sum(numbers)


total()                         # => 0
total(5)                        # => 5
total(1, 2, 3, 4)               # => 10

# args is a naming convention. The star determines behavior.

def first_and_rest(first, *remaining):
    return first, remaining


first_and_rest(1, 2, 3)

# => (1, (2, 3))

first_and_rest(1)

# => (1, ())


# -----------------------------------------------------------------------------
# 6.2 Parameters following *args are keyword-only
# -----------------------------------------------------------------------------

def calculate(*numbers, multiplier=1):
    return sum(numbers) * multiplier


calculate(1, 2, 3)                      # => 6
calculate(1, 2, 3, multiplier=10)       # => 60

calculate(1, 2, 3, 10)                  # => 16

# The final positional 10 belongs to numbers.

def report(*values, title):
    return title, values


report(1, 2, 3, title="Scores")

# => ('Scores', (1, 2, 3))

# report(1, 2, 3)                       # TypeError


# -----------------------------------------------------------------------------
# 6.3 **kwargs
# -----------------------------------------------------------------------------

# **kwargs collects additional keyword arguments into a dictionary.

def show_kwargs(**kwargs):
    return kwargs


show_kwargs()                           # => {}

show_kwargs(name="Ada", age=25)

# => {'name': 'Ada', 'age': 25}

show_kwargs(x=1, y=2, z=3)

# => {'x': 1, 'y': 2, 'z': 3}

# Keyword insertion order is preserved.

def keyword_order(**kwargs):
    return list(kwargs)


keyword_order(z=3, a=1, b=2)

# => ['z', 'a', 'b']

# Named parameters are consumed before remaining keywords enter kwargs.

def user(name, **details):
    return name, details


user("Ada", age=25, city="London")

# => ('Ada', {'age': 25, 'city': 'London'})


# -----------------------------------------------------------------------------
# 6.4 Combining *args and **kwargs
# -----------------------------------------------------------------------------

def inspect_call(*args, **kwargs):
    return args, kwargs


inspect_call()

# => ((), {})

inspect_call(1, 2, 3)

# => ((1, 2, 3), {})

inspect_call(a=1, b=2)

# => ((), {'a': 1, 'b': 2})

inspect_call(1, 2, name="Ada", active=True)

# => ((1, 2), {'name': 'Ada', 'active': True})


# -----------------------------------------------------------------------------
# 6.5 Complete function signature
# -----------------------------------------------------------------------------

def complete(
    a,
    /,
    b,
    c=30,
    *args,
    d,
    e=50,
    **kwargs,
):
    return a, b, c, args, d, e, kwargs


complete(1, 2, d=4)

# => (1, 2, 30, (), 4, 50, {})

complete(1, 2, 3, 100, 200, d=4, e=5, x=9)

# => (1, 2, 3, (100, 200), 4, 5, {'x': 9})

complete(1, b=2, d=4, city="London")

# => (1, 2, 30, (), 4, 50, {'city': 'London'})

# a          Positional-only
# b, c       Positional or keyword
# args       Remaining positional arguments
# d, e       Keyword-only
# kwargs     Remaining keyword arguments

# **kwargs must be the final parameter.

# def f(**kwargs, x): pass       # SyntaxError
# def f(*args, *more): pass      # SyntaxError
# def f(*args=()): pass          # SyntaxError
# def f(**kwargs={}): pass       # SyntaxError
# def f(*, **kwargs): pass       # SyntaxError


# -----------------------------------------------------------------------------
# 6.6 Positional-only names inside **kwargs
# -----------------------------------------------------------------------------

def example(name, /, **kwargs):
    return name, kwargs


example("Ada", name="Grace")

# => ('Ada', {'name': 'Grace'})

# The keyword name cannot bind the positional-only parameter.
# It is therefore collected in kwargs.

def ordinary(name, **kwargs):
    return name, kwargs


# ordinary("Ada", name="Grace")  # TypeError


# =============================================================================
# 7. ARGUMENT UNPACKING AND BINDING
# =============================================================================

# * expands an iterable into positional arguments.
# ** expands a mapping into keyword arguments.

def add(a, b, c):
    return a + b + c


numbers = [1, 2, 3]

add(*numbers)                   # => 6

add(*(1, 2, 3))                 # => 6

add(*range(1, 4))               # => 6

add(*"ABC")                     # => 'ABC'

# add(*[1, 2])                  # TypeError
# add(*[1, 2, 3, 4])            # TypeError

arguments = {"a": 1, "b": 2, "c": 3}

add(**arguments)                # => 6

# * on a dictionary supplies its keys.

add(*arguments)                 # => 'abc'


# -----------------------------------------------------------------------------
# 7.1 Multiple unpackings
# -----------------------------------------------------------------------------

def collect(*args, **kwargs):
    return args, kwargs


collect(*[1, 2], *[3, 4])

# => ((1, 2, 3, 4), {})

collect(0, *[1, 2], 3, *[4, 5])

# => ((0, 1, 2, 3, 4, 5), {})

collect(**{"a": 1}, **{"b": 2})

# => ((), {'a': 1, 'b': 2})

collect(1, *[2, 3], x=4, **{"y": 5})

# => ((1, 2, 3), {'x': 4, 'y': 5})

collect(**{"a": 1}, b=2)

# => ((), {'a': 1, 'b': 2})

# collect(**{"a": 1}, *[2, 3])
# SyntaxError, iterable unpacking follows keyword unpacking.


# -----------------------------------------------------------------------------
# 7.2 Duplicate keys
# -----------------------------------------------------------------------------

a = {"x": 1}
b = {"x": 2}

{**a, **b}                      # => {'x': 2}

# collect(**a, **b)             # TypeError, duplicate keyword x
# collect(x=1, **b)             # TypeError

# Dictionary displays keep the last duplicate value.
# Function calls reject duplicate keyword arguments.


# -----------------------------------------------------------------------------
# 7.3 Keyword names supplied through mappings
# -----------------------------------------------------------------------------

def receive(**kwargs):
    return kwargs


receive(**{"first-name": "Ada"})

# => {'first-name': 'Ada'}

receive(**{"class": "Python"})

# => {'class': 'Python'}

receive(**{"": 42})

# => {'': 42}

# Keys supplied through ** must be strings.

# receive(**{1: "Ada"})         # TypeError
# receive(**[("x", 1)])         # TypeError

# receive(first-name="Ada")     # SyntaxError
# receive(class="Python")       # SyntaxError


# -----------------------------------------------------------------------------
# 7.4 Argument evaluation order
# -----------------------------------------------------------------------------

def mark(value):
    print(value)
    return value


def pair(a, b):
    return a, b


pair(mark("A"), mark("B"))

# A
# B
# => ('A', 'B')

pair(b=mark("B"), a=mark("A"))

# B
# A
# => ('A', 'B')

# Starred positional arguments can appear after explicit keywords.

pair(b=2, *(1,))

# => (1, 2)

pair(b=mark("B"), *[mark("A")])

# A
# B
# => ('A', 'B')

# The positional expansion is processed first.

# pair(a=2, *(1,))              # TypeError


# -----------------------------------------------------------------------------
# 7.5 Forwarding arguments
# -----------------------------------------------------------------------------

def execute(function, *args, **kwargs):
    return function(*args, **kwargs)


execute(pow, 2, 5)              # => 32

execute(round, 3.14159, 2)      # => 3.14

execute(sorted, [3, 1, 2], reverse=True)

# => [3, 2, 1]


# =============================================================================
# 8. OBJECT REFERENCES, MUTATION AND SIDE EFFECTS
# =============================================================================

# Arguments bind local parameter names to the supplied objects.

def increment(number):
    number += 1
    return number


x = 10

increment(x)                    # => 11
x                               # => 10

# Rebinding number did not rebind x.


# -----------------------------------------------------------------------------
# 8.1 Mutating an argument
# -----------------------------------------------------------------------------

def append_item(items):
    items.append("New")


data = ["Old"]

append_item(data)

data                            # => ['Old', 'New']


# -----------------------------------------------------------------------------
# 8.2 Rebinding an argument
# -----------------------------------------------------------------------------

def replace(items):
    items = [100, 200]
    return items


data = [1, 2]

replace(data)                   # => [100, 200]
data                            # => [1, 2]


# -----------------------------------------------------------------------------
# 8.3 Augmented assignment
# -----------------------------------------------------------------------------

def add_value(items):
    items += [3]


data = [1, 2]

add_value(data)

data                            # => [1, 2, 3]

def add_value(items):
    items = items + [3]
    return items


data = [1, 2]

add_value(data)                 # => [1, 2, 3]
data                            # => [1, 2]


# -----------------------------------------------------------------------------
# 8.4 Avoiding accidental mutation
# -----------------------------------------------------------------------------

def sorted_copy(numbers):
    return sorted(numbers)


numbers = [3, 1, 2]

sorted_copy(numbers)            # => [1, 2, 3]
numbers                         # => [3, 1, 2]

def add_without_mutating(items, item):
    return [*items, item]


a = [1, 2]

b = add_without_mutating(a, 3)

a                               # => [1, 2]
b                               # => [1, 2, 3]


# -----------------------------------------------------------------------------
# 8.5 Pure functions and side effects
# -----------------------------------------------------------------------------

# A pure function's result depends on its inputs and has no side effects.

def square(x):
    return x * x


square(5)                       # => 25

# Side effects include printing, mutation and external I/O.

def print_square(x):
    print(x * x)


def append_square(items, x):
    items.append(x * x)


# Separating computation from effects simplifies reuse and testing.

def calculate_total(prices):
    return sum(prices)


def display_total(prices):
    total = calculate_total(prices)
    print(f"Total ${total:.2f}")


calculate_total([10, 20, 30])   # => 60
display_total([10, 20, 30])     # Total $60.00


# =============================================================================
# 9. SCOPE AND THE LEGB RULE
# =============================================================================

# A namespace associates names with objects.
# Scope determines where Python searches for a name.
#
# L — Local
# E — Enclosing function
# G — Global module
# B — Built-ins


# -----------------------------------------------------------------------------
# 9.1 Local scope
# -----------------------------------------------------------------------------

def calculate():
    local_value = 42
    return local_value


calculate()                     # => 42

# local_value                   # NameError

# Each call has a separate local namespace.

def example():
    x = 0
    x += 1
    return x


example()                       # => 1
example()                       # => 1
example()                       # => 1


# -----------------------------------------------------------------------------
# 9.2 Global scope
# -----------------------------------------------------------------------------

tax_rate = 0.2

def calculate_tax(price):
    return price * tax_rate


calculate_tax(100)              # => 20.0

tax_rate = 0.3

calculate_tax(100)              # => 30.0

# Globals are looked up when the body executes.


# -----------------------------------------------------------------------------
# 9.3 Local variables shadow global variables
# -----------------------------------------------------------------------------

x = "global"

def example():
    x = "local"
    return x


example()                       # => 'local'
x                               # => 'global'


# -----------------------------------------------------------------------------
# 9.4 Enclosing scope
# -----------------------------------------------------------------------------

x = "global"

def outer():
    x = "enclosing"

    def inner():
        return x

    return inner()


outer()                         # => 'enclosing'

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        return x

    return inner()


outer()                         # => 'local'


# -----------------------------------------------------------------------------
# 9.5 Built-in scope
# -----------------------------------------------------------------------------

len("Python")                   # => 6

import builtins

builtins.len("Python")          # => 6

def example():
    len = 100

    return len, builtins.len("Python")


example()                       # => (100, 6)

# Built-ins can be shadowed by local or global names.


# -----------------------------------------------------------------------------
# 9.6 LEGB demonstrated
# -----------------------------------------------------------------------------

value = "global"

def outer():
    value = "enclosing"

    def inner():
        value = "local"

        print(value)
        print(len("Python"))

    inner()


outer()

# local
# 6


# -----------------------------------------------------------------------------
# 9.7 UnboundLocalError
# -----------------------------------------------------------------------------

x = 10

def broken():
    print(x)
    x = 20


# broken()
# UnboundLocalError

# Assignment anywhere in the function generally makes x local
# throughout that function.

def also_broken():
    x += 1
    return x


# also_broken()                 # UnboundLocalError

def conditional_assignment(condition):
    if condition:
        result = 100

    return result


conditional_assignment(True)    # => 100

# conditional_assignment(False)  # UnboundLocalError

# The following also bind names locally.

def example():
    for item in [1, 2]:
        pass

    import math

    def nested():
        pass

    return item, math.pi, nested


# Parameters, imports, assignments, loop targets and function definitions
# all participate in local name binding.


# -----------------------------------------------------------------------------
# 9.8 Read versus rebind
# -----------------------------------------------------------------------------

items = []

def add_item(item):
    items.append(item)


add_item("A")

items                           # => ['A']

# Calling append mutates the existing list.

def broken():
    items += ["B"]


# broken()                      # UnboundLocalError

# += also performs an assignment to items.


# =============================================================================
# 10. GLOBAL, NONLOCAL AND NAMESPACE INSPECTION
# =============================================================================

# -----------------------------------------------------------------------------
# 10.1 global
# -----------------------------------------------------------------------------

counter = 0

def increment():
    global counter

    counter += 1
    return counter


increment()                     # => 1
increment()                     # => 2

counter                         # => 2

# global refers to the function's defining module.

def create_global():
    global created_later
    created_later = 42


create_global()

created_later                   # => 42

# A global declaration must precede uses or assignments in that block.

# def invalid():
#     print(x)
#     global x
#
# SyntaxError

# A parameter cannot simultaneously be global.

# def invalid(x):
#     global x
#
# SyntaxError


# -----------------------------------------------------------------------------
# 10.2 nonlocal
# -----------------------------------------------------------------------------

def outer():
    counter = 0

    def increment():
        nonlocal counter

        counter += 1
        return counter

    increment()
    increment()

    return counter


outer()                         # => 2

# nonlocal finds an existing binding in an enclosing function.

def outer():
    x = "outer"

    def middle():
        x = "middle"

        def inner():
            nonlocal x
            x = "changed"

        inner()

        return x

    return middle(), x


outer()                         # => ('changed', 'outer')

# The nearest enclosing function binding wins.

# nonlocal missing              # SyntaxError at module level

# def invalid():
#     nonlocal missing
#
# SyntaxError if no enclosing function binds missing.


# -----------------------------------------------------------------------------
# 10.3 globals()
# -----------------------------------------------------------------------------

course = "Python"

globals()["course"]             # => 'Python'

"course" in globals()           # => True

globals()["created"] = 123

created                         # => 123

# globals() returns the module's actual global namespace.

def example():
    return globals()["course"]


example()                       # => 'Python'


# -----------------------------------------------------------------------------
# 10.4 locals()
# -----------------------------------------------------------------------------

def inspect_locals(a, b):
    total = a + b
    return locals()


inspect_locals(2, 3)

# => {'a': 2, 'b': 3, 'total': 5}

# At ordinary module level, locals() and globals() are the same mapping.

locals() is globals()            # => True

# In optimized function scopes, Python 3.13+ returns fresh snapshots.

def inspect_snapshot():
    x = 10

    snapshot = locals()
    snapshot["x"] = 100

    return x, locals()["x"]


inspect_snapshot()              # => (10, 10)

# Modifying a locals() snapshot does not reassign function locals.

def compare_namespaces():
    return locals() is globals()


compare_namespaces()            # => False


# =============================================================================
# 11. FUNCTIONS AS FIRST-CLASS OBJECTS
# =============================================================================

# Functions can be assigned, stored, passed and returned.

def square(x):
    return x ** 2


type(square)                    # => <class 'function'>

square                          # The function object
square(5)                       # => 25

alias = square

alias(5)                        # => 25
alias is square                 # => True

square.__name__                 # => 'square'
alias.__name__                  # => 'square'


# -----------------------------------------------------------------------------
# 11.1 callable()
# -----------------------------------------------------------------------------

callable(square)                # => True
callable(print)                 # => True
callable(len)                   # => True
callable(int)                   # => True
callable(str.upper)             # => True

callable(42)                    # => False
callable("Hello")               # => False
callable([])                    # => False
callable(None)                  # => False

# callable() does not guarantee any particular call will succeed.

callable(square)                # => True

# square()                      # TypeError


# -----------------------------------------------------------------------------
# 11.2 Functions inside collections
# -----------------------------------------------------------------------------

def double(x):
    return x * 2


def triple(x):
    return x * 3


functions = [double, triple, square]

[function(5) for function in functions]

# => [10, 15, 25]

operations = {
    "double": double,
    "triple": triple,
    "square": square,
}

operations["double"](10)        # => 20
operations["square"](10)        # => 100


# -----------------------------------------------------------------------------
# 11.3 Function dispatch tables
# -----------------------------------------------------------------------------

import operator

operations = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "**": operator.pow,
}

def calculate(a, symbol, b):
    operation = operations.get(symbol)

    if operation is None:
        raise ValueError(f"Unknown operator {symbol}")

    return operation(a, b)


calculate(10, "+", 5)           # => 15
calculate(10, "*", 5)           # => 50
calculate(2, "**", 10)          # => 1024

# calculate(5, "/", 0)          # ZeroDivisionError

# A dispatch table can replace long chains of operation-selection branches.


# =============================================================================
# 12. HIGHER-ORDER FUNCTIONS
# =============================================================================

# Higher-order functions accept functions, return functions, or both.


# -----------------------------------------------------------------------------
# 12.1 Passing a function
# -----------------------------------------------------------------------------

def apply(function, value):
    return function(value)


apply(abs, -10)                 # => 10
apply(str.upper, "hello")       # => 'HELLO'
apply(len, [1, 2, 3])           # => 3

def apply_twice(function, value):
    return function(function(value))


apply_twice(double, 5)          # => 20
apply_twice(square, 3)          # => 81


# -----------------------------------------------------------------------------
# 12.2 Transforming collections
# -----------------------------------------------------------------------------

def transform(function, items):
    result = []

    for item in items:
        result.append(function(item))

    return result


transform(square, [1, 2, 3, 4])

# => [1, 4, 9, 16]

transform(str.upper, ["hello", "world"])

# => ['HELLO', 'WORLD']

def transform(function, items):
    return [function(item) for item in items]


# -----------------------------------------------------------------------------
# 12.3 Predicates
# -----------------------------------------------------------------------------

# A predicate is a function used as a truth test.

def is_even(number):
    return number % 2 == 0


def select(predicate, items):
    return [item for item in items if predicate(item)]


select(is_even, range(10))

# => [0, 2, 4, 6, 8]

select(str.isalpha, ["abc", "123", "Hello", "A1"])

# => ['abc', 'Hello']


# -----------------------------------------------------------------------------
# 12.4 Returning a function
# -----------------------------------------------------------------------------

def select_operation(name):
    if name == "double":
        return double

    if name == "square":
        return square

    raise ValueError("Unknown operation")


operation = select_operation("square")

operation(5)                    # => 25

select_operation("double")(7)   # => 14


# -----------------------------------------------------------------------------
# 12.5 Function composition
# -----------------------------------------------------------------------------

def compose(f, g):
    def combined(value):
        return f(g(value))

    return combined


double_then_square = compose(square, double)

double_then_square(3)           # => 36

square_then_double = compose(double, square)

square_then_double(3)           # => 18

normalize = compose(str.casefold, str.strip)

normalize("  HELLO  ")          # => 'hello'


# =============================================================================
# 13. LAMBDA EXPRESSIONS
# =============================================================================

# lambda parameters: expression

square = lambda x: x ** 2

square(5)                       # => 25

# Equivalent named function

def square(x):
    return x ** 2


# Multiple parameters

add = lambda a, b: a + b

add(2, 3)                       # => 5

# No parameters

answer = lambda: 42

answer()                        # => 42

# Default parameters

power = lambda x, exponent=2: x ** exponent

power(3)                        # => 9
power(3, 3)                     # => 27

# Variable arguments

total = lambda *args: sum(args)

total(1, 2, 3)                  # => 6

# Keyword-only parameters

scale = lambda x, *, factor=2: x * factor

scale(5, factor=3)              # => 15

# Positional-only parameters

add = lambda a, b, /: a + b

add(2, 3)                       # => 5

# Immediately invoked lambda

(lambda x: x * 10)(5)           # => 50

# Conditional expression

classify = lambda x: "even" if x % 2 == 0 else "odd"

classify(7)                     # => 'odd'

# Return a tuple

coordinates = lambda x: (x, x ** 2)

coordinates(3)                  # => (3, 9)


# -----------------------------------------------------------------------------
# 13.1 Lambdas as arguments
# -----------------------------------------------------------------------------

numbers = [5, -10, 3, -2]

sorted(numbers, key=lambda x: abs(x))

# => [-2, 3, 5, -10]

students = [
    {"name": "Grace", "grade": 90},
    {"name": "Ada", "grade": 90},
    {"name": "Alan", "grade": 85},
]

sorted(students, key=lambda s: (-s["grade"], s["name"]))

# => [
#     {'name': 'Ada', 'grade': 90},
#     {'name': 'Grace', 'grade': 90},
#     {'name': 'Alan', 'grade': 85},
# ]

max(students, key=lambda s: s["grade"])["name"]

# => 'Grace', the first maximum


# -----------------------------------------------------------------------------
# 13.2 Lambda restrictions
# -----------------------------------------------------------------------------

# Lambda bodies contain one expression.

# lambda x: return x              # SyntaxError
# lambda x: x = 10                # SyntaxError
# lambda x: if x: print(x)        # SyntaxError
# lambda x: for i in x: print(i)  # SyntaxError

# Ordinary assignment statements are forbidden.
# Parenthesized assignment expressions are possible.

(lambda x: (y := x + 1))(5)      # => 6

# Lambda parameters cannot use annotation syntax.

# lambda x: int: x + 1           # SyntaxError

# Comprehensions are expressions.

(lambda values: [x ** 2 for x in values])([1, 2, 3])

# => [1, 4, 9]

# Lambda has low precedence.

f = lambda x: x + 1 if x > 0 else 0

f(-5)                           # => 0

# Named def functions are generally clearer for reusable behavior.


# =============================================================================
# 14. NESTED FUNCTIONS AND CLOSURES
# =============================================================================

# -----------------------------------------------------------------------------
# 14.1 Nested functions
# -----------------------------------------------------------------------------

def outer():
    def inner():
        return "Inside"

    return inner()


outer()                         # => 'Inside'

# inner()                       # NameError outside outer


# -----------------------------------------------------------------------------
# 14.2 Closures
# -----------------------------------------------------------------------------

# A closure retains access to bindings from an enclosing function.

def make_multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)

double(10)                      # => 20
triple(10)                      # => 30

make_multiplier(5)(4)           # => 20

# The enclosing function has returned, but factor remains accessible.

double.__name__                 # => 'multiply'
double.__code__.co_freevars     # => ('factor',)

double.__closure__[0].cell_contents

# => 2


# -----------------------------------------------------------------------------
# 14.3 Stateful closures
# -----------------------------------------------------------------------------

def make_counter(start=0):
    value = start

    def increment():
        nonlocal value
        value += 1
        return value

    return increment


counter = make_counter()

counter()                       # => 1
counter()                       # => 2
counter()                       # => 3

another = make_counter(100)

another()                       # => 101
counter()                       # => 4

# Each call to make_counter creates an independent enclosing scope.


# -----------------------------------------------------------------------------
# 14.4 Multiple functions sharing a closure
# -----------------------------------------------------------------------------

def make_account(initial_balance=0):
    balance = initial_balance

    def deposit(amount):
        nonlocal balance

        if amount <= 0:
            raise ValueError("Deposit must be positive")

        balance += amount
        return balance

    def withdraw(amount):
        nonlocal balance

        if amount <= 0 or amount > balance:
            raise ValueError("Invalid withdrawal")

        balance -= amount
        return balance

    def current_balance():
        return balance

    return deposit, withdraw, current_balance


deposit, withdraw, balance = make_account(100)

deposit(50)                     # => 150
withdraw(30)                    # => 120
balance()                       # => 120


# -----------------------------------------------------------------------------
# 14.5 Late binding
# -----------------------------------------------------------------------------

functions = [lambda: i for i in range(3)]

[function() for function in functions]

# => [2, 2, 2]

# All three functions look up the same final binding of i.

# Solution 1 — capture the current value as a default argument.

functions = [lambda i=i: i for i in range(3)]

[function() for function in functions]

# => [0, 1, 2]

# Solution 2 — create a separate closure for each value.

def capture(value):
    def get():
        return value

    return get


functions = [capture(i) for i in range(3)]

[function() for function in functions]

# => [0, 1, 2]

# Defaults capture object references, including mutable objects.

items = [1, 2]

get_items = lambda items=items: items

items.append(3)

get_items()                     # => [1, 2, 3]


# -----------------------------------------------------------------------------
# 14.6 Closure factories
# -----------------------------------------------------------------------------

def minimum_length(length):
    def valid(text):
        return len(text) >= length

    return valid


at_least_three = minimum_length(3)
at_least_eight = minimum_length(8)

at_least_three("Python")        # => True
at_least_eight("Python")        # => False

def make_discount(percent):
    def apply(price):
        return price * (100 - percent) / 100

    return apply


ten_percent_off = make_discount(10)

ten_percent_off(200)            # => 180.0


# =============================================================================
# 15. RECURSION
# =============================================================================

# Recursion occurs when a function calls itself.
# A terminating recursive algorithm needs a reachable base case.


# -----------------------------------------------------------------------------
# 15.1 Countdown
# -----------------------------------------------------------------------------

def countdown(n):
    if n <= 0:
        print("Done")
        return

    print(n)
    countdown(n - 1)


countdown(3)

# 3
# 2
# 1
# Done


# -----------------------------------------------------------------------------
# 15.2 Recursive factorial
# -----------------------------------------------------------------------------

def factorial(n):
    if n < 0:
        raise ValueError("Expected a nonnegative integer")

    if n <= 1:
        return 1

    return n * factorial(n - 1)


factorial(0)                    # => 1
factorial(1)                    # => 1
factorial(5)                    # => 120

# factorial(5)
# 5 * factorial(4)
# 5 * 4 * factorial(3)
# 5 * 4 * 3 * factorial(2)
# 5 * 4 * 3 * 2 * factorial(1)
# 5 * 4 * 3 * 2 * 1
# 120

# Iterative equivalent

def factorial_iterative(n):
    if n < 0:
        raise ValueError("Expected a nonnegative integer")

    result = 1

    for number in range(2, n + 1):
        result *= number

    return result


factorial_iterative(5)          # => 120


# -----------------------------------------------------------------------------
# 15.3 Recursive sum
# -----------------------------------------------------------------------------

def recursive_sum(values, index=0):
    if index == len(values):
        return 0

    return values[index] + recursive_sum(values, index + 1)


recursive_sum([1, 2, 3, 4])     # => 10
recursive_sum([])               # => 0

# Passing an index avoids allocating a new slice at every call.


# -----------------------------------------------------------------------------
# 15.4 Recursive binary search
# -----------------------------------------------------------------------------

def binary_search(items, target, left=0, right=None):
    if right is None:
        right = len(items) - 1

    if left > right:
        return None

    middle = (left + right) // 2

    if items[middle] == target:
        return middle

    if items[middle] < target:
        return binary_search(items, target, middle + 1, right)

    return binary_search(items, target, left, middle - 1)


binary_search([1, 3, 5, 7, 9], 7)    # => 3
binary_search([1, 3, 5, 7, 9], 6)    # => None


# -----------------------------------------------------------------------------
# 15.5 Recursive Fibonacci
# -----------------------------------------------------------------------------

def fibonacci(n):
    if n < 0:
        raise ValueError("Expected a nonnegative integer")

    if n < 2:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


[fibonacci(n) for n in range(10)]

# => [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

# This implementation repeatedly calculates the same values.
# Its running time grows exponentially.

def fibonacci_iterative(n):
    if n < 0:
        raise ValueError("Expected a nonnegative integer")

    a, b = 0, 1

    for _ in range(n):
        a, b = b, a + b

    return a


fibonacci_iterative(10)         # => 55


# -----------------------------------------------------------------------------
# 15.6 Mutual recursion
# -----------------------------------------------------------------------------

def is_even(n):
    if n == 0:
        return True

    return is_odd(abs(n) - 1)


def is_odd(n):
    if n == 0:
        return False

    return is_even(abs(n) - 1)


is_even(10)                     # => True
is_odd(7)                       # => True


# -----------------------------------------------------------------------------
# 15.7 Recursive tree traversal
# -----------------------------------------------------------------------------

tree = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": [],
}

def traverse(tree, node):
    print(node)

    for child in tree.get(node, []):
        traverse(tree, child)


traverse(tree, "A")

# A
# B
# D
# E
# C
# F

# This example assumes an acyclic tree.


# -----------------------------------------------------------------------------
# 15.8 Recursion limits
# -----------------------------------------------------------------------------

import sys

sys.getrecursionlimit()         # Implementation/configuration-dependent

def infinite():
    return infinite()


# infinite()                    # RecursionError

# Python does not generally optimize tail-recursive calls away.
# Use iteration when input depth can become very large.


# =============================================================================
# 16. DOCSTRINGS, ANNOTATIONS AND INTROSPECTION
# =============================================================================

# -----------------------------------------------------------------------------
# 16.1 Docstrings
# -----------------------------------------------------------------------------

def area(width, height):
    """Return the area of a rectangle."""
    return width * height


area.__doc__                    # => 'Return the area of a rectangle.'

help(area)

# Multiline docstrings

def divide(a, b):
    """Divide two numbers.

    Return their quotient.

    Raise ZeroDivisionError when b is zero.
    """
    return a / b


import inspect

inspect.getdoc(divide)          # Cleaned docstring

# A docstring must be the first statement in the body.

def test():
    x = 1
    "This is an ordinary string expression."
    return x


test.__doc__                    # => None


# -----------------------------------------------------------------------------
# 16.2 Function annotations
# -----------------------------------------------------------------------------

def add(a: int, b: int) -> int:
    return a + b


add(2, 3)                       # => 5

add.__annotations__

# => {'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}

# Type annotations do not enforce types automatically.

add("Py", "thon")               # => 'Python'

def greet(name: str = "Guest") -> str:
    return f"Hello, {name}!"


def display(message: str) -> None:
    print(message)


def first(items: list[int]) -> int | None:
    return items[0] if items else None


first([10, 20])                 # => 10
first([])                       # => None

# Collection annotations

def average(numbers: list[float]) -> float:
    return sum(numbers) / len(numbers)


def coordinates() -> tuple[int, int]:
    return 10, 20


def scores() -> dict[str, int]:
    return {"Ada": 95}


# Variable arguments

def total(*numbers: int) -> int:
    return sum(numbers)


# Each supplied positional argument is expected to be an int.

def describe(**properties: str) -> dict[str, str]:
    return properties


# Callable and Iterable annotations

from collections.abc import Callable, Iterable, Iterator

def apply(function: Callable[[int], int], value: int) -> int:
    return function(value)


def total(numbers: Iterable[int]) -> int:
    return sum(numbers)


# Generic function syntax — Python 3.12+

def identity[T](value: T) -> T:
    return value


identity(42)                    # => 42
identity("Python")              # => 'Python'

# Part 4 covers the type system in greater depth.


# -----------------------------------------------------------------------------
# 16.3 Deferred annotation evaluation — Python 3.14
# -----------------------------------------------------------------------------

def describe_customer(customer: Customer) -> str:
    return str(customer)


# The function can be defined before Customer exists.

# describe_customer.__annotations__
# NameError if Customer is still undefined.

import annotationlib

annotationlib.get_annotations(
    describe_customer,
    format=annotationlib.Format.STRING,
)

# => {'customer': 'Customer', 'return': 'str'}

annotationlib.get_annotations(
    describe_customer,
    format=annotationlib.Format.FORWARDREF,
)

# Unresolved names are represented by ForwardRef objects.

Customer = str

describe_customer.__annotations__

# => {'customer': <class 'str'>, 'return': <class 'str'>}

# Successfully evaluated annotations are normally cached.

# Annotations can contain executable expressions.
# Evaluate annotations only from trusted code.

# The following optional future import belongs near the top of a module.
#
# from __future__ import annotations
#
# In Python 3.14 it still requests stringified annotations.


# -----------------------------------------------------------------------------
# 16.4 Function attributes
# -----------------------------------------------------------------------------

def example(a, b=10, *, active=True):
    """Example function."""
    return a, b, active


example.__name__                # => 'example'
example.__qualname__            # => 'example' at module level
example.__doc__                 # => 'Example function.'
example.__module__              # Defining module name

example.__defaults__            # => (10,)
example.__kwdefaults__          # => {'active': True}

example.__annotations__         # => {}
example.__closure__             # => None

example.__globals__ is globals()
# => True when defined in this module

example.__code__.co_argcount
# => 2

example.__code__.co_kwonlyargcount
# => 1

example.__code__.co_varnames
# => ('a', 'b', 'active')

example.__code__.co_filename    # Source filename
example.__code__.co_firstlineno # First source line
example.__code__.co_consts      # Compiled constants

# Functions can carry custom attributes.

example.category = "demo"
example.version = 2

example.__dict__

# => {'category': 'demo', 'version': 2}


# -----------------------------------------------------------------------------
# 16.5 inspect.signature()
# -----------------------------------------------------------------------------

import inspect

def sample(a, /, b=2, *args, flag, sep=" ", **extras):
    return a, b, args, flag, sep, extras


signature = inspect.signature(sample)

print(signature)

# (a, /, b=2, *args, flag, sep=' ', **extras)

signature.parameters["a"].kind
# => POSITIONAL_ONLY

signature.parameters["b"].kind
# => POSITIONAL_OR_KEYWORD

signature.parameters["args"].kind
# => VAR_POSITIONAL

signature.parameters["flag"].kind
# => KEYWORD_ONLY

signature.parameters["extras"].kind
# => VAR_KEYWORD

signature.parameters["b"].default
# => 2

signature.parameters["a"].default is inspect.Parameter.empty
# => True


# -----------------------------------------------------------------------------
# 16.6 Validating argument binding without calling the function
# -----------------------------------------------------------------------------

bound = signature.bind(1, flag=True)

bound.arguments

# => {'a': 1, 'flag': True}

bound.apply_defaults()

bound.arguments

# => {
#     'a': 1,
#     'b': 2,
#     'args': (),
#     'flag': True,
#     'sep': ' ',
#     'extras': {},
# }

bound.args                      # => (1, 2)
bound.kwargs                    # => {'flag': True, 'sep': ' '}

sample(*bound.args, **bound.kwargs)

# => (1, 2, (), True, ' ', {})

# signature.bind(1)             # TypeError, missing flag

partial_binding = signature.bind_partial(1)

partial_binding.arguments       # => {'a': 1}

inspect.isfunction(sample)      # => True
inspect.isbuiltin(len)          # => True

# inspect.getsource(sample)
# Returns source text when available.


# =============================================================================
# 17. DECORATORS
# =============================================================================

# A decorator receives an object and returns its replacement.


# -----------------------------------------------------------------------------
# 17.1 Building a decorator manually
# -----------------------------------------------------------------------------

def greet(name):
    return f"Hello, {name}!"


def uppercase(function):
    def wrapper(name):
        result = function(name)
        return result.upper()

    return wrapper


loud_greet = uppercase(greet)

greet("Ada")                    # => 'Hello, Ada!'
loud_greet("Ada")               # => 'HELLO, ADA!'


# -----------------------------------------------------------------------------
# 17.2 Decorator syntax
# -----------------------------------------------------------------------------

@uppercase
def greet(name):
    return f"Hello, {name}!"


greet("Ada")                    # => 'HELLO, ADA!'

# Equivalent transformation
#
# def greet(name):
#     return f"Hello, {name}!"
#
# greet = uppercase(greet)


# -----------------------------------------------------------------------------
# 17.3 A reusable decorator
# -----------------------------------------------------------------------------

def trace(function):
    def wrapper(*args, **kwargs):
        print("Calling", function.__name__)

        result = function(*args, **kwargs)

        print("Returned", result)

        return result

    return wrapper


@trace
def add(a, b):
    return a + b


add(2, 3)

# Calling add
# Returned 5
# => 5

add(a=10, b=20)

# Calling add
# Returned 30
# => 30

# A common bug is forgetting to return the wrapped result.

def broken_decorator(function):
    def wrapper(*args, **kwargs):
        function(*args, **kwargs)

    return wrapper


@broken_decorator
def add(a, b):
    return a + b


add(2, 3)                       # => None


# -----------------------------------------------------------------------------
# 17.4 Preserving metadata with functools.wraps
# -----------------------------------------------------------------------------

# A basic wrapper replaces the function's metadata.

@trace
def square(x):
    """Return the square of x."""
    return x ** 2


square.__name__                 # => 'wrapper'

from functools import wraps

def trace(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Calling", function.__name__)

        result = function(*args, **kwargs)

        print("Returned", result)

        return result

    return wrapper


@trace
def square(x):
    """Return the square of x."""
    return x ** 2


square.__name__                 # => 'square'
square.__doc__                  # => 'Return the square of x.'

square(4)

# Calling square
# Returned 16
# => 16

square.__wrapped__(4)           # => 16, bypasses this wrapper

inspect.signature(square)       # => <Signature (x)>

inspect.signature(square, follow_wrapped=False)

# => <Signature (*args, **kwargs)>

inspect.unwrap(square) is square.__wrapped__

# => True


# -----------------------------------------------------------------------------
# 17.5 Measuring execution time
# -----------------------------------------------------------------------------

from time import perf_counter

def timed(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()

        try:
            return function(*args, **kwargs)
        finally:
            elapsed = perf_counter() - start
            print(f"{function.__name__} took {elapsed:.6f}s")

    return wrapper


@timed
def calculate_sum(n):
    return sum(range(n))


calculate_sum(100_000)

# Prints elapsed time.
# => 4999950000

# finally runs even when the wrapped function raises an exception.


# -----------------------------------------------------------------------------
# 17.6 Counting function calls
# -----------------------------------------------------------------------------

def count_calls(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return function(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


@count_calls
def multiply(a, b):
    return a * b


multiply.calls                  # => 0

multiply(2, 3)
multiply(4, 5)
multiply(6, 7)

multiply.calls                  # => 3


# -----------------------------------------------------------------------------
# 17.7 Registration decorators
# -----------------------------------------------------------------------------

commands = {}

def register(function):
    commands[function.__name__] = function
    return function


@register
def hello():
    return "Hello!"


@register
def goodbye():
    return "Goodbye!"


list(commands)                  # => ['hello', 'goodbye']

commands["hello"]()             # => 'Hello!'
commands["goodbye"]()           # => 'Goodbye!'


# =============================================================================
# 18. PARAMETERIZED AND STACKED DECORATORS
# =============================================================================

# -----------------------------------------------------------------------------
# 18.1 Decorator factories
# -----------------------------------------------------------------------------

def repeat(times):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            results = []

            for _ in range(times):
                results.append(function(*args, **kwargs))

            return results

        return wrapper

    return decorator


@repeat(3)
def greet(name):
    return f"Hello, {name}!"


greet("Ada")

# => ['Hello, Ada!', 'Hello, Ada!', 'Hello, Ada!']

# Equivalent transformation
#
# greet = repeat(3)(greet)

# Three levels
#
# repeat       Receives decorator configuration.
# decorator    Receives the original function.
# wrapper      Receives arguments for each call.


# -----------------------------------------------------------------------------
# 18.2 Configurable validation
# -----------------------------------------------------------------------------

def require_range(minimum, maximum):
    def decorator(function):
        @wraps(function)
        def wrapper(value):
            if not minimum <= value <= maximum:
                raise ValueError(
                    f"Expected a value from {minimum} to {maximum}"
                )

            return function(value)

        return wrapper

    return decorator


@require_range(1, 8)
def ticket_cost(quantity):
    return quantity * 1250


ticket_cost(4)                  # => 5000

# ticket_cost(0)                # ValueError
# ticket_cost(9)                # ValueError


# -----------------------------------------------------------------------------
# 18.3 Stacked decorators
# -----------------------------------------------------------------------------

def uppercase(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs).upper()

    return wrapper


def add_prefix(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return "Message: " + function(*args, **kwargs)

    return wrapper


@uppercase
@add_prefix
def hello():
    return "hello"


hello()                         # => 'MESSAGE: HELLO'

# Equivalent
#
# hello = uppercase(add_prefix(hello))

@add_prefix
@uppercase
def hello():
    return "hello"


hello()                         # => 'Message: HELLO'

# Decorator order affects behavior.


# -----------------------------------------------------------------------------
# 18.4 Decorator evaluation and application order
# -----------------------------------------------------------------------------

def label(name):
    print("Building", name)

    def decorator(function):
        print("Applying", name)
        return function

    return decorator


@label("outer")
@label("inner")
def example():
    pass

# Building outer
# Building inner
# Applying inner
# Applying outer

# Decorator expressions evaluate top to bottom.
# The resulting decorators apply bottom to top.


# =============================================================================
# 19. ITERABLES AND ITERATORS
# =============================================================================

# Iterable — supplies an iterator through iter().
# Iterator — supplies successive elements through next().

from collections.abc import Iterable, Iterator

numbers = [10, 20, 30]

isinstance(numbers, Iterable)   # => True
isinstance(numbers, Iterator)   # => False

iterator = iter(numbers)

isinstance(iterator, Iterable)  # => True
isinstance(iterator, Iterator)  # => True

iter(iterator) is iterator     # => True

iter(numbers) is iter(numbers)  # => False


# -----------------------------------------------------------------------------
# 19.1 Manually consuming an iterator
# -----------------------------------------------------------------------------

iterator = iter(["A", "B", "C"])

next(iterator)                  # => 'A'
next(iterator)                  # => 'B'
next(iterator)                  # => 'C'

# next(iterator)                # StopIteration

next(iterator, None)            # => None
next(iterator, "done")          # => 'done'

# An exhausted iterator normally remains exhausted.

list(iterator)                  # => []


# -----------------------------------------------------------------------------
# 19.2 How a for loop works conceptually
# -----------------------------------------------------------------------------

for item in [10, 20, 30]:
    print(item)

# Roughly equivalent to

iterator = iter([10, 20, 30])

while True:
    try:
        item = next(iterator)
    except StopIteration:
        break

    print(item)

# 10
# 20
# 30


# -----------------------------------------------------------------------------
# 19.3 Iterators share their current position
# -----------------------------------------------------------------------------

iterator = iter([1, 2, 3, 4])

next(iterator)                  # => 1

for number in iterator:
    print(number)

# 2
# 3
# 4

list(iterator)                  # => []

# Membership consumes an iterator up to the match.

iterator = iter([1, 2, 3, 4])

2 in iterator                   # => True

list(iterator)                  # => [3, 4]

iterator = iter([1, 2, 3])

99 in iterator                  # => False
list(iterator)                  # => []

# Searching an infinite iterator for an absent value may never finish.


# -----------------------------------------------------------------------------
# 19.4 next() with a default
# -----------------------------------------------------------------------------

numbers = [1, 3, 5, 8, 10]

next((x for x in numbers if x % 2 == 0), None)

# => 8

next((x for x in numbers if x > 100), None)

# => None

# Use a sentinel when None is a legitimate element.

missing = object()

iterator = iter([None])

next(iterator, missing) is None         # => True
next(iterator, missing) is missing      # => True

# Default expressions are evaluated before the next() call.

def fallback():
    print("Evaluating fallback")
    return -1


next(iter([42]), fallback())

# Evaluating fallback
# => 42


# -----------------------------------------------------------------------------
# 19.5 iter(callable, sentinel)
# -----------------------------------------------------------------------------

# Call a zero-argument function repeatedly until it returns the sentinel.

values = iter([10, 20, 30, "STOP", 40])

reader = iter(lambda: next(values), "STOP")

list(reader)                    # => [10, 20, 30]

next(values)                    # => 40

# The sentinel is consumed but omitted from the output.

# Reading until a blank line

for line in iter(input, ""):
    print(line.upper())

# Reading binary chunks

from io import BytesIO

stream = BytesIO(b"ABCDEFGHIJ")

chunks = iter(lambda: stream.read(3), b"")

list(chunks)

# => [b'ABC', b'DEF', b'GHI', b'J']


# =============================================================================
# 20. THE ITERATOR PROTOCOL
# =============================================================================

# A small preview of classes before Part 4.
#
# __iter__() supplies an iterator.
# __next__() supplies the next value or raises StopIteration.


# -----------------------------------------------------------------------------
# 20.1 Implementing a custom iterator
# -----------------------------------------------------------------------------

class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration

        value = self.current
        self.current -= 1

        return value


counter = Countdown(3)

next(counter)                   # => 3
next(counter)                   # => 2
next(counter)                   # => 1

# next(counter)                 # StopIteration

list(counter)                   # => []

list(Countdown(5))              # => [5, 4, 3, 2, 1]

# Here, the object is its own iterator.

counter = Countdown(3)

iter(counter) is counter        # => True


# -----------------------------------------------------------------------------
# 20.2 Implementing a reusable iterable
# -----------------------------------------------------------------------------

class CountdownSequence:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        return Countdown(self.start)


sequence = CountdownSequence(3)

list(sequence)                  # => [3, 2, 1]
list(sequence)                  # => [3, 2, 1]

iter(sequence) is iter(sequence)

# => False

# Each iteration receives a fresh iterator.


# -----------------------------------------------------------------------------
# 20.3 Legacy sequence iteration
# -----------------------------------------------------------------------------

# iter() can also use __getitem__ with integer indices beginning at 0.

class Letters:
    def __getitem__(self, index):
        return "ABC"[index]


list(Letters())                 # => ['A', 'B', 'C']

# IndexError signals the end of this sequence protocol.

# isinstance(obj, Iterable) may miss this legacy iteration mechanism.
# Calling iter(obj) is the definitive practical test of iterability.


# =============================================================================
# 21. GENERATOR FUNCTIONS
# =============================================================================

# A function containing yield is a generator function.

def numbers():
    yield 1
    yield 2
    yield 3


numbers                         # Generator function

g = numbers()

type(g)                         # => <class 'generator'>

next(g)                         # => 1
next(g)                         # => 2
next(g)                         # => 3

# next(g)                       # StopIteration

list(numbers())                 # => [1, 2, 3]

for number in numbers():
    print(number)

# 1
# 2
# 3


# -----------------------------------------------------------------------------
# 21.1 Generator execution is deferred
# -----------------------------------------------------------------------------

def example():
    print("Starting")
    yield 10

    print("Continuing")
    yield 20

    print("Finishing")


g = example()

# Nothing printed yet.

next(g)

# Starting
# => 10

next(g)

# Continuing
# => 20

next(g, None)

# Finishing
# => None

# The generator suspends at yield and resumes after it.


# -----------------------------------------------------------------------------
# 21.2 A generator preserves local state
# -----------------------------------------------------------------------------

def countdown(n):
    while n > 0:
        yield n
        n -= 1


g = countdown(4)

next(g)                         # => 4
next(g)                         # => 3

list(g)                         # => [2, 1]

list(g)                         # => []

list(countdown(4))              # => [4, 3, 2, 1]


# -----------------------------------------------------------------------------
# 21.3 Ordinary functions versus generator functions
# -----------------------------------------------------------------------------

def squares_list(n):
    result = []

    for i in range(n):
        result.append(i ** 2)

    return result


def squares_generator(n):
    for i in range(n):
        yield i ** 2


squares_list(5)

# => [0, 1, 4, 9, 16]

list(squares_generator(5))

# => [0, 1, 4, 9, 16]

# The generator can supply one result without building all results.

g = squares_generator(1_000_000_000)

next(g)                         # => 0
next(g)                         # => 1
next(g)                         # => 4

g.close()


# -----------------------------------------------------------------------------
# 21.4 Even an unreachable yield changes the function type
# -----------------------------------------------------------------------------

def unusual():
    if False:
        yield 1

    return 42


result = unusual()

type(result)                    # => <class 'generator'>

list(result)                    # => []

# The returned 42 is an iteration completion value.


# -----------------------------------------------------------------------------
# 21.5 Deferred validation
# -----------------------------------------------------------------------------

def generate(n):
    if n < 0:
        raise ValueError("Negative count")

    for i in range(n):
        yield i


g = generate(-1)                # No error yet

# next(g)                       # ValueError

# Validate immediately by returning a separate generator.

def generate(n):
    if n < 0:
        raise ValueError("Negative count")

    return (i for i in range(n))


# generate(-1)                  # ValueError immediately


# -----------------------------------------------------------------------------
# 21.6 Infinite generators
# -----------------------------------------------------------------------------

def natural_numbers(start=1):
    while True:
        yield start
        start += 1


g = natural_numbers()

next(g)                         # => 1
next(g)                         # => 2
next(g)                         # => 3

# Never materialize an unbounded generator using list().

from itertools import islice

list(islice(natural_numbers(), 5))

# => [1, 2, 3, 4, 5]


# -----------------------------------------------------------------------------
# 21.7 Infinite Fibonacci sequence
# -----------------------------------------------------------------------------

def fibonacci():
    a, b = 0, 1

    while True:
        yield a
        a, b = b, a + b


list(islice(fibonacci(), 12))

# => [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]


# =============================================================================
# 22. YIELD, RETURN AND YIELD FROM
# =============================================================================

# -----------------------------------------------------------------------------
# 22.1 yield versus return
# -----------------------------------------------------------------------------

def normal():
    return 1
    return 2


normal()                        # => 1

def generator():
    yield 1
    yield 2
    return 3


list(generator())               # => [1, 2]

# return 3 ends iteration and supplies StopIteration.value.

g = generator()

next(g)                         # => 1
next(g)                         # => 2

try:
    next(g)
except StopIteration as error:
    print(error.value)

# 3

# Ordinary iteration discards the generator's return value.


# -----------------------------------------------------------------------------
# 22.2 Yielding None
# -----------------------------------------------------------------------------

def example():
    yield
    yield None
    yield 42


list(example())                 # => [None, None, 42]


# -----------------------------------------------------------------------------
# 22.3 StopIteration inside generators
# -----------------------------------------------------------------------------

def incorrect():
    yield 1
    raise StopIteration


g = incorrect()

next(g)                         # => 1

# next(g)
# RuntimeError, generator raised StopIteration

# Use return to finish a generator.

def correct():
    yield 1
    return


list(correct())                 # => [1]


# -----------------------------------------------------------------------------
# 22.4 yield from
# -----------------------------------------------------------------------------

def letters():
    yield from "ABC"


list(letters())                 # => ['A', 'B', 'C']

def numbers():
    yield from [1, 2, 3]
    yield from range(4, 7)


list(numbers())                 # => [1, 2, 3, 4, 5, 6]

# Compare yielding a collection with yielding its elements.

def nested():
    yield [1, 2]
    yield [3, 4]


def flattened():
    yield from [1, 2]
    yield from [3, 4]


list(nested())                  # => [[1, 2], [3, 4]]
list(flattened())               # => [1, 2, 3, 4]


# -----------------------------------------------------------------------------
# 22.5 Delegating to another generator
# -----------------------------------------------------------------------------

def child():
    yield 10
    yield 20

    return 30


def parent():
    result = yield from child()

    yield result * 2


list(parent())                  # => [10, 20, 60]

# yield from captures the delegated generator's return value.
# It also forwards supported send, throw and close operations.


# -----------------------------------------------------------------------------
# 22.6 Recursive flattening
# -----------------------------------------------------------------------------

def flatten(items):
    for item in items:
        if isinstance(item, (list, tuple)):
            yield from flatten(item)
        else:
            yield item


nested = [1, [2, [3, 4]], (5, 6), "ABC"]

list(flatten(nested))

# => [1, 2, 3, 4, 5, 6, 'ABC']

# Restrict recursive expansion to the intended container types.
# This version assumes no reference cycles.


# -----------------------------------------------------------------------------
# 22.7 Recursive generator traversal
# -----------------------------------------------------------------------------

tree = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
}

def walk(tree, node):
    yield node

    for child in tree.get(node, []):
        yield from walk(tree, child)


list(walk(tree, "A"))

# => ['A', 'B', 'D', 'E', 'C', 'F']

next(walk(tree, "A"))           # => 'A'


# =============================================================================
# 23. GENERATOR SEND(), THROW() AND CLOSE()
# =============================================================================

# yield is an expression.
# Generators can receive values as well as produce them.


# -----------------------------------------------------------------------------
# 23.1 send()
# -----------------------------------------------------------------------------

def echo():
    received = yield "Ready"

    while True:
        received = yield received


g = echo()

next(g)                         # => 'Ready'

g.send("Hello")                 # => 'Hello'
g.send(42)                      # => 42
g.send([1, 2])                  # => [1, 2]

next(g)                         # => None

g.close()

# next(g) behaves like g.send(None).

g = echo()

# g.send("Hello")
# TypeError, generator has not reached its first yield.

g.send(None)                    # => 'Ready'

g.send("Hello")                 # => 'Hello'


# -----------------------------------------------------------------------------
# 23.2 Running accumulator
# -----------------------------------------------------------------------------

def accumulator():
    total = 0

    while True:
        number = yield total

        if number is None:
            return total

        total += number


g = accumulator()

next(g)                         # => 0

g.send(10)                      # => 10
g.send(5)                       # => 15
g.send(-3)                      # => 12

try:
    g.send(None)
except StopIteration as error:
    print(error.value)

# 12


# -----------------------------------------------------------------------------
# 23.3 throw()
# -----------------------------------------------------------------------------

# throw() injects an exception at the suspended yield.

def resilient():
    while True:
        try:
            value = yield "Ready"
        except ValueError:
            yield "Recovered"
        else:
            yield value


g = resilient()

next(g)                         # => 'Ready'

g.throw(ValueError("Invalid"))  # => 'Recovered'

next(g)                         # => 'Ready'

g.send(42)                      # => 42

g.close()

# An unhandled injected exception propagates to the caller.

# Prefer passing an exception instance.
# The older three-argument throw form is deprecated.


# -----------------------------------------------------------------------------
# 23.4 close()
# -----------------------------------------------------------------------------

def resource():
    print("Opened")

    try:
        while True:
            yield "Data"
    finally:
        print("Closed")


g = resource()

next(g)

# Opened
# => 'Data'

g.close()

# Closed

g.close()                       # => None

# close() injects GeneratorExit into a suspended generator.

# A generator must not yield another value while closing.

def broken():
    try:
        yield 1
    except GeneratorExit:
        yield 2


g = broken()

next(g)                         # => 1

# g.close()
# RuntimeError, generator ignored GeneratorExit


# -----------------------------------------------------------------------------
# 23.5 Return values from close() — Python 3.13+
# -----------------------------------------------------------------------------

def running():
    total = 0

    try:
        while True:
            number = yield total
            total += number

    except GeneratorExit:
        return total


g = running()

next(g)                         # => 0
g.send(5)                       # => 5
g.send(3)                       # => 8

g.close()                       # => 8
g.close()                       # => None


# -----------------------------------------------------------------------------
# 23.6 Generator state inspection
# -----------------------------------------------------------------------------

import inspect

def example():
    yield 1
    yield 2


inspect.isgeneratorfunction(example)    # => True

g = example()

inspect.isgenerator(g)                  # => True

inspect.getgeneratorstate(g)            # => 'GEN_CREATED'

next(g)                                 # => 1

inspect.getgeneratorstate(g)            # => 'GEN_SUSPENDED'

g.close()

inspect.getgeneratorstate(g)            # => 'GEN_CLOSED'

# Possible states
#
# GEN_CREATED
# GEN_RUNNING
# GEN_SUSPENDED
# GEN_CLOSED

# A running generator cannot normally be re-entered.


# =============================================================================
# 24. LAZY EVALUATION AND PROCESSING PIPELINES
# =============================================================================

# A processing pipeline connects small transformations.


# -----------------------------------------------------------------------------
# 24.1 Eager processing
# -----------------------------------------------------------------------------

data = [" 10 ", "20", "", "30", " 40 "]

cleaned = [item.strip() for item in data]

nonempty = [item for item in cleaned if item]

numbers = [int(item) for item in nonempty]

squares = [number ** 2 for number in numbers]

sum(squares)                    # => 3000

# Intermediate lists were materialized.


# -----------------------------------------------------------------------------
# 24.2 Lazy processing
# -----------------------------------------------------------------------------

cleaned = (item.strip() for item in data)

nonempty = (item for item in cleaned if item)

numbers = (int(item) for item in nonempty)

squares = (number ** 2 for number in numbers)

sum(squares)                    # => 3000

list(squares)                   # => []

# Values travel through the pipeline as they are requested.


# -----------------------------------------------------------------------------
# 24.3 Named generator stages
# -----------------------------------------------------------------------------

def clean(lines):
    for line in lines:
        yield line.strip()


def nonempty(lines):
    for line in lines:
        if line:
            yield line


def parse_numbers(lines):
    for line in lines:
        yield int(line)


def square_numbers(numbers):
    for number in numbers:
        yield number ** 2


data = [" 10 ", "20", "", "30", " 40 "]

pipeline = square_numbers(
    parse_numbers(
        nonempty(
            clean(data)
        )
    )
)

sum(pipeline)                   # => 3000


# -----------------------------------------------------------------------------
# 24.4 Observe lazy execution
# -----------------------------------------------------------------------------

def source():
    for number in range(5):
        print("Reading", number)
        yield number


def double_values(numbers):
    for number in numbers:
        print("Doubling", number)
        yield number * 2


pipeline = double_values(source())

# Nothing printed yet.

next(pipeline)

# Reading 0
# Doubling 0
# => 0

next(pipeline)

# Reading 1
# Doubling 1
# => 2

# Downstream consumption determines how much upstream work happens.


# =============================================================================
# 25. MAP, FILTER AND REDUCE
# =============================================================================

# -----------------------------------------------------------------------------
# 25.1 map()
# -----------------------------------------------------------------------------

# map(function, iterable, *iterables, strict=False)

def square(x):
    return x ** 2


result = map(square, [1, 2, 3, 4])

type(result)                    # => <class 'map'>

list(result)                    # => [1, 4, 9, 16]
list(result)                    # => []

list(map(str.upper, ["a", "b", "c"]))

# => ['A', 'B', 'C']

list(map(int, ["10", "20", "30"]))

# => [10, 20, 30]

list(map(len, ["Python", "Java", "Go"]))

# => [6, 4, 2]

list(map(lambda x: x * 10, range(5)))

# => [0, 10, 20, 30, 40]

# Equivalent comprehension

[x * 10 for x in range(5)]

# => [0, 10, 20, 30, 40]


# -----------------------------------------------------------------------------
# 25.2 Mapping multiple iterables
# -----------------------------------------------------------------------------

list(map(pow, [2, 3, 4], [3, 2, 1]))

# => [8, 9, 4]

list(map(operator.add, [1, 2, 3], [10, 20, 30]))

# => [11, 22, 33]

# Default behavior stops at the shortest iterable.

list(map(operator.add, [1, 2, 3], [10, 20]))

# => [11, 22]

# strict=True — Python 3.14+

result = map(operator.add, [1, 2, 3], [10, 20], strict=True)

next(result)                    # => 11
next(result)                    # => 22

# next(result)                  # ValueError


# -----------------------------------------------------------------------------
# 25.3 filter()
# -----------------------------------------------------------------------------

# filter(predicate, iterable)

def is_even(x):
    return x % 2 == 0


list(filter(is_even, range(10)))

# => [0, 2, 4, 6, 8]

list(filter(lambda x: x > 0, [-2, -1, 0, 1, 2]))

# => [1, 2]

list(filter(str.isalpha, ["abc", "123", "hello", "A1"]))

# => ['abc', 'hello']

# A None predicate keeps truthy values.

list(filter(None, [0, 1, False, True, "", "A", [], [1], None]))

# => [1, True, 'A', [1]]

# Remove only None while preserving zeros and empty strings.

values = [0, None, False, "", None, "Python"]

list(filter(lambda x: x is not None, values))

# => [0, False, '', 'Python']

# Equivalent comprehension

[x for x in values if x is not None]


# -----------------------------------------------------------------------------
# 25.4 reduce()
# -----------------------------------------------------------------------------

from functools import reduce

reduce(operator.add, [1, 2, 3, 4])

# => 10

# (((1 + 2) + 3) + 4)

reduce(operator.mul, [1, 2, 3, 4])

# => 24

reduce(operator.sub, [10, 3, 2])

# => 5, because (10 - 3) - 2 = 5

# Initial accumulator

reduce(operator.add, [1, 2, 3], 100)

# => 106

reduce(operator.mul, [], 1)

# => 1

reduce(operator.add, [], 0)

# => 0

reduce(operator.add, [42])

# => 42

# reduce(operator.add, [])      # TypeError

# initial can be supplied by keyword in Python 3.14+.

reduce(operator.add, [1, 2, 3], initial=10)

# => 16


# -----------------------------------------------------------------------------
# 25.5 Combining map, filter and reduce
# -----------------------------------------------------------------------------

numbers = range(1, 11)

evens = filter(is_even, numbers)

squares = map(square, evens)

reduce(operator.add, squares, 0)

# => 220

# More compact equivalent

sum(x ** 2 for x in range(1, 11) if x % 2 == 0)

# => 220


# =============================================================================
# 26. THE OPERATOR MODULE
# =============================================================================

# operator exposes Python operations as callable functions.

import operator as op


# -----------------------------------------------------------------------------
# 26.1 Arithmetic operators
# -----------------------------------------------------------------------------

op.add(10, 3)                   # => 13
op.sub(10, 3)                   # => 7
op.mul(10, 3)                   # => 30

op.truediv(10, 2)               # => 5.0
op.floordiv(10, 3)              # => 3
op.mod(10, 3)                   # => 1

op.pow(2, 5)                    # => 32

op.neg(10)                      # => -10
op.pos(-10)                     # => -10
op.abs(-10)                     # => 10

# op.matmul(a, b)               # Equivalent to a @ b

# operator.pow accepts two arguments.
# The built-in pow also provides three-argument modular exponentiation.


# -----------------------------------------------------------------------------
# 26.2 Comparison operators
# -----------------------------------------------------------------------------

op.eq(3, 3)                     # => True
op.ne(3, 4)                     # => True

op.lt(3, 4)                     # => True
op.le(3, 3)                     # => True
op.gt(4, 3)                     # => True
op.ge(4, 4)                     # => True

a = []
b = a

op.is_(a, b)                    # => True
op.is_not(a, [])                # => True

# Python 3.14+

op.is_none(None)                # => True
op.is_not_none(0)               # => True

list(filter(op.is_not_none, [0, None, False, ""]))

# => [0, False, '']


# -----------------------------------------------------------------------------
# 26.3 Boolean and bitwise operations
# -----------------------------------------------------------------------------

op.truth(42)                    # => True
op.truth([])                    # => False

op.not_(True)                   # => False
op.not_(0)                      # => True

op.and_(12, 10)                 # => 8
op.or_(12, 10)                  # => 14
op.xor(12, 10)                  # => 6

op.inv(5)                       # => -6
op.invert(5)                    # => -6

op.lshift(5, 2)                 # => 20
op.rshift(20, 2)                # => 5

op.index(42)                    # => 42

# op.index(3.5)                 # TypeError

# and_ and or_ are bitwise operations.
# Ordinary function arguments are evaluated eagerly.


# -----------------------------------------------------------------------------
# 26.4 Container operations
# -----------------------------------------------------------------------------

op.concat([1, 2], [3, 4])       # => [1, 2, 3, 4]

op.concat("Py", "thon")          # => 'Python'

op.contains("Python", "th")      # => True
op.contains([1, 2, 3], 2)        # => True

op.countOf([1, 2, 2, 3], 2)     # => 2
op.indexOf([1, 2, 3], 2)        # => 1

op.countOf("banana", "na")       # => 0
"banana".count("na")             # => 2

# countOf compares individual iterable elements.

op.getitem([10, 20, 30], 1)      # => 20

op.getitem("Python", slice(1, 4))
# => 'yth'

data = {"name": "Ada"}

op.setitem(data, "age", 25)

data                             # => {'name': 'Ada', 'age': 25}

op.delitem(data, "age")

data                             # => {'name': 'Ada'}

op.length_hint([1, 2, 3])        # => 3

# length_hint may be an estimate.


# -----------------------------------------------------------------------------
# 26.5 itemgetter()
# -----------------------------------------------------------------------------

get_second = op.itemgetter(1)

get_second([10, 20, 30])        # => 20

get_fields = op.itemgetter("name", "age")

get_fields({"name": "Ada", "age": 25})

# => ('Ada', 25)

op.itemgetter(2, 0)("ABC")      # => ('C', 'A')

records = [
    {"name": "Grace", "score": 90},
    {"name": "Ada", "score": 95},
]

sorted(records, key=op.itemgetter("score"))

# Sorts by score.

sorted(records, key=op.itemgetter("score", "name"))

# Sorts by score, then name.


# -----------------------------------------------------------------------------
# 26.6 attrgetter()
# -----------------------------------------------------------------------------

get_real = op.attrgetter("real")

get_real(3 + 4j)                # => 3.0

get_components = op.attrgetter("real", "imag")

get_components(3 + 4j)          # => (3.0, 4.0)

# Dotted paths support nested attribute access.

get_function_name = op.attrgetter("__name__")

get_function_name(len)          # => 'len'

get_type_name = op.attrgetter("__class__.__name__")

get_type_name([1, 2])           # => 'list'


# -----------------------------------------------------------------------------
# 26.7 methodcaller() and call()
# -----------------------------------------------------------------------------

uppercase = op.methodcaller("upper")

uppercase("hello")              # => 'HELLO'

strip_marks = op.methodcaller("strip", "!")

strip_marks("!!Hello!!")        # => 'Hello'

replace_spaces = op.methodcaller("replace", " ", "-")

replace_spaces("hello world")   # => 'hello-world'

op.call(pow, 2, 5)              # => 32

op.call(str.upper, "hello")     # => 'HELLO'


# -----------------------------------------------------------------------------
# 26.8 In-place operator functions
# -----------------------------------------------------------------------------

op.iadd(10, 5)                  # => 15
op.isub(10, 5)                  # => 5
op.imul(10, 5)                  # => 50

op.itruediv(10, 2)              # => 5.0
op.ifloordiv(10, 3)             # => 3

op.imod(10, 3)                  # => 1
op.ipow(2, 3)                   # => 8

op.iand(12, 10)                 # => 8
op.ior(12, 10)                  # => 14
op.ixor(12, 10)                 # => 6

op.ilshift(2, 3)                # => 16
op.irshift(16, 3)               # => 2

# op.imatmul(a, b)              # In-place matrix multiplication

a = [1, 2]

op.iconcat(a, [3, 4])

a                               # => [1, 2, 3, 4]

# In-place functions perform the operation without automatically
# rebinding the caller's variable.

x = 10

y = op.iadd(x, 5)

x                               # => 10
y                               # => 15

x = op.iadd(x, 5)

x                               # => 15

# Mutable objects can change during the operation.

a = [1]
b = op.iadd(a, [2])

a                               # => [1, 2]
a is b                          # => True


# =============================================================================
# 27. THE FUNCTOOLS MODULE
# =============================================================================

import functools as ft

# ft.reduce() was covered in section 25.


# -----------------------------------------------------------------------------
# 27.1 partial()
# -----------------------------------------------------------------------------

# A partial object pre-fills some arguments of a callable.

from functools import partial

double = partial(op.mul, 2)

double(5)                       # => 10
double(10)                      # => 20

power_of_two = partial(pow, 2)

power_of_two(3)                 # => 8
power_of_two(10)                # => 1024

binary_to_int = partial(int, base=2)

binary_to_int("1010")           # => 10

# Pre-filled keyword arguments can be overridden.

round_two = partial(round, ndigits=2)

round_two(3.14159)              # => 3.14
round_two(3.14159, ndigits=3)   # => 3.142

# Attributes

double.func is op.mul           # => True
double.args                     # => (2,)
double.keywords                 # => {}

binary_to_int.keywords          # => {'base': 2}


# -----------------------------------------------------------------------------
# 27.2 Placeholder — Python 3.14+
# -----------------------------------------------------------------------------

from functools import Placeholder as P

# Leave positional holes for arguments supplied later.

square = partial(pow, P, 2)

square(5)                       # => 25

half = partial(op.truediv, P, 2)

half(9)                         # => 4.5

replace_spaces = partial(str.replace, P, " ", "-")

replace_spaces("Hello Python World")

# => 'Hello-Python-World'

split_once = partial(str.split, P, ":", 1)

split_once("a:b:c")             # => ['a', 'b:c']

# Multiple holes

def format_name(first, separator, last):
    return first + separator + last


join_names = partial(format_name, P, " ", P,)

# Some Python 3.14 builds reject trailing placeholders during construction.
# A portable equivalent fills a non-final positional slot.

def format_person(first, last, separator):
    return first + separator + last


join_names = partial(format_person, P, P, " ")

join_names("Ada", "Lovelace")   # => 'Ada Lovelace'

# join_names("Ada")             # TypeError, unfilled placeholder

# partial(pow, base=P)          # TypeError, keyword placeholder


# -----------------------------------------------------------------------------
# 27.3 cache()
# -----------------------------------------------------------------------------

# Memoization saves results for previously seen arguments.

from functools import cache

@cache
def fibonacci(n):
    if n < 0:
        raise ValueError("Expected nonnegative integer")

    if n < 2:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


fibonacci(10)                   # => 55
fibonacci(50)                   # => 12586269025

fibonacci.cache_info()

# CacheInfo containing hits, misses, maxsize and currsize.

fibonacci.cache_clear()

# cache() maintains an unbounded cache.

# Arguments must be hashable.

@cache
def total(values):
    return sum(values)


total((1, 2, 3))                # => 6

# total([1, 2, 3])              # TypeError, unhashable list


# -----------------------------------------------------------------------------
# 27.4 lru_cache()
# -----------------------------------------------------------------------------

# LRU means least recently used.

from functools import lru_cache

@lru_cache(maxsize=2)
def square(x):
    print("Calculating", x)
    return x ** 2


square(2)                       # Calculates 2
square(3)                       # Calculates 3
square(2)                       # Cached
square(4)                       # Calculates 4, evicts 3

square.cache_info()

# => CacheInfo(hits=1, misses=3, maxsize=2, currsize=2)

square.cache_parameters()

# => {'maxsize': 2, 'typed': False}

square.__wrapped__(5)           # Bypasses the cache

square.cache_clear()

# No size limit

@lru_cache(maxsize=None)
def double(x):
    return x * 2


# Include immediate argument types in cache keys.

@lru_cache(maxsize=128, typed=True)
def describe(x):
    return type(x).__name__


describe(1)                     # => 'int'
describe(1.0)                   # => 'float'

# Different keyword orders can create distinct cache entries.

# Avoid caching mutable results intended to be fresh.

@cache
def create_list():
    return []


a = create_list()
b = create_list()

a is b                          # => True

a.append(1)

b                               # => [1]

# Avoid caching generator objects for the same reason.
# Caching also retains references to arguments and return values.


# -----------------------------------------------------------------------------
# 27.5 wraps() and update_wrapper()
# -----------------------------------------------------------------------------

def original(x):
    """Original documentation."""
    return x * 2


def wrapper(*args, **kwargs):
    return original(*args, **kwargs)


ft.update_wrapper(wrapper, original)

wrapper.__name__                # => 'original'
wrapper.__doc__                 # => 'Original documentation.'

wrapper.__wrapped__ is original # => True

# wraps() is a convenient decorator form of update_wrapper().

ft.WRAPPER_ASSIGNMENTS          # Metadata attributes assigned
ft.WRAPPER_UPDATES              # Metadata mappings updated


# -----------------------------------------------------------------------------
# 27.6 cmp_to_key()
# -----------------------------------------------------------------------------

# A comparison function returns a negative, zero or positive number.

def compare(a, b):
    return (a > b) - (a < b)


compare(1, 2)                   # => -1
compare(2, 2)                   # => 0
compare(3, 2)                   # => 1

numbers = [5, 2, 9, 1]

sorted(numbers, key=ft.cmp_to_key(compare))

# => [1, 2, 5, 9]

def compare_descending(a, b):
    return (b > a) - (b < a)


sorted(numbers, key=ft.cmp_to_key(compare_descending))

# => [9, 5, 2, 1]

# Ordinary key functions are usually simpler.


# -----------------------------------------------------------------------------
# 27.7 singledispatch()
# -----------------------------------------------------------------------------

# Choose an implementation according to the first argument's type.

from functools import singledispatch

@singledispatch
def describe(value):
    return f"Unknown value {value!r}"


@describe.register(int)
def describe_integer(value):
    return f"Integer {value}"


@describe.register(str)
def describe_string(value):
    return f"String of length {len(value)}"


@describe.register(list)
def describe_list(value):
    return f"List containing {len(value)} elements"


describe(42)                    # => 'Integer 42'
describe("Python")              # => 'String of length 6'
describe([1, 2, 3])             # => 'List containing 3 elements'
describe(3.14)                  # => 'Unknown value 3.14'

# Dispatch considers inheritance.

describe(True)                  # => 'Integer True'

@describe.register(bool)
def describe_boolean(value):
    return "Boolean"


describe(True)                  # => 'Boolean'

# Registration through annotations

@describe.register
def describe_float(value: float):
    return f"Float {value}"


describe(3.14)                  # => 'Float 3.14'

describe.dispatch(int) is describe_integer
# => True

describe.registry               # Registered implementations

# Only the first argument determines dispatch.


# -----------------------------------------------------------------------------
# 27.8 Class-oriented functools helpers
# -----------------------------------------------------------------------------

# Preview. Part 4 explains the underlying class machinery.

# partialmethod()

class Printer:
    def display(self, text, prefix):
        return prefix + text

    warning = ft.partialmethod(display, prefix="Warning! ")


printer = Printer()

printer.warning("Low battery")

# => 'Warning! Low battery'


# cached_property()

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @ft.cached_property
    def area(self):
        print("Calculating area")
        return self.width * self.height


rectangle = Rectangle(4, 5)

rectangle.area                  # Calculates and returns 20
rectangle.area                  # Returns cached 20

rectangle.width = 10

rectangle.area                  # => 20, still cached

del rectangle.area

rectangle.area                  # Recalculates and returns 50


# total_ordering()

@ft.total_ordering
class Score:
    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        if not isinstance(other, Score):
            return NotImplemented

        return self.value == other.value

    def __lt__(self, other):
        if not isinstance(other, Score):
            return NotImplemented

        return self.value < other.value


Score(10) < Score(20)           # => True
Score(10) <= Score(20)          # => True
Score(20) > Score(10)           # => True
Score(20) >= Score(20)          # => True


# singledispatchmethod()

class Formatter:
    @ft.singledispatchmethod
    def display(self, value):
        return str(value)

    @display.register(int)
    def display_int(self, value):
        return f"Integer {value}"


formatter = Formatter()

formatter.display(42)           # => 'Integer 42'
formatter.display("Hello")      # => 'Hello'

# Dispatch uses the first argument after self or cls.


# =============================================================================
# 28. THE ITERTOOLS MODULE
# =============================================================================

# itertools contains efficient iterator-building functions.
# All 20 public callables are covered below.

import itertools as it
import operator as op


# =============================================================================
# 28A. INFINITE ITERATORS
# =============================================================================

# -----------------------------------------------------------------------------
# 01. count(start=0, step=1)
# -----------------------------------------------------------------------------

counter = it.count()

next(counter)                   # => 0
next(counter)                   # => 1
next(counter)                   # => 2

list(it.islice(it.count(10), 5))

# => [10, 11, 12, 13, 14]

list(it.islice(it.count(2, 3), 4))

# => [2, 5, 8, 11]

list(it.islice(it.count(10, -2), 5))

# => [10, 8, 6, 4, 2]

list(it.islice(it.count(1, 0), 4))

# => [1, 1, 1, 1]

# Repeated floating-point addition can accumulate rounding error.

values = (0.1 * i for i in it.count())


# -----------------------------------------------------------------------------
# 02. cycle(iterable)
# -----------------------------------------------------------------------------

colors = it.cycle(["red", "green", "blue"])

[next(colors) for _ in range(7)]

# => ['red', 'green', 'blue', 'red', 'green', 'blue', 'red']

list(it.islice(it.cycle("AB"), 6))

# => ['A', 'B', 'A', 'B', 'A', 'B']

list(it.cycle([]))              # => []

# cycle remembers encountered elements.
# Cycling an unbounded input can grow memory indefinitely.


# -----------------------------------------------------------------------------
# 03. repeat(object, times)
# -----------------------------------------------------------------------------

list(it.repeat("A", 4))

# => ['A', 'A', 'A', 'A']

list(it.repeat(0, 3))

# => [0, 0, 0]

list(it.repeat("A", 0))         # => []

# Omit times for an infinite iterator.

list(it.islice(it.repeat(42), 3))

# => [42, 42, 42]

# Repeated mutable objects share identity.

items = list(it.repeat([], 3))

items[0].append(1)

items                           # => [[1], [1], [1]]


# =============================================================================
# 28B. SELECTION AND FILTERING
# =============================================================================

# -----------------------------------------------------------------------------
# 04. islice(iterable, stop)
#     islice(iterable, start, stop, step)
# -----------------------------------------------------------------------------

list(it.islice("ABCDEFG", 3))

# => ['A', 'B', 'C']

list(it.islice("ABCDEFG", 2, 5))

# => ['C', 'D', 'E']

list(it.islice("ABCDEFG", 0, None, 2))

# => ['A', 'C', 'E', 'G']

list(it.islice(it.count(), 5, 15, 3))

# => [5, 8, 11, 14]

# Negative bounds and nonpositive steps are unsupported.

# list(it.islice("ABC", -1))            # ValueError
# list(it.islice("ABC", 0, None, -1))   # ValueError

# Skipped elements are consumed.

source = iter(range(10))

list(it.islice(source, 2, 6, 2))

# => [2, 4]

next(source)                    # => 6


# -----------------------------------------------------------------------------
# 05. takewhile(predicate, iterable)
# -----------------------------------------------------------------------------

numbers = [1, 2, 3, 10, 4, 5]

list(it.takewhile(lambda x: x < 5, numbers))

# => [1, 2, 3]

# Stops permanently at the first failed predicate.

source = iter([1, 2, 0, 3])

list(it.takewhile(bool, source))
# => [1, 2]

list(source)                    # => [3]

# The first failing element was consumed.


# -----------------------------------------------------------------------------
# 06. dropwhile(predicate, iterable)
# -----------------------------------------------------------------------------

numbers = [1, 2, 3, 10, 4, 5]

list(it.dropwhile(lambda x: x < 5, numbers))

# => [10, 4, 5]

# Once the first failed predicate occurs, everything remaining passes.


# -----------------------------------------------------------------------------
# 07. filterfalse(predicate, iterable)
# -----------------------------------------------------------------------------

list(it.filterfalse(lambda x: x % 2 == 0, range(10)))

# => [1, 3, 5, 7, 9]

list(it.filterfalse(None, [0, 1, "", "A", None, False]))

# => [0, '', None, False]


# -----------------------------------------------------------------------------
# 08. compress(data, selectors)
# -----------------------------------------------------------------------------

letters = "ABCDEF"
selectors = [1, 0, 1, 0, 1, 1]

list(it.compress(letters, selectors))

# => ['A', 'C', 'E', 'F']

list(it.compress("ABC", [True, False]))

# => ['A']

# Stops when either iterable is exhausted.


# =============================================================================
# 28C. COMBINING AND TRANSFORMING
# =============================================================================

# -----------------------------------------------------------------------------
# 09. chain()
# -----------------------------------------------------------------------------

list(it.chain([1, 2], [3, 4], [5, 6]))

# => [1, 2, 3, 4, 5, 6]

list(it.chain("AB", "CD", "EF"))

# => ['A', 'B', 'C', 'D', 'E', 'F']

list(it.chain())

# => []

# chain.from_iterable()

nested = [[1, 2], [3, 4], [], [5]]

list(it.chain.from_iterable(nested))

# => [1, 2, 3, 4, 5]

# from_iterable consumes the outer input lazily.

rows = (range(n) for n in range(4))

list(it.chain.from_iterable(rows))

# => [0, 0, 1, 0, 1, 2]


# -----------------------------------------------------------------------------
# 10. accumulate()
# -----------------------------------------------------------------------------

numbers = [1, 2, 3, 4]

list(it.accumulate(numbers))

# => [1, 3, 6, 10]

list(it.accumulate(numbers, initial=0))

# => [0, 1, 3, 6, 10]

list(it.accumulate(numbers, op.mul))

# => [1, 2, 6, 24]

list(it.accumulate([5, 2, 8, 1, 9], max))

# => [5, 5, 8, 8, 9]

list(it.accumulate([5, 2, 8, 1, 9], min))

# => [5, 2, 2, 1, 1]

list(it.accumulate([], initial=100))

# => [100]

# reduce returns the final accumulator.
# accumulate yields intermediate accumulators.


# -----------------------------------------------------------------------------
# 11. starmap()
# -----------------------------------------------------------------------------

pairs = [(2, 3), (3, 2), (10, 2)]

list(it.starmap(pow, pairs))

# => [8, 9, 100]

list(it.starmap(op.add, [(1, 2), (3, 4)]))

# => [3, 7]

# starmap expands every record into positional arguments.

[pow(*pair) for pair in pairs]

# => [8, 9, 100]


# -----------------------------------------------------------------------------
# 12. zip_longest()
# -----------------------------------------------------------------------------

list(it.zip_longest([1, 2, 3], "AB"))

# => [(1, 'A'), (2, 'B'), (3, None)]

list(it.zip_longest([1, 2, 3], "AB", fillvalue="-"))

# => [(1, 'A'), (2, 'B'), (3, '-')]

# At least one infinite input produces an infinite result.
# Use islice when necessary.

list(it.islice(it.zip_longest("AB", it.count()), 4))

# => [('A', 0), ('B', 1), (None, 2), (None, 3)]


# -----------------------------------------------------------------------------
# 13. pairwise()
# -----------------------------------------------------------------------------

list(it.pairwise("ABCDE"))

# => [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'E')]

list(it.pairwise([]))           # => []
list(it.pairwise([1]))          # => []

numbers = [10, 15, 20, 13]

[b - a for a, b in it.pairwise(numbers)]

# => [5, 5, -7]

all(a <= b for a, b in it.pairwise([1, 2, 2, 5]))

# => True


# -----------------------------------------------------------------------------
# 14. batched() — Python 3.12+
# -----------------------------------------------------------------------------

list(it.batched("ABCDEFG", 3))

# => [('A', 'B', 'C'), ('D', 'E', 'F'), ('G',)]

list(it.batched(range(6), 2))

# => [(0, 1), (2, 3), (4, 5)]

# strict=True — Python 3.13+

list(it.batched(range(6), 2, strict=True))

# => [(0, 1), (2, 3), (4, 5)]

# list(it.batched(range(5), 2, strict=True))
# ValueError, incomplete final batch.

# list(it.batched(range(5), 0))
# ValueError, n must be at least 1.


# -----------------------------------------------------------------------------
# 15. groupby()
# -----------------------------------------------------------------------------

data = "AAABBCCCCAA"

[(key, list(group)) for key, group in it.groupby(data)]

# => [
#     ('A', ['A', 'A', 'A']),
#     ('B', ['B', 'B']),
#     ('C', ['C', 'C', 'C', 'C']),
#     ('A', ['A', 'A']),
# ]

# groupby combines consecutive equal keys.

[(key, list(group)) for key, group in it.groupby("ABA")]

# => [('A', ['A']), ('B', ['B']), ('A', ['A'])]

# Sort first when all equal keys should share one group.

[(key, list(group)) for key, group in it.groupby(sorted("ABA"))]

# => [('A', ['A', 'A']), ('B', ['B'])]

# Group records.

people = [
    ("Ada", "London"),
    ("Grace", "New York"),
    ("Alan", "London"),
]

city = op.itemgetter(1)

people.sort(key=city)

for location, group in it.groupby(people, key=city):
    print(location, [name for name, _ in group])

# London ['Ada', 'Alan']
# New York ['Grace']

# Groups share the same underlying iterator.

groups = it.groupby("AABB")

key1, group1 = next(groups)
key2, group2 = next(groups)

list(group1)                    # => []
list(group2)                    # => ['B', 'B']

# Consume or materialize a group before advancing to the next group.


# -----------------------------------------------------------------------------
# 16. tee()
# -----------------------------------------------------------------------------

source = iter([1, 2, 3])

a, b = it.tee(source)

next(a)                         # => 1
next(a)                         # => 2

next(b)                         # => 1

list(a)                         # => [3]
list(b)                         # => [2, 3]

# Create more than two independent consumers.

a, b, c = it.tee(range(3), 3)

list(a)                         # => [0, 1, 2]
list(b)                         # => [0, 1, 2]
list(c)                         # => [0, 1, 2]

# tee buffers values needed by slower consumers.
# Large differences in consumption can require substantial memory.
# Avoid consuming the original iterator after splitting it.


# =============================================================================
# 28D. COMBINATORIC ITERATORS
# =============================================================================

# -----------------------------------------------------------------------------
# 17. product()
# -----------------------------------------------------------------------------

# Cartesian product

list(it.product([1, 2], ["A", "B"]))

# => [(1, 'A'), (1, 'B'), (2, 'A'), (2, 'B')]

# Equivalent to nested loops.

[(x, y) for x in [1, 2] for y in ["A", "B"]]

# Repeated products

list(it.product("AB", repeat=2))

# => [('A', 'A'), ('A', 'B'), ('B', 'A'), ('B', 'B')]

["".join(pair) for pair in it.product("01", repeat=3)]

# => ['000', '001', '010', '011', '100', '101', '110', '111']

list(it.product())              # => [()]
list(it.product("AB", []))      # => []

# product materializes its input pools before producing combinations.
# Use finite input pools.


# -----------------------------------------------------------------------------
# 18. permutations()
# -----------------------------------------------------------------------------

# Order matters. Input positions cannot be reused.

list(it.permutations("ABC", 2))

# => [
#     ('A', 'B'), ('A', 'C'),
#     ('B', 'A'), ('B', 'C'),
#     ('C', 'A'), ('C', 'B'),
# ]

["".join(p) for p in it.permutations("ABC")]

# => ['ABC', 'ACB', 'BAC', 'BCA', 'CAB', 'CBA']

list(it.permutations("AB", 3))  # => []
list(it.permutations("AB", 0))  # => [()]


# -----------------------------------------------------------------------------
# 19. combinations()
# -----------------------------------------------------------------------------

# Order does not distinguish combinations.
# Input positions cannot be reused.

list(it.combinations("ABC", 2))

# => [('A', 'B'), ('A', 'C'), ('B', 'C')]

list(it.combinations("ABC", 3))

# => [('A', 'B', 'C')]

list(it.combinations("ABC", 0))

# => [()]

# Equal values at different positions remain distinct choices.

list(it.combinations("AAB", 2))

# => [('A', 'A'), ('A', 'B'), ('A', 'B')]


# -----------------------------------------------------------------------------
# 20. combinations_with_replacement()
# -----------------------------------------------------------------------------

list(it.combinations_with_replacement("ABC", 2))

# => [
#     ('A', 'A'),
#     ('A', 'B'),
#     ('A', 'C'),
#     ('B', 'B'),
#     ('B', 'C'),
#     ('C', 'C'),
# ]

# Comparing result counts

import math

n = 5
r = 3

len(list(it.product(range(n), repeat=r)))
# => 125

n ** r                          # => 125

len(list(it.permutations(range(n), r)))
# => 60

math.perm(n, r)                 # => 60

len(list(it.combinations(range(n), r)))
# => 10

math.comb(n, r)                 # => 10

len(list(it.combinations_with_replacement(range(n), r)))
# => 35

math.comb(n + r - 1, r)         # => 35

# Operation                       Order matters    Position reuse
#
# product                         Yes              Yes
# permutations                    Yes              No
# combinations                    No               No
# combinations_with_replacement   No               Yes

# All 20 public itertools callables covered.


# =============================================================================
# 29. MODULES AND IMPORTS
# =============================================================================

# A module is a namespace containing Python definitions and statements.
# A Python source file can serve as a module.


# -----------------------------------------------------------------------------
# 29.1 Importing modules
# -----------------------------------------------------------------------------

import math

math.pi                         # => 3.141592653589793
math.sqrt(16)                   # => 4.0
math.factorial(5)               # => 120

# Module aliases

import math as m

m.sqrt(25)                      # => 5.0

# Multiple modules

import math
import statistics

# Also legal

import math, statistics

# Import selected names

from math import sqrt, pi, factorial

sqrt(36)                        # => 6.0
factorial(5)                    # => 120

# Rename imported names

from math import sqrt as square_root

square_root(49)                 # => 7.0

# Multiline imports

from math import (
    ceil,
    floor,
    sqrt,
    pi,
)

ceil(3.2)                       # => 4
floor(3.8)                      # => 3


# -----------------------------------------------------------------------------
# 29.2 Module objects
# -----------------------------------------------------------------------------

import math

type(math)                      # => <class 'module'>

math.__name__                   # => 'math'

math.__doc__                    # Module documentation

math.__spec__                   # Import specification

dir(math)                       # Names available in the module

vars(math)                      # Module namespace dictionary

"sqrt" in vars(math)            # => True

# Many file-based modules also define __file__.
# Built-in modules and some other modules may lack it.


# -----------------------------------------------------------------------------
# 29.3 Creating a module
# -----------------------------------------------------------------------------

# Imagine the following files in the same directory.
#
# project/
#     pricing.py
#     main.py


# FILE — pricing.py

"""Ticket pricing utilities."""

ADULT_PRICE = 1250
CHILD_PRICE = 750

def calculate_price(category, quantity):
    if category == "adult":
        return ADULT_PRICE * quantity

    if category == "child":
        return CHILD_PRICE * quantity

    raise ValueError("Unknown category")


# FILE — main.py

import pricing

pricing.ADULT_PRICE

# => 1250

pricing.calculate_price("adult", 3)

# => 3750

# Alternative import

from pricing import calculate_price

calculate_price("child", 4)

# => 3000


# -----------------------------------------------------------------------------
# 29.4 Imported names and shared objects
# -----------------------------------------------------------------------------

# FILE — settings.py

theme = "dark"

users = ["Ada"]


# FILE — main.py

import settings

from settings import theme, users

theme                           # => 'dark'

settings.theme = "light"

settings.theme                  # => 'light'
theme                           # => 'dark'

# from ... import ... creates a separate binding.

settings.users.append("Grace")

users                           # => ['Ada', 'Grace']

# Both names still refer to the same mutable list.

settings.users = ["Alan"]

users                           # => ['Ada', 'Grace']
settings.users                  # => ['Alan']


# -----------------------------------------------------------------------------
# 29.5 Wildcard imports
# -----------------------------------------------------------------------------

# from math import *

# This imports public names into the current namespace.
# Name collisions become harder to identify.

# A module can explicitly define exported names.

# FILE — utilities.py

__all__ = ["add", "subtract"]

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def _internal():
    return "Internal"


# FILE — main.py

# from utilities import *

# add and subtract become available.
# _internal is excluded from the wildcard import.

# Explicit imports can still retrieve internal names.

# from utilities import _internal

# Without __all__, wildcard imports normally omit names beginning with _.

# Wildcard imports are restricted to module scope.

# def broken():
#     from math import *
#
# SyntaxError


# -----------------------------------------------------------------------------
# 29.6 Local imports
# -----------------------------------------------------------------------------

def square_root(number):
    import math
    return math.sqrt(number)


square_root(81)                 # => 9.0

# The import binds math in the function's local namespace.
# The underlying module is normally retrieved from the import cache.


# =============================================================================
# 30. PACKAGES AND NAMESPACES
# =============================================================================

# A package organizes related modules.
#
# project/
#     main.py
#     observatory/
#         __init__.py
#         pricing.py
#         bookings.py
#         reports/
#             __init__.py
#             daily.py


# -----------------------------------------------------------------------------
# 30.1 Absolute imports
# -----------------------------------------------------------------------------

import observatory.pricing

observatory.pricing.calculate_price("adult", 2)

from observatory import pricing

pricing.calculate_price("adult", 2)

from observatory.pricing import calculate_price

calculate_price("adult", 2)

from observatory.reports import daily

# Absolute imports begin with a top-level module or package name.


# -----------------------------------------------------------------------------
# 30.2 Relative imports
# -----------------------------------------------------------------------------

# FILE — observatory/bookings.py

from .pricing import calculate_price

from . import pricing

# FILE — observatory/reports/daily.py

from ..pricing import calculate_price

from .. import bookings

# .       Current package
# ..      Parent package
# ...     Parent of the parent package

# Relative imports require a valid package context.

# import .pricing                # SyntaxError

# Use the from ... import ... form.


# -----------------------------------------------------------------------------
# 30.3 Package initialization
# -----------------------------------------------------------------------------

# FILE — observatory/__init__.py

from .pricing import calculate_price

__all__ = ["calculate_price"]


# FILE — main.py

from observatory import calculate_price

calculate_price("adult", 3)

# Importing a regular package executes its __init__.py.


# -----------------------------------------------------------------------------
# 30.4 Namespace packages
# -----------------------------------------------------------------------------

# Regular package
#
# observatory/
#     __init__.py
#     pricing.py
#
# Namespace package
#
# directory_one/
#     observatory/
#         pricing.py
#
# directory_two/
#     observatory/
#         reports.py
#
# Without __init__.py, compatible directories can contribute portions
# of one namespace package when their parents are on the import path.


# =============================================================================
# 31. IMPORT INTERNALS
# =============================================================================

# -----------------------------------------------------------------------------
# 31.1 Module caching
# -----------------------------------------------------------------------------

import sys
import math

"math" in sys.modules                   # => True

sys.modules["math"] is math             # => True

import math as first
import math as second

first is second                         # => True

# Module-level code normally executes once per loaded module object.

# FILE — example.py

print("Initializing example")


# FILE — main.py

import example                          # Initializing example
import example                          # No additional output


# -----------------------------------------------------------------------------
# 31.2 Module search paths
# -----------------------------------------------------------------------------

import sys

sys.path                                # Module search paths

sys.builtin_module_names                # Built-in module names

sys.stdlib_module_names                 # Standard-library module names

"math" in sys.stdlib_module_names       # => True

# Avoid naming your own files after standard-library modules.
#
# Examples of potentially confusing filenames
#
# random.py
# json.py
# typing.py
# statistics.py
# functools.py

# A local file can shadow the intended module.


# -----------------------------------------------------------------------------
# 31.3 Dynamic imports with importlib
# -----------------------------------------------------------------------------

import importlib

module_name = "math"

module = importlib.import_module(module_name)

module.sqrt(81)                         # => 9.0

module is math                          # => True

decimal_module = importlib.import_module("decimal")

decimal_module.Decimal("1.25")

# => Decimal('1.25')

# Resolve a relative name when its package is known.

abc = importlib.import_module(".abc", package="collections")

abc.Iterable


# -----------------------------------------------------------------------------
# 31.4 Finding modules
# -----------------------------------------------------------------------------

from importlib.util import find_spec

find_spec("math") is not None           # => True

find_spec("an_unknown_module_12345") is None

# => True, assuming no such installed module

# Looking up a nested module may import its parent package.


# -----------------------------------------------------------------------------
# 31.5 __import__()
# -----------------------------------------------------------------------------

# The built-in import mechanism.

module = __import__("math")

module.sqrt(25)                         # => 5.0

# With a dotted name and an empty fromlist, the top package is returned.

module = __import__("collections.abc")

module.__name__                         # => 'collections'

# A nonempty fromlist requests the named submodule.

module = __import__("collections.abc", fromlist=["Iterable"])

module.__name__                         # => 'collections.abc'

# importlib.import_module() is the usual API for dynamic imports.


# -----------------------------------------------------------------------------
# 31.6 Reloading a module
# -----------------------------------------------------------------------------

import importlib

import settings

importlib.reload(settings)

# Re-executes the module's code in its existing module namespace.

# Earlier from-import bindings are not automatically refreshed.
#
# from settings import theme
# importlib.reload(settings)
#
# theme can still refer to its earlier object.

# Reloading can also leave old names in the namespace if they were
# removed from the new source.


# -----------------------------------------------------------------------------
# 31.7 Circular imports
# -----------------------------------------------------------------------------

# FILE — a.py

# from b import function_b
#
# def function_a():
#     return "A"


# FILE — b.py

# from a import function_a
#
# def function_b():
#     return "B"

# A module enters sys.modules before its body finishes.
# A circular import can encounter a partially initialized module.

# Common solutions
#
# Move shared behavior into a third module.
# Import the module and access attributes after initialization.
# Move an import inside a function when delayed access is appropriate.


# -----------------------------------------------------------------------------
# 31.8 Compiled bytecode
# -----------------------------------------------------------------------------

# Python may cache compiled modules under __pycache__.
#
# project/
#     pricing.py
#     __pycache__/
#         pricing.cpython-314.pyc
#
# .py       Python source code
# .pyc      Cached compiled bytecode
#
# Python bytecode and compilation internals are studied in Part 6.


# =============================================================================
# 32. PROGRAM ENTRY POINTS
# =============================================================================

# -----------------------------------------------------------------------------
# 32.1 __name__
# -----------------------------------------------------------------------------

# FILE — example.py

print(__name__)

# Executed directly
#
# python example.py
#
# Output
# __main__

# Imported by another module
#
# import example
#
# Output
# example


# -----------------------------------------------------------------------------
# 32.2 The main guard
# -----------------------------------------------------------------------------

def add(a, b):
    return a + b


def main():
    print(add(2, 3))


if __name__ == "__main__":
    main()

# Direct execution calls main().
# Importing the module makes add() and main() available.


# -----------------------------------------------------------------------------
# 32.3 Exit status
# -----------------------------------------------------------------------------

def main():
    print("Finished")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# A zero exit status conventionally indicates success.
# A nonzero exit status conventionally indicates failure.


# -----------------------------------------------------------------------------
# 32.4 Command-line arguments
# -----------------------------------------------------------------------------

import sys

# Terminal command
#
# python program.py Ada 25

sys.argv

# Typically ['program.py', 'Ada', '25']

def main(arguments):
    if len(arguments) != 2:
        print("Usage: python program.py NAME AGE")
        return 1

    name, age_text = arguments

    try:
        age = int(age_text)
    except ValueError:
        print("Age must be an integer")
        return 1

    print(f"{name} is {age}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

# Part 5 covers argparse and complete command-line applications.


# -----------------------------------------------------------------------------
# 32.5 Running packages with -m
# -----------------------------------------------------------------------------

# Package layout
#
# observatory/
#     __init__.py
#     __main__.py
#     pricing.py

# FILE — observatory/__main__.py

from .pricing import calculate_price

def main():
    print(calculate_price("adult", 3))


if __name__ == "__main__":
    main()


# From the parent directory, run
#
# python -m observatory
#
# Python executes observatory/__main__.py with package context.

# Also possible
#
# python -m observatory.pricing
#
# Direct execution of a package's internal file can break relative imports.


# =============================================================================
# 33. FUNCTIONAL PROGRAMMING PATTERNS
# =============================================================================

# -----------------------------------------------------------------------------
# 33.1 Function pipelines
# -----------------------------------------------------------------------------

def pipe(value, *functions):
    for function in functions:
        value = function(value)

    return value


pipe("  PYTHON  ", str.strip, str.lower)

# => 'python'

pipe(" 42 ", str.strip, int, lambda x: x * 2)

# => 84

pipe(
    "  Hello   Python World  ",
    str.strip,
    str.casefold,
    str.split,
    "-".join,
)

# => 'hello-python-world'


# -----------------------------------------------------------------------------
# 33.2 Build a reusable pipeline
# -----------------------------------------------------------------------------

def pipeline(*functions):
    def process(value):
        for function in functions:
            value = function(value)

        return value

    return process


normalize = pipeline(
    str.strip,
    str.casefold,
    str.split,
    "-".join,
)

normalize("  Learn Python  ")           # => 'learn-python'
normalize(" HELLO   WORLD ")            # => 'hello-world'


# -----------------------------------------------------------------------------
# 33.3 Predicate composition
# -----------------------------------------------------------------------------

def all_of(*predicates):
    def check(value):
        return all(predicate(value) for predicate in predicates)

    return check


def any_of(*predicates):
    def check(value):
        return any(predicate(value) for predicate in predicates)

    return check


def negate(predicate):
    def check(value):
        return not predicate(value)

    return check


positive = lambda x: x > 0
even = lambda x: x % 2 == 0

positive_even = all_of(positive, even)

positive_even(4)                # => True
positive_even(-4)               # => False
positive_even(3)                # => False

odd = negate(even)

odd(5)                         # => True

list(filter(positive_even, [-4, -3, 0, 1, 2, 3, 4]))

# => [2, 4]


# -----------------------------------------------------------------------------
# 33.4 Function factories for validation
# -----------------------------------------------------------------------------

def between(lower, upper):
    return lambda value: lower <= value <= upper


valid_age = between(0, 120)
valid_score = between(0, 100)
valid_quantity = between(1, 8)

valid_age(25)                   # => True
valid_score(110)                # => False
valid_quantity(0)               # => False

def has_length(minimum, maximum):
    return lambda text: minimum <= len(text) <= maximum


valid_username = all_of(
    has_length(3, 15),
    str.isascii,
    str.isidentifier,
    lambda name: name[0].isalpha(),
)

valid_username("Ada")           # => True
valid_username("123Ada")        # => False
valid_username("")              # => False

# all() short-circuits before indexing an empty string.


# -----------------------------------------------------------------------------
# 33.5 Currying
# -----------------------------------------------------------------------------

# Curried functions receive arguments through successive calls.

def add(a):
    def add_b(b):
        return a + b

    return add_b


add(2)(3)                       # => 5

add_ten = add(10)

add_ten(5)                      # => 15

# Three arguments

def multiply(a):
    def by_b(b):
        def by_c(c):
            return a * b * c

        return by_c

    return by_b


multiply(2)(3)(4)               # => 24

# Partial application pre-fills arguments of an existing callable.
# Currying changes how a function receives its arguments.


# -----------------------------------------------------------------------------
# 33.6 Memoization without functools
# -----------------------------------------------------------------------------

def memoize(function):
    cache = {}

    @wraps(function)
    def wrapper(*args):
        if args not in cache:
            cache[args] = function(*args)

        return cache[args]

    return wrapper


@memoize
def fibonacci(n):
    if n < 2:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


fibonacci(30)                   # => 832040

# This educational implementation supports hashable positional arguments.
# functools provides more complete caching behavior.


# -----------------------------------------------------------------------------
# 33.7 Event callbacks
# -----------------------------------------------------------------------------

listeners = []

def subscribe(function):
    listeners.append(function)
    return function


def publish(event):
    for listener in tuple(listeners):
        listener(event)


@subscribe
def print_event(event):
    print("Received", event)


@subscribe
def uppercase_event(event):
    print(event.upper())


publish("booking confirmed")

# Received booking confirmed
# BOOKING CONFIRMED

# The tuple snapshot allows listeners to be added or removed
# without changing which callbacks run during the current publication.


# -----------------------------------------------------------------------------
# 33.8 Lazy chunk processing
# -----------------------------------------------------------------------------

from itertools import batched

def process_batches(records, size=100):
    for batch in batched(records, size):
        yield sum(batch)


list(process_batches(range(1, 11), size=3))

# => [6, 15, 24, 10]


# -----------------------------------------------------------------------------
# 33.9 Peek at an iterator without losing its first value
# -----------------------------------------------------------------------------

from itertools import chain

MISSING = object()

def peek(iterable):
    iterator = iter(iterable)

    first = next(iterator, MISSING)

    if first is MISSING:
        return MISSING, iter(())

    return first, chain((first,), iterator)


first, remaining = peek(iter([10, 20, 30]))

first                           # => 10
list(remaining)                 # => [10, 20, 30]


# -----------------------------------------------------------------------------
# 33.10 Distinct elements from a stream
# -----------------------------------------------------------------------------

def unique_everseen(items):
    seen = set()

    for item in items:
        if item not in seen:
            seen.add(item)
            yield item


list(unique_everseen([3, 1, 3, 2, 1, 4]))

# => [3, 1, 2, 4]

# Lazy output does not guarantee constant auxiliary memory.
# The seen set grows with the number of distinct values.


# =============================================================================
# 34. PART 3 PROJECT — STREAMING OBSERVATORY BOOKING REPORTS
# =============================================================================

# Build on Part 2's booking application.
#
# Convert requests into booking events.
# Produce results lazily.
# Generate running and final reports.
# Organize the application into reusable modules.
#
# The examples use case-sensitive customer names after whitespace cleaning.


# -----------------------------------------------------------------------------
# 34.1 Application structure
# -----------------------------------------------------------------------------

# project/
#     observatory/
#         __init__.py
#         __main__.py
#         events.py
#         reports.py


# -----------------------------------------------------------------------------
# 34.2 FILE — observatory/events.py
# -----------------------------------------------------------------------------

from collections import deque


def booking_events(requests, *, layout=("A1", "A2")):
    """Yield booking outcomes one event at a time."""

    seats = tuple(layout)

    if any(not isinstance(s, str) or not s.strip() for s in seats):
        raise ValueError("Each seat needs a name")

    if len(seats) != len(set(seats)):
        raise ValueError("Duplicate seat")

    booked = {}
    waiting = deque()
    queued = set()

    for request in requests:

        match request:
            case [("book" | "cancel") as action, str() as raw] if raw.strip():
                name = raw.strip()

            case _:
                yield "invalid", request
                continue

        if action == "book":

            if name in booked or name in queued:
                yield "duplicate", name
                continue

            occupied = set(booked.values())

            free = next(
                (seat for seat in seats if seat not in occupied),
                None,
            )

            if free is None:
                waiting.append(name)
                queued.add(name)

                yield "waiting", name

            else:
                booked[name] = free

                yield "booked", name, free

        elif name in booked:

            seat = booked.pop(name)

            yield "cancelled", name, seat

            if waiting:
                guest = waiting.popleft()
                queued.remove(guest)
                booked[guest] = seat

                yield "promoted", guest, seat

        elif name in queued:

            waiting.remove(name)
            queued.remove(name)

            yield "removed from waitlist", name

        else:
            yield "unknown", name


# -----------------------------------------------------------------------------
# 34.3 Inspect the generated events
# -----------------------------------------------------------------------------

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

events = booking_events(requests)

next(events)

# => ('booked', 'Mia', 'A1')

next(events)

# => ('booked', 'Noor', 'A2')

next(events)

# => ('waiting', 'Ivy')

list(events)

# => [
#     ('duplicate', 'Ivy'),
#     ('waiting', 'Leo'),
#     ('cancelled', 'Mia', 'A1'),
#     ('promoted', 'Ivy', 'A1'),
#     ('unknown', 'Zoe'),
#     ('invalid', ('book',)),
# ]

# A cancellation can produce two separate events.


# -----------------------------------------------------------------------------
# 34.4 FILE — observatory/reports.py
# -----------------------------------------------------------------------------

from collections import namedtuple
from functools import reduce
from itertools import accumulate


Report = namedtuple(
    "Report",
    ["occupied", "waiting", "peak", "rejected"],
)

EMPTY = Report(0, 0, 0, 0)


def advance(state, event):
    """Calculate the next report from one booking event."""

    occupied, waiting, peak, rejected = state

    match event:

        case ("booked", _, _):
            occupied += 1

        case ("waiting", _):
            waiting += 1

        case ("cancelled", _, _):
            occupied -= 1

        case ("promoted", _, _):
            waiting -= 1
            occupied += 1

        case ("removed from waitlist", _):
            waiting -= 1

        case ("invalid" | "unknown" | "duplicate", _):
            rejected += 1

        case _:
            raise ValueError(f"Unexpected event {event!r}")

    if occupied < 0 or waiting < 0:
        raise ValueError("Inconsistent event stream")

    return Report(
        occupied,
        waiting,
        max(peak, waiting),
        rejected,
    )


def summarize(events):
    """Consume events once and return the final report."""
    return reduce(advance, events, EMPTY)


def snapshots(events):
    """Yield the initial report and each subsequent update."""
    return accumulate(events, advance, initial=EMPTY)


# -----------------------------------------------------------------------------
# 34.5 Use the individual report function
# -----------------------------------------------------------------------------

state = EMPTY

state

# => Report(occupied=0, waiting=0, peak=0, rejected=0)

state = advance(state, ("booked", "Mia", "A1"))

state

# => Report(occupied=1, waiting=0, peak=0, rejected=0)

state = advance(state, ("waiting", "Ivy"))

state

# => Report(occupied=1, waiting=1, peak=1, rejected=0)


# -----------------------------------------------------------------------------
# 34.6 Final reports using reduce()
# -----------------------------------------------------------------------------

events = booking_events(requests)

report = summarize(events)

report

# => Report(occupied=2, waiting=1, peak=2, rejected=3)

report.occupied                 # => 2
report.waiting                  # => 1
report.peak                     # => 2
report.rejected                 # => 3

list(events)                    # => []

# summarize consumed the event stream exactly once.


# -----------------------------------------------------------------------------
# 34.7 Live reports using accumulate()
# -----------------------------------------------------------------------------

events = booking_events(requests)

for state in snapshots(events):
    print(state)

# Report(occupied=0, waiting=0, peak=0, rejected=0)
# Report(occupied=1, waiting=0, peak=0, rejected=0)
# Report(occupied=2, waiting=0, peak=0, rejected=0)
# Report(occupied=2, waiting=1, peak=1, rejected=0)
# Report(occupied=2, waiting=1, peak=1, rejected=1)
# Report(occupied=2, waiting=2, peak=2, rejected=1)
# Report(occupied=1, waiting=2, peak=2, rejected=1)
# Report(occupied=2, waiting=1, peak=2, rejected=1)
# Report(occupied=2, waiting=1, peak=2, rejected=2)
# Report(occupied=2, waiting=1, peak=2, rejected=3)

# snapshots yields one initial state plus one state per event.


# -----------------------------------------------------------------------------
# 34.8 Filter specific events
# -----------------------------------------------------------------------------

events = booking_events(requests)

promotions = (
    event
    for event in events
    if event[0] == "promoted"
)

list(promotions)

# => [('promoted', 'Ivy', 'A1')]

# Count rejection categories.

from collections import Counter

events = booking_events(requests)

rejections = Counter(
    event[0]
    for event in events
    if event[0] in {"invalid", "unknown", "duplicate"}
)

rejections

# => Counter({'duplicate': 1, 'unknown': 1, 'invalid': 1})


# -----------------------------------------------------------------------------
# 34.9 Empty input and cancellation edge cases
# -----------------------------------------------------------------------------

summarize(booking_events([]))

# => Report(occupied=0, waiting=0, peak=0, rejected=0)

requests = [
    ("book", "A"),
    ("book", "B"),
    ("cancel", "B"),
    ("cancel", "A"),
]

summarize(booking_events(requests, layout=("X",)))

# => Report(occupied=0, waiting=0, peak=1, rejected=0)

requests = [
    ("book", "A"),
    ("book", "A"),
]

summarize(booking_events(requests, layout=()))

# => Report(occupied=0, waiting=1, peak=1, rejected=1)


# -----------------------------------------------------------------------------
# 34.10 Process 100,000 events lazily
# -----------------------------------------------------------------------------

from itertools import repeat, islice

requests = repeat(("book", "Ada"))

events = booking_events(requests)

first_hundred_thousand = islice(events, 100_000)

summarize(first_hundred_thousand)

# => Report(occupied=1, waiting=0, peak=0, rejected=99999)

# The first booking succeeds.
# Every later booking is a duplicate.

# The report calculation retains a fixed number of counters.
# The booking processor retains active customers and waiting customers.
# Neither stage needs to retain the full event history.


# -----------------------------------------------------------------------------
# 34.11 FILE — observatory/__init__.py
# -----------------------------------------------------------------------------

from .events import booking_events
from .reports import summarize, snapshots

__all__ = [
    "booking_events",
    "summarize",
    "snapshots",
]


# -----------------------------------------------------------------------------
# 34.12 FILE — observatory/__main__.py
# -----------------------------------------------------------------------------

import sys

from .events import booking_events
from .reports import summarize


def main():
    requests = (
        tuple(line.split(maxsplit=1))
        for line in sys.stdin
        if line.strip()
    )

    events = booking_events(requests)

    report = summarize(events)

    print(report)


if __name__ == "__main__":
    main()


# -----------------------------------------------------------------------------
# 34.13 Running the application
# -----------------------------------------------------------------------------

# From the directory containing observatory/
#
# python -m observatory
#
# Example input
#
# book Mia
# book Noor
# book Ivy
# cancel Mia
#
# End the input stream with Ctrl+D on Unix-like terminals,
# or Ctrl+Z followed by Enter on Windows terminals.
#
# Output
#
# Report(occupied=2, waiting=0, peak=1, rejected=0)
#
# The package entry point and sample reports were checked on Python 3.14.
# This version handles sequential requests in memory.
# Parts 5 and 6 add persistence, failure handling and concurrency.


# =============================================================================
# 35. PART 3 MASTERY EXERCISES
# =============================================================================

# Attempt these independently before consulting earlier examples.


# =============================================================================
# A. PREDICT THE OUTPUT
# =============================================================================

# 01.

def f(a, b=2):
    return a * b


f(3)
f(3, 4)
f(b=5, a=2)


# 02.

def f(a, /, b=2, *, c=3):
    return a, b, c


f(1)
f(1, 4, c=5)
f(1, b=10)


# 03.

def f(a, *args, **kwargs):
    return a, args, kwargs


f(1, 2, 3, x=10, y=20)


# 04.

def f(a, /, **kwargs):
    return a, kwargs


f(1, a=2)


# 05.

def append_value(x, values=[]):
    values.append(x)
    return values


append_value(1)
append_value(2)
append_value(3, [])
append_value(4)


# 06.

x = 10

def f(a=x):
    return a, x


x = 50

f()


# 07.

x = 10

def outer():
    x = 20

    def inner():
        return x

    return inner


function = outer()

x = 30

function()


# 08.

functions = [lambda: i for i in range(4)]

[function() for function in functions]


# 09.

functions = [lambda i=i: i for i in range(4)]

[function() for function in functions]


# 10.

def make_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


a = make_counter()
b = make_counter()

a(), a(), b(), a(), b()


# 11.

def generator():
    yield 10
    yield 20
    return 30


list(generator())


# 12.

g = (x ** 2 for x in range(5))

next(g)
next(g)
list(g)
list(g)


# 13.

data = [1, 2, 3]

g = (x * 2 for x in data)

data.append(4)

list(g)


# 14.

factor = 2

g = (x * factor for x in range(4))

factor = 10

list(g)


# 15.

list(map(pow, [2, 3], [3, 2]))


# 16.

list(filter(None, [0, 1, None, False, "0", [], [0]]))


# 17.

reduce(op.sub, [20, 5, 3])


# 18.

list(it.accumulate([2, 3, 4], op.mul, initial=1))


# 19.

source = iter([1, 2, 3, 0, 4])

list(it.takewhile(bool, source))
list(source)


# 20.

[(key, list(group)) for key, group in it.groupby("AABBAA")]


# 21.

list(it.product("AB", repeat=2))


# 22.

list(it.combinations("AAB", 2))


# 23.

def child():
    yield 1
    return 10


def parent():
    result = yield from child()
    yield result + 5


list(parent())


# 24.

def decorator(function):
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs) * 2

    return wrapper


@decorator
@decorator
def value():
    return 5


value()


# 25.

def example():
    x = yield 10
    yield x * 2


g = example()

next(g)
g.send(7)


# =============================================================================
# B. DEBUG THE FOLLOWING EXAMPLES
# =============================================================================

# Bug 1 — Shared default arguments

def register(name, users=[]):
    users.append(name)
    return users


register("Ada")
register("Grace")


# Bug 2 — Local variable referenced before assignment

counter = 0

def increment():
    counter += 1
    return counter


# Bug 3 — Missing return value

def double(x):
    print(x * 2)


result = double(10)
result + 1


# Bug 4 — Late-bound closures

callbacks = []

for i in range(5):
    callbacks.append(lambda: i)


# Bug 5 — Exhausted iterator

numbers = map(int, ["10", "20", "30"])

total = sum(numbers)
largest = max(numbers)


# Bug 6 — Incorrect argument forwarding

def execute(function, *args, **kwargs):
    return function(args, kwargs)


# Bug 7 — Decorator discards the result

def log(function):
    def wrapper(*args, **kwargs):
        print("Calling function")
        function(*args, **kwargs)

    return wrapper


# Bug 8 — Incorrect generator termination

def generate():
    yield 1
    raise StopIteration


# Bug 9 — Unprimed generator

def receiver():
    value = yield
    print(value)


g = receiver()

g.send("Hello")


# Bug 10 — Incorrect grouping assumptions

data = ["apple", "banana", "apricot", "blueberry"]

groups = [
    (key, list(group))
    for key, group in it.groupby(data, key=lambda word: word[0])
]


# Bug 11 — Cached generator object

@ft.cache
def numbers():
    yield from range(5)


list(numbers())
list(numbers())


# Bug 12 — Infinite input materialization

# infinite = it.count()
# numbers = list(infinite)
#
# Explain why this never completes normally.
# Replace it with a bounded consumption strategy.


# =============================================================================
# C. IMPLEMENT THESE FUNCTIONS
# =============================================================================

# 01. Apply a function n times.

def apply_n(function, value, n):
    pass


apply_n(lambda x: x * 2, 3, 4)

# Expected 48


# 02. Create a configurable multiplier using a closure.

def multiplier(factor):
    pass


triple = multiplier(3)

triple(10)                      # Expected 30


# 03. Return independent stateful counters.

def counter(start=0, step=1):
    pass


a = counter(10, 5)

a()                             # Expected 15
a()                             # Expected 20


# 04. Build a function composition utility.

def compose(*functions):
    pass


transform = compose(str.upper, str.strip)

transform("  hello  ")          # Expected 'HELLO'

# Apply the rightmost function first.
# With no functions, return the input unchanged.


# 05. Implement your own lazy map without map().

def my_map(function, iterable):
    pass


list(my_map(lambda x: x * 2, [1, 2, 3]))

# Expected [2, 4, 6]


# 06. Implement your own lazy filter without filter().

def my_filter(predicate, iterable):
    pass


list(my_filter(lambda x: x > 0, [-2, 0, 1, 3]))

# Expected [1, 3]


# 07. Implement reduce without functools.reduce.

def my_reduce(function, iterable, initial):
    pass


my_reduce(op.add, [1, 2, 3], 10)

# Expected 16


# 08. Recursively flatten arbitrarily nested lists and tuples.

def flatten(items):
    pass


list(flatten([1, [2, [3, 4]], (5, 6), "AB"]))

# Expected [1, 2, 3, 4, 5, 6, 'AB']


# 09. Generate an infinite sequence of even numbers.

def even_numbers(start=0):
    pass


list(it.islice(even_numbers(), 5))

# Expected [0, 2, 4, 6, 8]


# 10. Produce running averages lazily.

def running_average(numbers):
    pass


list(running_average([10, 20, 30, 40]))

# Expected [10.0, 15.0, 20.0, 25.0]


# 11. Implement lazy chunks without itertools.batched.

def chunks(iterable, size):
    pass


list(chunks(range(7), 3))

# Expected [(0, 1, 2), (3, 4, 5), (6,)]


# 12. Implement a lazy sliding window.

def sliding_window(iterable, size):
    pass


list(sliding_window([1, 2, 3, 4, 5], 3))

# Expected [(1, 2, 3), (2, 3, 4), (3, 4, 5)]


# 13. Create a decorator that tracks calls.

def count_calls(function):
    pass


@count_calls
def add(a, b):
    return a + b


add(1, 2)
add(3, 4)

add.calls                       # Expected 2


# 14. Create a decorator that validates return types.

def require_return_type(expected_type):
    pass


@require_return_type(int)
def calculate():
    return 42


calculate()                     # Expected 42

# Raise TypeError if the returned value has the wrong type.


# 15. Create a closure supporting deposit, withdrawal and balance lookup.

def create_account(initial_balance=0):
    pass


deposit, withdraw, balance = create_account(100)

deposit(50)                     # Expected 150
withdraw(25)                    # Expected 125
balance()                       # Expected 125


# 16. Implement a generator supporting send().

def running_total():
    pass


g = running_total()

next(g)                         # Expected 0
g.send(10)                      # Expected 10
g.send(5)                       # Expected 15
g.send(-2)                      # Expected 13
g.close()


# 17. Implement a recursive directory-like traversal.

tree = {
    "documents": {
        "work": {
            "report.txt": None,
        },
        "notes.txt": None,
    },
    "photo.jpg": None,
}

def paths(tree, prefix=""):
    pass


list(paths(tree))

# Expected
# [
#     'documents/work/report.txt',
#     'documents/notes.txt',
#     'photo.jpg',
# ]


# =============================================================================
# D. INDEPENDENT PROJECT — TRANSACTION PROCESSING PIPELINE
# =============================================================================

# Build a small application from the following input.

transactions = [
    "Ada,deposit,1000",
    "Grace,deposit,500",
    "Ada,withdraw,300",
    "Alan,deposit,800",
    "invalid",
    "Grace,withdraw,200",
    "Ada,deposit,100",
    "Alan,withdraw,1000",
]

# Store monetary amounts as integer cents.


# Step 1 — Parse transactions lazily.

def parse_transactions(lines):
    pass


# Step 2 — Validate names, actions and amounts.

def validate_transactions(transactions):
    pass


# Step 3 — Maintain balances and reject overdrafts.

def process_transactions(transactions):
    pass


# Step 4 — Generate running account summaries.

def running_reports(events):
    pass


# Step 5 — Produce a final report.

def final_report(events):
    pass


# Expected final balances

expected = {
    "Ada": 800,
    "Grace": 300,
    "Alan": 800,
}

# Expected rejected transactions
#
# "invalid"
# "Alan,withdraw,1000"

# Additional requirements
#
# 01. Accept an iterable of transaction lines.
# 02. Parse each record only once.
# 03. Use generators between processing stages.
# 04. Keep track of rejected transactions.
# 05. Avoid storing the full transaction history.
# 06. Use functions with explicit parameters.
# 07. Avoid mutable default arguments.
# 08. Preserve function metadata in decorators.
# 09. Record the number of calls to selected functions.
# 10. Produce both intermediate and final reports.
# 11. Separate the implementation into modules.
# 12. Provide a package entry point.
# 13. Handle empty inputs.
# 14. Reject negative deposits and withdrawals.
# 15. Demonstrate processing a generated stream of 100,000 transactions.


# =============================================================================
# E. ADVANCED CHALLENGES
# =============================================================================

# 01. Implement a decorator supporting both @decorator and @decorator().
#
# 02. Implement memoization supporting positional and keyword arguments.
#
# 03. Create a fixed-size LRU cache using OrderedDict.
#
# 04. Implement a decorator that retries a failing operation a limited
#     number of times for selected exception types.
#
# 05. Implement your own enumerate() generator.
#
# 06. Implement your own zip() generator with strict length checking.
#
# 07. Implement your own itertools.accumulate().
#
# 08. Implement your own itertools.pairwise().
#
# 09. Implement your own itertools.chain.from_iterable().
#
# 10. Implement a lazy merge of multiple sorted iterables.
#
# 11. Build a decorator-based command registry.
#
# 12. Write a recursive parser for nested arithmetic expressions.
#
# 13. Implement a function that composes an arbitrary number of
#     transformation functions from left to right.
#
# 14. Create a generator that accepts reset commands using throw().
#
# 15. Implement generator delegation that preserves the delegated
#     generator's return value.
#
# 16. Build a custom iterable with independent simultaneous iterators.
#
# 17. Implement a streaming moving average that stores only k values.
#
# 18. Build a reusable package exporting only its intended public API.
#
# 19. Diagnose and reorganize a deliberately circular import.
#
# 20. Compare eager and lazy processing using execution timing
#     and memory measurements.


# =============================================================================
# PART 3 — MASTERY CHECKLIST
# =============================================================================

# Function mechanics
#
# [ ] Function definitions and calls
# [ ] Positional arguments
# [ ] Keyword arguments
# [ ] Default arguments
# [ ] Mutable default behavior
# [ ] Sentinel objects
# [ ] Positional-only parameters
# [ ] Keyword-only parameters
# [ ] *args and **kwargs
# [ ] Argument unpacking
# [ ] Function binding and evaluation order
# [ ] Return values and side effects
#
# Scope and functions as objects
#
# [ ] LEGB lookup
# [ ] global and nonlocal
# [ ] globals() and locals()
# [ ] First-class functions
# [ ] Higher-order functions
# [ ] Lambda expressions
# [ ] Closures and late binding
# [ ] Recursion
# [ ] Docstrings and annotations
# [ ] Function introspection
#
# Decorators
#
# [ ] Basic decorators
# [ ] Arbitrary argument forwarding
# [ ] Metadata preservation
# [ ] Decorator factories
# [ ] Stacked decorators
# [ ] Decorator execution order
# [ ] Memoization and caching
# [ ] Function registration
#
# Iteration
#
# [ ] Iterables and iterators
# [ ] iter() and next()
# [ ] The iterator protocol
# [ ] Generator functions
# [ ] Generator expressions
# [ ] Lazy execution
# [ ] yield and return
# [ ] yield from
# [ ] send(), throw() and close()
# [ ] Streaming data pipelines
#
# Standard library
#
# [ ] map(), filter() and reduce()
# [ ] operator functions
# [ ] functools utilities
# [ ] All 20 public itertools callables
#
# Program organization
#
# [ ] Modules and imports
# [ ] Packages and namespaces
# [ ] Absolute and relative imports
# [ ] Import caching and circular dependencies
# [ ] Dynamic imports
# [ ] __all__, __name__ and __main__
# [ ] Reusable application structure


# =============================================================================
# COURSE BUILT-IN FUNCTION PROGRESS
# =============================================================================

# PART 1 — 25 built-ins
#
# abs           ascii         bin           bool
# chr           complex       dir           divmod
# float         format        help          hex
# id            input         int           isinstance
# len           oct           ord           pow
# print         repr          round         str
# type

# PART 2 — 20 built-ins
#
# all           any           bytearray     bytes
# dict          enumerate     frozenset     hash
# list          max           memoryview    min
# range         reversed      set           slice
# sorted        sum           tuple         zip

# PART 3 — 8 built-ins
#
# callable      filter        globals       iter
# locals        map           next          __import__

# Total assigned and introduced through Part 3
#
# 53 of 71 built-in functions and constructors.
#
# The remaining 18 have dedicated coverage in Parts 4–6.
# Several have already appeared in introductory examples.


# =============================================================================
# END OF PART 3 OF 6
# =============================================================================
#
# NEXT — PART 4
#
# Object-oriented programming and the Python data model.
#
# Classes, instances, constructors, self, cls, inheritance, composition,
# encapsulation, polymorphism, properties, descriptors, class methods,
# static methods, super(), method resolution order, abstract base classes,
# dataclasses, enums, protocols, generics, type hints, special methods,
# operator overloading, custom containers, metaclasses and introspection.
#
# =============================================================================