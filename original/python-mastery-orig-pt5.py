```python
# =============================================================================
# PYTHON IN SIX PARTS
# PART 5 OF 6 — REAL-WORLD PYTHON, FILES, ERRORS AND TESTING
# =============================================================================
# Python 3.14
#
# Read examples individually, from top to bottom.
# => indicates a result.
# Error examples are intentional.
# Some names are reused to demonstrate different approaches.
#
# Everything in this part uses the Python standard library.
#
# =============================================================================
# CONTENTS
# =============================================================================
#
# 01. Errors and exceptions
# 02. try, except, else and finally
# 03. The complete built-in exception hierarchy
# 04. Exception objects and tracebacks
# 05. Raising and designing exceptions
# 06. Exception chaining
# 07. Exception groups and except*
# 08. Assertions and warnings
#
# 09. Context managers
# 10. Creating context managers
# 11. contextlib
#
# 12. Filesystem paths and pathlib
# 13. Opening and closing files
# 14. Reading and writing text
# 15. Encodings and newlines
# 16. Binary files and seeking
# 17. Buffers and in-memory streams
# 18. Filesystem operations
# 19. Temporary files and directories
#
# 20. JSON
# 21. CSV
# 22. Safe file updates
# 23. Pickle and object serialization
# 24. Regular expressions
#
# 25. Mathematics
# 26. Decimal and Fraction
# 27. Statistics
# 28. Randomness
# 29. Dates, times and time zones
#
# 30. Environment variables and command-line arguments
# 31. argparse
# 32. Running external programs
# 33. SQLite and relational databases
# 34. HTTP, URLs and APIs
#
# 35. compile, eval, exec and abstract syntax trees
# 36. Debugging
# 37. Logging
# 38. Testing with unittest
# 39. Mocking and dependency injection
#
# 40. Project — A persistent observatory booking application
# 41. Project — Automated tests
# 42. Mastery exercises
# 43. Mastery checklist
#
# =============================================================================
# 1. ERRORS AND EXCEPTIONS
# =============================================================================

# -----------------------------------------------------------------------------
# 1.1 Syntax errors
# -----------------------------------------------------------------------------

# Python cannot parse the source code.

# if True
#     print("Hello")
#
# SyntaxError

# def greet(name:
#     print(name)
#
# SyntaxError

# if True:
# print("Hello")
#
# IndentationError

# return 12
#
# SyntaxError outside a function


# A syntax error prevents the source unit from executing.

# print("Before")
# if True print("After")
#
# Neither print executes.


# -----------------------------------------------------------------------------
# 1.2 Runtime exceptions
# -----------------------------------------------------------------------------

# The syntax is legal. Execution fails.

# 10 / 0                    # ZeroDivisionError
# int("hello")              # ValueError
# "10" + 5                  # TypeError
# [1, 2][10]                # IndexError
# {"a": 1}["b"]             # KeyError
# missing_variable          # NameError
# None.upper()              # AttributeError
# open("missing.txt")       # FileNotFoundError, if absent


# -----------------------------------------------------------------------------
# 1.3 Logical errors
# -----------------------------------------------------------------------------

def average_wrong(numbers):
    return sum(numbers) / 2


average_wrong([10, 20, 30])        # => 30.0


def average(numbers):
    return sum(numbers) / len(numbers)


average([10, 20, 30])              # => 20.0

# average([])                      # ZeroDivisionError


# -----------------------------------------------------------------------------
# 1.4 Exceptions interrupt normal execution
# -----------------------------------------------------------------------------

def divide(a, b):
    print("Starting")
    result = a / b
    print("Finished")
    return result


divide(10, 2)
# Starting
# Finished
# => 5.0

# divide(10, 0)
# Starting
# ZeroDivisionError

# "Finished" never executes in the second call.


# -----------------------------------------------------------------------------
# 1.5 Exceptions propagate through function calls
# -----------------------------------------------------------------------------

def bottom():
    return 1 / 0


def middle():
    return bottom()


def top():
    return middle()


# top()
#
# Traceback (most recent call last):
#   ...
#   in top
#   in middle
#   in bottom
# ZeroDivisionError: division by zero


# =============================================================================
# 2. TRY, EXCEPT, ELSE AND FINALLY
# =============================================================================

# -----------------------------------------------------------------------------
# 2.1 Basic exception handling
# -----------------------------------------------------------------------------

try:
    number = int("hello")
except ValueError:
    number = 0

number                              # => 0


def to_int(value):
    try:
        return int(value)
    except ValueError:
        return None


to_int("42")                        # => 42
to_int("abc")                       # => None

# to_int(None)                      # TypeError


# -----------------------------------------------------------------------------
# 2.2 Catch multiple exception types
# -----------------------------------------------------------------------------

def to_int(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


to_int("42")                        # => 42
to_int("abc")                       # => None
to_int(None)                        # => None


# Python 3.14+ permits omitted parentheses here.

try:
    int(None)
except ValueError, TypeError:
    print("Invalid integer")


# Parentheses remain necessary with "as".

try:
    int(None)
except (ValueError, TypeError) as error:
    print(error)


# except ValueError, TypeError as error:
# SyntaxError


# These expressions have different meanings.

(ValueError, TypeError)             # Tuple of exception classes
ValueError or TypeError             # => ValueError

# except ValueError or TypeError:
# Effectively catches only ValueError.


# -----------------------------------------------------------------------------
# 2.3 Multiple handlers
# -----------------------------------------------------------------------------

def calculate(a, b):
    try:
        return int(a) / int(b)
    except ValueError:
        return "Invalid digits"
    except TypeError:
        return "Invalid type"
    except ZeroDivisionError:
        return "Division by zero"


calculate("10", "2")                # => 5.0
calculate("10", "0")                # => "Division by zero"
calculate("ten", "2")               # => "Invalid digits"
calculate(None, "2")                # => "Invalid type"


# -----------------------------------------------------------------------------
# 2.4 Handler order matters
# -----------------------------------------------------------------------------

issubclass(ZeroDivisionError, ArithmeticError)  # => True
issubclass(ArithmeticError, Exception)         # => True


try:
    1 / 0
except ArithmeticError:
    print("Arithmetic problem")
except ZeroDivisionError:
    print("Division by zero")

# Arithmetic problem


try:
    1 / 0
except ZeroDivisionError:
    print("Division by zero")
except ArithmeticError:
    print("Other arithmetic problem")

# Division by zero


# Put specific handlers before general handlers.


# -----------------------------------------------------------------------------
# 2.5 else
# -----------------------------------------------------------------------------

try:
    number = int("42")
except ValueError:
    print("Invalid input")
else:
    print(number * 2)

# 84


try:
    number = int("invalid")
except ValueError:
    print("Invalid input")
else:
    print(number * 2)

# Invalid input


# Exceptions raised in else bypass the preceding handlers.

# try:
#     number = int("0")
# except ZeroDivisionError:
#     print("Caught")
# else:
#     print(10 / number)
#
# ZeroDivisionError


# -----------------------------------------------------------------------------
# 2.6 finally
# -----------------------------------------------------------------------------

try:
    print("Trying")
    1 / 0
except ZeroDivisionError:
    print("Handling")
finally:
    print("Cleaning up")

# Trying
# Handling
# Cleaning up


try:
    print("Trying")
except ValueError:
    print("Handling")
else:
    print("Success")
finally:
    print("Cleaning up")

# Trying
# Success
# Cleaning up


# finally can be used without except.

def example():
    try:
        print("Working")
        return 42
    finally:
        print("Cleaning up")


example()
# Working
# Cleaning up
# => 42


# -----------------------------------------------------------------------------
# 2.7 Control flow inside try
# -----------------------------------------------------------------------------

def demonstrate():
    try:
        print("A")
        return "result"
    except ValueError:
        print("B")
    else:
        print("C")
    finally:
        print("D")


demonstrate()

# A
# D
# => "result"


# else requires normal completion of the try suite.
# return, break and continue skip else.

for n in range(3):
    try:
        if n == 1:
            continue
        print("work", n)
    finally:
        print("cleanup", n)

# work 0
# cleanup 0
# cleanup 1
# work 2
# cleanup 2


for n in range(3):
    try:
        break
    finally:
        print("cleanup")

# cleanup


# -----------------------------------------------------------------------------
# 2.8 Dangerous finally behavior
# -----------------------------------------------------------------------------

# def broken():
#     try:
#         return 10
#     finally:
#         return 20
#
# broken()                          # => 20
#
# CPython 3.14 emits a SyntaxWarning.


# def worse():
#     try:
#         1 / 0
#     finally:
#         return 42
#
# worse()                           # => 42
#
# The exception disappears.


# return, break and continue escaping finally can suppress exceptions.
# Avoid them.


# The return expression is evaluated before finally runs.

def get_numbers():
    values = [1, 2]

    try:
        return values
    finally:
        values.append(3)


get_numbers()                       # => [1, 2, 3]


def get_number():
    value = 10

    try:
        return value
    finally:
        value = 20


get_number()                        # => 10


# -----------------------------------------------------------------------------
# 2.9 Nested exception handling
# -----------------------------------------------------------------------------

try:
    try:
        int("abc")
    except ValueError:
        print("Inner handler")
        raise
except ValueError:
    print("Outer handler")

# Inner handler
# Outer handler


try:
    try:
        1 / 0
    except ZeroDivisionError:
        int("abc")
except ValueError:
    print("A new exception escaped")

# A new exception escaped


# -----------------------------------------------------------------------------
# 2.10 Valid and invalid combinations
# -----------------------------------------------------------------------------

try:
    pass
except Exception:
    pass


try:
    pass
finally:
    pass


try:
    pass
except Exception:
    pass
else:
    pass


try:
    pass
except Exception:
    pass
else:
    pass
finally:
    pass


# try:
#     pass
#
# SyntaxError


# try:
#     pass
# else:
#     pass
#
# SyntaxError


# try:
#     pass
# finally:
#     pass
# except Exception:
#     pass
#
# SyntaxError


# -----------------------------------------------------------------------------
# 2.11 Bare except and broad exceptions
# -----------------------------------------------------------------------------

try:
    int("bad")
except Exception:
    print("An ordinary exception occurred")


# A bare except catches BaseException.

try:
    int("bad")
except:
    print("Something happened")


# Equivalent coverage:

try:
    int("bad")
except BaseException:
    print("Something happened")


# This also catches KeyboardInterrupt and SystemExit.
# Usually prefer a specific exception.


# A bare except must come last.

# try:
#     pass
# except:
#     pass
# except ValueError:
#     pass
#
# SyntaxError


# -----------------------------------------------------------------------------
# 2.12 Keep try blocks narrow
# -----------------------------------------------------------------------------

def read_age(text):
    try:
        age = int(text)
    except ValueError:
        return "Invalid age"

    if age < 0:
        return "Negative age"

    return age


read_age("40")                      # => 40
read_age("-2")                      # => "Negative age"
read_age("hello")                   # => "Invalid age"


# -----------------------------------------------------------------------------
# 2.13 EAFP and LBYL
# -----------------------------------------------------------------------------

person = {"name": "Ada"}

# LBYL — Look Before You Leap

if "age" in person:
    age = person["age"]
else:
    age = None


# EAFP — Easier to Ask Forgiveness than Permission

try:
    age = person["age"]
except KeyError:
    age = None


# A specialized method may be simpler.

age = person.get("age")


# Checking first can introduce races.

# if path.exists():
#     path.read_text()
#
# Another process could remove the file between operations.


# =============================================================================
# 3. THE COMPLETE BUILT-IN EXCEPTION HIERARCHY
# =============================================================================

# Public built-in exception classes in Python 3.14.
#
# BaseException
# |
# +-- BaseExceptionGroup
# |   +-- ExceptionGroup             Also inherits Exception
# |
# +-- GeneratorExit
# +-- KeyboardInterrupt
# +-- SystemExit
# |
# +-- Exception
#     |
#     +-- ArithmeticError
#     |   +-- FloatingPointError
#     |   +-- OverflowError
#     |   +-- ZeroDivisionError
#     |
#     +-- AssertionError
#     +-- AttributeError
#     +-- BufferError
#     +-- EOFError
#     |
#     +-- ImportError
#     |   +-- ModuleNotFoundError
#     |
#     +-- LookupError
#     |   +-- IndexError
#     |   +-- KeyError
#     |
#     +-- MemoryError
#     |
#     +-- NameError
#     |   +-- UnboundLocalError
#     |
#     +-- OSError
#     |   +-- BlockingIOError
#     |   +-- ChildProcessError
#     |   +-- ConnectionError
#     |   |   +-- BrokenPipeError
#     |   |   +-- ConnectionAbortedError
#     |   |   +-- ConnectionRefusedError
#     |   |   +-- ConnectionResetError
#     |   |
#     |   +-- FileExistsError
#     |   +-- FileNotFoundError
#     |   +-- InterruptedError
#     |   +-- IsADirectoryError
#     |   +-- NotADirectoryError
#     |   +-- PermissionError
#     |   +-- ProcessLookupError
#     |   +-- TimeoutError
#     |
#     +-- ReferenceError
#     |
#     +-- RuntimeError
#     |   +-- NotImplementedError
#     |   +-- PythonFinalizationError
#     |   +-- RecursionError
#     |
#     +-- StopAsyncIteration
#     +-- StopIteration
#     |
#     +-- SyntaxError
#     |   +-- IndentationError
#     |       +-- TabError
#     |
#     +-- SystemError
#     +-- TypeError
#     |
#     +-- ValueError
#     |   +-- UnicodeError
#     |       +-- UnicodeDecodeError
#     |       +-- UnicodeEncodeError
#     |       +-- UnicodeTranslateError
#     |
#     +-- Warning
#         +-- BytesWarning
#         +-- DeprecationWarning
#         +-- EncodingWarning
#         +-- FutureWarning
#         +-- ImportWarning
#         +-- PendingDeprecationWarning
#         +-- ResourceWarning
#         +-- RuntimeWarning
#         +-- SyntaxWarning
#         +-- UnicodeWarning
#         +-- UserWarning


# CPython also has private implementation-specific exceptions.

import builtins

getattr(builtins, "_IncompleteInputError", None)


# Historical aliases.

IOError is OSError                  # => True
EnvironmentError is OSError         # => True

# WindowsError may also exist on Windows.


# -----------------------------------------------------------------------------
# 3.1 Arithmetic exceptions
# -----------------------------------------------------------------------------

# 1 / 0                             # ZeroDivisionError
# 1 // 0                            # ZeroDivisionError
# 1 % 0                             # ZeroDivisionError
# 0 ** -1                           # ZeroDivisionError

# float(10 ** 10000)                # OverflowError
# int(float("inf"))                 # OverflowError

float("1e10000")                    # => inf

# FloatingPointError is rarely raised by standard Python arithmetic.


# -----------------------------------------------------------------------------
# 3.2 Type and value exceptions
# -----------------------------------------------------------------------------

# int(None)                         # TypeError
# int("hello")                      # ValueError

# len(42)                           # TypeError
# range(1, 10, 0)                   # ValueError

# hash([])                          # TypeError
# [].remove(10)                     # ValueError

# 1 + "2"                           # TypeError
# int("2", 2)                       # ValueError


# Wrong kind of object          -> TypeError
# Appropriate type, bad value   -> ValueError


# -----------------------------------------------------------------------------
# 3.3 Lookup exceptions
# -----------------------------------------------------------------------------

# [10, 20][5]                       # IndexError
# {}["missing"]                     # KeyError

try:
    {}["missing"]
except LookupError:
    print("Missing value")


# -----------------------------------------------------------------------------
# 3.4 Name and attribute exceptions
# -----------------------------------------------------------------------------

# unknown_name                      # NameError

x = 10

def broken_scope():
    print(x)
    x = 20

# broken_scope()                    # UnboundLocalError

# "hello".missing                   # AttributeError


# -----------------------------------------------------------------------------
# 3.5 Buffer exceptions
# -----------------------------------------------------------------------------

data = bytearray(b"abc")
view = memoryview(data)

# data.extend(b"d")                 # BufferError

view.release()
data.extend(b"d")

data                                # => bytearray(b"abcd")


# -----------------------------------------------------------------------------
# 3.6 Iteration exceptions
# -----------------------------------------------------------------------------

iterator = iter([10])

next(iterator)                      # => 10

# next(iterator)                    # StopIteration

next(iterator, None)                # => None


def produce():
    yield 1
    return 99


iterator = produce()

next(iterator)                      # => 1

try:
    next(iterator)
except StopIteration as error:
    print(error.value)

# 99


# StopAsyncIteration terminates asynchronous iteration.
# GeneratorExit is injected when a generator is closed.


# -----------------------------------------------------------------------------
# 3.7 Other important exceptions
# -----------------------------------------------------------------------------

# input() at end of input           # EOFError
# Excessive recursion               # RecursionError
# Failed memory allocation          # MemoryError
# Invalid weak reference access     # ReferenceError
# Missing module                    # ModuleNotFoundError
# Broken Python internal operation  # SystemError

# PythonFinalizationError may occur during interpreter shutdown.

# KeyboardInterrupt                 # Typically Ctrl+C
# SystemExit                        # sys.exit(...)


import sys

try:
    sys.exit(7)
except SystemExit as error:
    error.code                      # => 7


issubclass(KeyboardInterrupt, Exception)     # => False
issubclass(SystemExit, Exception)            # => False
issubclass(GeneratorExit, Exception)         # => False


# -----------------------------------------------------------------------------
# 3.8 NotImplemented versus NotImplementedError
# -----------------------------------------------------------------------------

class Currency:
    def __add__(self, other):
        if not isinstance(other, Currency):
            return NotImplemented

        return Currency()


class Storage:
    def load(self):
        raise NotImplementedError("Implement load()")


# NotImplemented is a singleton used by operator dispatch.
# NotImplementedError is an exception class.

# bool(NotImplemented)              # TypeError in Python 3.14


# -----------------------------------------------------------------------------
# 3.9 Inspect the hierarchy dynamically
# -----------------------------------------------------------------------------

def show_exceptions(cls, depth=0):
    print("    " * depth + cls.__name__)

    children = sorted(
        cls.__subclasses__(),
        key=lambda child: child.__name__,
    )

    for child in children:
        if child.__module__ == "builtins":
            show_exceptions(child, depth + 1)


# show_exceptions(BaseException)

# Multiple inheritance can display a class twice.


# =============================================================================
# 4. EXCEPTION OBJECTS AND TRACEBACKS
# =============================================================================

# -----------------------------------------------------------------------------
# 4.1 Exception instances
# -----------------------------------------------------------------------------

error = ValueError("Invalid age")

type(error)                         # => ValueError

str(error)                          # => "Invalid age"
repr(error)                         # => "ValueError('Invalid age')"

error.args                          # => ("Invalid age",)


error = ValueError("Invalid age", -5)

error.args                          # => ("Invalid age", -5)
error.args[1]                       # => -5

str(error)                          # => "('Invalid age', -5)"


# -----------------------------------------------------------------------------
# 4.2 Capturing exceptions
# -----------------------------------------------------------------------------

try:
    int("xyz")
except ValueError as error:
    print(type(error).__name__)
    print(str(error))
    print(error.args)

# ValueError
# invalid literal for int() with base 10: 'xyz'
# ("invalid literal for int() with base 10: 'xyz'",)


# The exception target is cleared after the handler.

# print(error)                      # NameError


saved = None

try:
    1 / 0
except ZeroDivisionError as error:
    saved = error

str(saved)                          # => "division by zero"


# -----------------------------------------------------------------------------
# 4.3 Standard exception attributes
# -----------------------------------------------------------------------------

try:
    1 / 0
except ZeroDivisionError as error:
    error.args
    error.__traceback__
    error.__context__
    error.__cause__
    error.__suppress_context__


# -----------------------------------------------------------------------------
# 4.4 Adding exception notes
# -----------------------------------------------------------------------------

try:
    int("abc")
except ValueError as error:
    error.add_note("Reading customers.csv")
    error.add_note("Invalid value on row 17")

    error.__notes__
    # => ["Reading customers.csv", "Invalid value on row 17"]


# error.add_note(42)                # TypeError


# -----------------------------------------------------------------------------
# 4.5 Exception-specific attributes
# -----------------------------------------------------------------------------

try:
    {}["seat"]
except KeyError as error:
    error.args[0]                   # => "seat"


try:
    "hello".missing
except AttributeError as error:
    error.name                      # => "missing"
    error.obj                       # => "hello"


try:
    nonexistent_variable
except NameError as error:
    error.name                      # => "nonexistent_variable"


try:
    b"\xff".decode("utf-8")
except UnicodeDecodeError as error:
    error.encoding                  # => "utf-8"
    error.object                    # => b"\xff"
    error.start                     # => 0
    error.end                       # => 1
    error.reason                    # => "invalid start byte"


import errno

error = OSError(errno.ENOENT, "Missing", "orders.csv")

type(error)                         # => FileNotFoundError

error.errno                         # => errno.ENOENT
error.strerror                      # => "Missing"
error.filename                      # => "orders.csv"
error.filename2                     # => None


# -----------------------------------------------------------------------------
# 4.6 Catching syntax errors dynamically
# -----------------------------------------------------------------------------

try:
    compile("if True print(1)", "example.py", "exec")
except SyntaxError as error:
    error.filename                  # => "example.py"
    error.lineno                    # => 1
    error.offset                    # => 9
    error.msg                       # => "invalid syntax"
    error.text
    error.end_lineno
    error.end_offset


# -----------------------------------------------------------------------------
# 4.7 Current exception information
# -----------------------------------------------------------------------------

import sys

sys.exception()                     # => None

try:
    1 / 0
except ZeroDivisionError as error:
    sys.exception() is error        # => True

    cls, instance, tb = sys.exc_info()

    cls                             # => ZeroDivisionError
    instance is error               # => True
    tb is error.__traceback__       # => True


# -----------------------------------------------------------------------------
# 4.8 Tracebacks
# -----------------------------------------------------------------------------

import traceback

try:
    1 / 0
except ZeroDivisionError as error:
    traceback.print_exc()

    text = traceback.format_exc()

    lines = traceback.format_exception(error)

    short = traceback.format_exception_only(error)

    frames = traceback.extract_tb(error.__traceback__)


# Inspect individual traceback frames.

try:
    1 / 0
except ZeroDivisionError as error:
    tb = error.__traceback__

    while tb is not None:
        frame = tb.tb_frame

        print(frame.f_code.co_filename)
        print(frame.f_code.co_name)
        print(tb.tb_lineno)

        tb = tb.tb_next


# Store diagnostic information without retaining live stack frames.

try:
    1 / 0
except ZeroDivisionError as error:
    report = traceback.TracebackException.from_exception(error)

formatted = "".join(report.format())


# =============================================================================
# 5. RAISING AND DESIGNING EXCEPTIONS
# =============================================================================

# -----------------------------------------------------------------------------
# 5.1 raise
# -----------------------------------------------------------------------------

# raise ValueError
# raise ValueError()
# raise ValueError("Invalid input")

# raise "Invalid input"             # TypeError
# raise 42                          # TypeError

# Exceptions must derive from BaseException.


def withdraw(balance, amount):
    if amount < 0:
        raise ValueError("Amount cannot be negative")

    if amount > balance:
        raise ValueError("Insufficient funds")

    return balance - amount


withdraw(100, 40)                   # => 60

# withdraw(100, -1)                 # ValueError
# withdraw(100, 101)                # ValueError


# -----------------------------------------------------------------------------
# 5.2 Validate types and values separately
# -----------------------------------------------------------------------------

def set_quantity(quantity):
    if type(quantity) is not int:
        raise TypeError("Quantity must be an integer")

    if not 1 <= quantity <= 8:
        raise ValueError("Quantity must be between 1 and 8")

    return quantity


set_quantity(4)                     # => 4

# set_quantity(True)                # TypeError
# set_quantity(4.0)                 # TypeError
# set_quantity(9)                   # ValueError


# -----------------------------------------------------------------------------
# 5.3 Re-raising exceptions
# -----------------------------------------------------------------------------

def parse_number(text):
    try:
        return int(text)
    except ValueError:
        print("Failed to parse", repr(text))
        raise


# parse_number("bad")
#
# Prints diagnostic information.
# Re-raises the original exception.


# Bare raise preserves the active traceback.

# raise                             # RuntimeError outside active handling


# -----------------------------------------------------------------------------
# 5.4 Custom exceptions
# -----------------------------------------------------------------------------

class BookingError(Exception):
    pass


class InvalidSeatError(BookingError):
    pass


class SeatOccupiedError(BookingError):
    pass


class UnknownBookingError(BookingError):
    pass


def reserve(seat, occupied):
    if seat not in {"A1", "A2", "A3"}:
        raise InvalidSeatError(seat)

    if seat in occupied:
        raise SeatOccupiedError(seat)

    occupied.add(seat)


occupied = {"A1"}

try:
    reserve("A1", occupied)
except SeatOccupiedError as error:
    print("Occupied", error)
except BookingError as error:
    print("Other booking problem", error)

# Occupied A1


# -----------------------------------------------------------------------------
# 5.5 Custom exception attributes
# -----------------------------------------------------------------------------

class InsufficientFundsError(Exception):
    def __init__(self, balance, requested):
        self.balance = balance
        self.requested = requested

        super().__init__(balance, requested)

    @property
    def shortage(self):
        return self.requested - self.balance

    def __str__(self):
        return f"Need {self.shortage} more cents"


try:
    raise InsufficientFundsError(500, 800)
except InsufficientFundsError as error:
    error.balance                   # => 500
    error.requested                 # => 800
    error.shortage                  # => 300
    error.args                      # => (500, 800)
    str(error)                      # => "Need 300 more cents"


# Prefer Exception for ordinary application errors.
# Avoid multiple inheritance between built-in exception classes.


# =============================================================================
# 6. EXCEPTION CHAINING
# =============================================================================

# -----------------------------------------------------------------------------
# 6.1 Implicit chaining
# -----------------------------------------------------------------------------

def parse_age(text):
    try:
        return int(text)
    except ValueError:
        raise ValueError("Invalid age")


try:
    parse_age("abc")
except ValueError as error:
    type(error.__context__)         # => ValueError
    error.__cause__                 # => None
    error.__suppress_context__      # => False


# Original exception
# During handling of the above exception, another exception occurred
# New exception


# -----------------------------------------------------------------------------
# 6.2 Explicit chaining
# -----------------------------------------------------------------------------

class InvalidAgeError(ValueError):
    pass


def parse_age(text):
    try:
        return int(text)
    except ValueError as original:
        raise InvalidAgeError("Invalid age") from original


try:
    parse_age("abc")
except InvalidAgeError as error:
    type(error.__cause__)           # => ValueError
    str(error)                      # => "Invalid age"
    error.__suppress_context__      # => True


# The original exception is displayed as the direct cause.


# -----------------------------------------------------------------------------
# 6.3 Suppress displayed context
# -----------------------------------------------------------------------------

def get_user(users, username):
    try:
        return users[username]
    except KeyError:
        raise LookupError("Unknown user") from None


try:
    get_user({}, "Ada")
except LookupError as error:
    error.__cause__                 # => None
    type(error.__context__)         # => KeyError
    error.__suppress_context__      # => True


# from None hides the original exception when displaying the traceback.
# The context remains available programmatically.


# -----------------------------------------------------------------------------
# 6.4 Preserve a traceback explicitly
# -----------------------------------------------------------------------------

try:
    1 / 0
except ZeroDivisionError as error:
    original_tb = error.__traceback__

replacement = RuntimeError("Calculation failed")

replacement.with_traceback(original_tb) is replacement  # => True

# raise replacement.with_traceback(original_tb)


# =============================================================================
# 7. EXCEPTION GROUPS AND EXCEPT*
# =============================================================================

# Python 3.11+
# Multiple independent failures can travel together.


# -----------------------------------------------------------------------------
# 7.1 Creating groups
# -----------------------------------------------------------------------------

errors = [
    ValueError("Invalid age"),
    TypeError("Invalid name"),
    ValueError("Invalid quantity"),
]

group = ExceptionGroup("Validation failed", errors)

group.message                       # => "Validation failed"
group.exceptions                    # Tuple of exceptions

len(group.exceptions)               # => 3


# ExceptionGroup("Empty", [])       # ValueError


# -----------------------------------------------------------------------------
# 7.2 Raising and catching an entire group
# -----------------------------------------------------------------------------

try:
    raise ExceptionGroup(
        "Import failed",
        [
            ValueError("Row 1"),
            ValueError("Row 4"),
            TypeError("Row 8"),
        ],
    )
except ExceptionGroup as group:
    print(group.message)

    for error in group.exceptions:
        print(type(error).__name__, error)

# Import failed
# ValueError Row 1
# ValueError Row 4
# TypeError Row 8


# -----------------------------------------------------------------------------
# 7.3 except*
# -----------------------------------------------------------------------------

try:
    raise ExceptionGroup(
        "Batch failed",
        [
            ValueError("First"),
            TypeError("Second"),
            ValueError("Third"),
        ],
    )
except* ValueError as group:
    print("Value errors", len(group.exceptions))
except* TypeError as group:
    print("Type errors", len(group.exceptions))

# Value errors 2
# Type errors 1


# Multiple except* handlers may execute.


# -----------------------------------------------------------------------------
# 7.4 Unhandled exceptions propagate
# -----------------------------------------------------------------------------

# try:
#     raise ExceptionGroup(
#         "Errors",
#         [ValueError("x"), OSError("y")],
#     )
# except* ValueError:
#     print("Handled value errors")
#
# The remaining OSError propagates in an exception group.


# -----------------------------------------------------------------------------
# 7.5 Nested groups
# -----------------------------------------------------------------------------

group = ExceptionGroup(
    "Import errors",
    [
        ValueError("Row 1"),
        ExceptionGroup(
            "Row 2",
            [
                TypeError("Name"),
                ValueError("Age"),
            ],
        ),
    ],
)


def leaves(error):
    if isinstance(error, BaseExceptionGroup):
        for child in error.exceptions:
            yield from leaves(child)
    else:
        yield error


[str(error) for error in leaves(group)]

# => ["Row 1", "Name", "Age"]


# -----------------------------------------------------------------------------
# 7.6 Filtering and splitting groups
# -----------------------------------------------------------------------------

values = group.subgroup(ValueError)

[str(error) for error in leaves(values)]

# => ["Row 1", "Age"]


matching, remaining = group.split(ValueError)

[str(error) for error in leaves(matching)]
# => ["Row 1", "Age"]

[str(error) for error in leaves(remaining)]
# => ["Name"]


group.subgroup(KeyError)            # => None

# The nested group structure is retained.


# -----------------------------------------------------------------------------
# 7.7 BaseExceptionGroup
# -----------------------------------------------------------------------------

group = BaseExceptionGroup(
    "Ordinary errors",
    [ValueError("Invalid input")],
)

type(group)                         # => ExceptionGroup


group = BaseExceptionGroup(
    "Mixed errors",
    [ValueError("Invalid input"), KeyboardInterrupt()],
)

type(group)                         # => BaseExceptionGroup


# ExceptionGroup("bad", [KeyboardInterrupt()])
# TypeError


# -----------------------------------------------------------------------------
# 7.8 except* syntax rules
# -----------------------------------------------------------------------------

try:
    raise ValueError("Single error")
except* ValueError as group:
    len(group.exceptions)           # => 1


# Python 3.14+

try:
    raise ExceptionGroup("Errors", [ValueError(), TypeError()])
except* ValueError, TypeError:
    print("Handled both types")


# Cannot mix except and except* in the same try statement.

# try:
#     pass
# except ValueError:
#     pass
# except* TypeError:
#     pass
#
# SyntaxError


# No bare except*.
# No return, break or continue in an except* handler.
# except* ExceptionGroup is invalid. Use except ExceptionGroup.


# -----------------------------------------------------------------------------
# 7.9 Practical batch validation
# -----------------------------------------------------------------------------

def parse_quantities(values):
    results = []
    errors = []

    for position, text in enumerate(values, start=1):
        try:
            quantity = int(text)

            if not 1 <= quantity <= 8:
                raise ValueError("Outside permitted range")

        except (TypeError, ValueError) as error:
            error.add_note(f"Position {position}")
            errors.append(error)

        else:
            results.append(quantity)

    if errors:
        raise ExceptionGroup("Invalid quantities", errors)

    return results


parse_quantities(["1", "3", "8"])   # => [1, 3, 8]


try:
    parse_quantities(["1", "bad", "12", None])
except* ValueError as group:
    print(len(group.exceptions))
except* TypeError as group:
    print(len(group.exceptions))

# 2
# 1


# =============================================================================
# 8. ASSERTIONS AND WARNINGS
# =============================================================================

# -----------------------------------------------------------------------------
# 8.1 assert
# -----------------------------------------------------------------------------

x = 10

assert x > 0

assert x > 0, "Expected a positive number"

# assert x < 0                     # AssertionError


# Rough equivalent under normal execution:

if __debug__:
    if not x > 0:
        raise AssertionError("Expected a positive number")


# python -O program.py removes assertions.
# Never rely on assertions for input validation or required operations.


def divide_total(total, count):
    if count <= 0:
        raise ValueError("Count must be positive")

    result = total / count

    assert result * count == total or isinstance(result, float)

    return result


# A clearer example of an internal invariant:

def split_items(items):
    middle = len(items) // 2

    left = items[:middle]
    right = items[middle:]

    assert len(left) + len(right) == len(items)

    return left, right


# assert (False, "Error")
#
# This checks a nonempty tuple, which is truthy.
# CPython emits a SyntaxWarning.


# -----------------------------------------------------------------------------
# 8.2 Warnings
# -----------------------------------------------------------------------------

import warnings

warnings.warn("Something unusual happened")

warnings.warn("Old API", DeprecationWarning)

warnings.warn("Result may be inaccurate", RuntimeWarning)


def old_function():
    warnings.warn(
        "Use new_function() instead",
        DeprecationWarning,
        stacklevel=2,
    )

    return 42


# Warnings normally allow execution to continue.
# Visibility depends on warning filters.


# -----------------------------------------------------------------------------
# 8.3 Custom warnings
# -----------------------------------------------------------------------------

class BookingWarning(UserWarning):
    pass


warnings.warn("Only one seat remains", BookingWarning)


# -----------------------------------------------------------------------------
# 8.4 Warning filters
# -----------------------------------------------------------------------------

with warnings.catch_warnings():
    warnings.simplefilter("ignore", BookingWarning)

    warnings.warn("Hidden", BookingWarning)


with warnings.catch_warnings():
    warnings.simplefilter("error", BookingWarning)

    try:
        warnings.warn("Raised", BookingWarning)
    except BookingWarning:
        print("Warning became an exception")


with warnings.catch_warnings(record=True) as captured:
    warnings.simplefilter("always")

    warnings.warn("First")
    warnings.warn("Second")

len(captured)                       # => 2

captured[0].category                # => UserWarning
str(captured[0].message)            # => "First"
captured[0].filename
captured[0].lineno


# Filter actions:
#
# "default"    First per source location
# "always"     Every occurrence
# "ignore"     Never display
# "error"      Raise as an exception
# "module"     First per module
# "once"       First matching occurrence


# =============================================================================
# 9. CONTEXT MANAGERS
# =============================================================================

# -----------------------------------------------------------------------------
# 9.1 Manual cleanup
# -----------------------------------------------------------------------------

# file = open("data.txt", encoding="utf-8")
#
# try:
#     contents = file.read()
# finally:
#     file.close()


# -----------------------------------------------------------------------------
# 9.2 with
# -----------------------------------------------------------------------------

# with open("data.txt", encoding="utf-8") as file:
#     contents = file.read()
#
# file.closed                       # => True


from io import StringIO

with StringIO("Hello") as stream:
    stream.read()                   # => "Hello"
    stream.closed                   # => False

stream.closed                       # => True

# stream.read()                     # ValueError


# -----------------------------------------------------------------------------
# 9.3 Multiple context managers
# -----------------------------------------------------------------------------

with StringIO("Hello") as source, StringIO() as destination:
    destination.write(source.read())

    destination.getvalue()          # => "Hello"


# Parenthesized multiline syntax, Python 3.10+

with (
    StringIO("Hello") as source,
    StringIO() as destination,
):
    destination.write(source.read())


# Equivalent nesting:

with StringIO("Hello") as source:
    with StringIO() as destination:
        destination.write(source.read())


# Enter left to right.
# Exit right to left.


# -----------------------------------------------------------------------------
# 9.4 with does not create a scope
# -----------------------------------------------------------------------------

with StringIO("Hello") as stream:
    message = stream.read()

message                             # => "Hello"
stream.closed                       # => True


# =============================================================================
# 10. CREATING CONTEXT MANAGERS
# =============================================================================

# -----------------------------------------------------------------------------
# 10.1 __enter__ and __exit__
# -----------------------------------------------------------------------------

class Resource:
    def __enter__(self):
        print("Acquiring resource")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Releasing resource")
        return False

    def work(self):
        print("Working")


with Resource() as resource:
    resource.work()

# Acquiring resource
# Working
# Releasing resource


# -----------------------------------------------------------------------------
# 10.2 __enter__ can return another object
# -----------------------------------------------------------------------------

class Connection:
    def __enter__(self):
        self.data = {"connected": True}

        return self.data

    def __exit__(self, exc_type, exc_value, tb):
        self.data["connected"] = False


with Connection() as data:
    data                            # => {"connected": True}

data                                # => {"connected": False}


# -----------------------------------------------------------------------------
# 10.3 Inspect exceptions during cleanup
# -----------------------------------------------------------------------------

class Inspector:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, tb):
        print(exc_type)
        print(exc_value)

        return False


with Inspector():
    pass

# None
# None


try:
    with Inspector():
        1 / 0
except ZeroDivisionError:
    print("Caught outside")

# <class 'ZeroDivisionError'>
# division by zero
# Caught outside


# -----------------------------------------------------------------------------
# 10.4 Suppressing exceptions
# -----------------------------------------------------------------------------

class IgnoreKeyError:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, tb):
        return (
            exc_type is not None
            and issubclass(exc_type, KeyError)
        )


with IgnoreKeyError():
    {}["missing"]
    print("Skipped")

print("Continued")

# Continued


# with IgnoreKeyError():
#     1 / 0
#
# ZeroDivisionError


# A truthy __exit__ result suppresses an active exception.
# A falsey result allows it to propagate.


# -----------------------------------------------------------------------------
# 10.5 Failed entry
# -----------------------------------------------------------------------------

class FailedEntry:
    def __enter__(self):
        print("Entering")
        raise ValueError("Cannot enter")

    def __exit__(self, exc_type, exc_value, tb):
        print("Exiting")


try:
    with FailedEntry():
        print("Body")
except ValueError:
    print("Failed")

# Entering
# Failed


# __exit__ is called only after __enter__ succeeds.


# -----------------------------------------------------------------------------
# 10.6 Failure during target assignment
# -----------------------------------------------------------------------------

class Pair:
    def __enter__(self):
        return [1]

    def __exit__(self, exc_type, exc_value, tb):
        print("Cleanup")


try:
    with Pair() as (a, b):
        print("Body")
except ValueError:
    print("Unpacking failed")

# Cleanup
# Unpacking failed


# -----------------------------------------------------------------------------
# 10.7 Practical context manager
# -----------------------------------------------------------------------------

from time import perf_counter


class Timer:
    def __enter__(self):
        self.start = perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, tb):
        self.elapsed = perf_counter() - self.start


with Timer() as timer:
    result = sum(range(100_000))

timer.elapsed                       # Elapsed seconds


# =============================================================================
# 11. CONTEXTLIB
# =============================================================================

from contextlib import (
    contextmanager,
    closing,
    suppress,
    nullcontext,
    redirect_stdout,
    redirect_stderr,
    ExitStack,
    ContextDecorator,
    chdir,
)


# -----------------------------------------------------------------------------
# 11.1 @contextmanager
# -----------------------------------------------------------------------------

@contextmanager
def resource(name):
    print("Enter", name)

    try:
        yield name
    finally:
        print("Exit", name)


with resource("A") as value:
    print("Using", value)

# Enter A
# Using A
# Exit A


with resource("A"), resource("B"):
    print("Inside")

# Enter A
# Enter B
# Inside
# Exit B
# Exit A


# A generator-based context manager must yield exactly once.


@contextmanager
def broken():
    if False:
        yield


# with broken():
#     pass
#
# RuntimeError: generator didn't yield


@contextmanager
def also_broken():
    yield 1
    yield 2


# with also_broken():
#     pass
#
# RuntimeError: generator didn't stop


# -----------------------------------------------------------------------------
# 11.2 Exception handling around yield
# -----------------------------------------------------------------------------

@contextmanager
def report_errors():
    try:
        yield
    except ValueError as error:
        print("Invalid value", error)
        raise


try:
    with report_errors():
        int("wrong")
except ValueError:
    print("Handled outside")


# Omitting raise would suppress that exception.


# -----------------------------------------------------------------------------
# 11.3 suppress
# -----------------------------------------------------------------------------

with suppress(KeyError):
    {}["missing"]

print("Continued")


with suppress(ValueError, TypeError):
    int(None)


# Python 3.12+ can remove matching exceptions from exception groups.


# -----------------------------------------------------------------------------
# 11.4 closing
# -----------------------------------------------------------------------------

class Device:
    def close(self):
        print("Device closed")


with closing(Device()) as device:
    print("Using device")

# Using device
# Device closed


# -----------------------------------------------------------------------------
# 11.5 nullcontext
# -----------------------------------------------------------------------------

with nullcontext(42) as value:
    value                           # => 42


def read_source(source):
    if isinstance(source, str):
        manager = open(source, encoding="utf-8")
    else:
        manager = nullcontext(source)

    with manager as stream:
        return stream.read()


stream = StringIO("Hello")

read_source(stream)                 # => "Hello"
stream.closed                       # => False

# Caller-owned streams remain open.


# -----------------------------------------------------------------------------
# 11.6 Redirecting output
# -----------------------------------------------------------------------------

output = StringIO()

with redirect_stdout(output):
    print("Hello")
    print("World")

output.getvalue()                   # => "Hello\nWorld\n"


errors = StringIO()

with redirect_stderr(errors):
    print("Problem", file=sys.stderr)

errors.getvalue()                   # => "Problem\n"


# These change process-global streams.
# Avoid relying on them for isolated concurrent output.


# -----------------------------------------------------------------------------
# 11.7 ExitStack
# -----------------------------------------------------------------------------

with ExitStack() as stack:
    first = stack.enter_context(resource("A"))
    second = stack.enter_context(resource("B"))

    stack.callback(print, "Final callback")

    print("Working")

# Enter A
# Enter B
# Working
# Final callback
# Exit B
# Exit A


def read_all(paths):
    with ExitStack() as stack:
        files = [
            stack.enter_context(open(path, encoding="utf-8"))
            for path in paths
        ]

        return [file.read() for file in files]


# Previously opened files close if a later open fails.


# Transfer registered cleanup operations.

with ExitStack() as stack:
    stack.callback(print, "Cleaning up")

    transferred = stack.pop_all()

# Nothing printed yet.

transferred.close()

# Cleaning up


# -----------------------------------------------------------------------------
# 11.8 ContextDecorator
# -----------------------------------------------------------------------------

class Trace(ContextDecorator):
    def __enter__(self):
        print("Starting")
        return self

    def __exit__(self, exc_type, exc_value, tb):
        print("Finished")


@Trace()
def calculate():
    return 21 * 2


calculate()

# Starting
# Finished
# => 42


with Trace():
    print("Inside")


# =============================================================================
# 12. FILESYSTEM PATHS AND PATHLIB
# =============================================================================

from pathlib import (
    Path,
    PurePath,
    PurePosixPath,
    PureWindowsPath,
)


# -----------------------------------------------------------------------------
# 12.1 Creating paths
# -----------------------------------------------------------------------------

path = Path("reports")

path = Path("reports", "2025", "sales.csv")

path = Path("reports") / "2025" / "sales.csv"

str(path)                           # Platform-dependent representation

path.as_posix()                     # => "reports/2025/sales.csv"


Path.cwd()                          # Current working directory
Path.home()                         # Current user's home directory

Path(".")
Path("..")

Path("~/reports").expanduser()


# -----------------------------------------------------------------------------
# 12.2 Components
# -----------------------------------------------------------------------------

path = PurePosixPath("/home/ada/reports/sales.csv")

path.name                           # => "sales.csv"
path.stem                           # => "sales"
path.suffix                         # => ".csv"
path.suffixes                       # => [".csv"]

path.parent
# => PurePosixPath("/home/ada/reports")

path.parents[0]                     # /home/ada/reports
path.parents[1]                     # /home/ada
path.parents[-1]                    # /

path.parts
# => ("/", "home", "ada", "reports", "sales.csv")

path.anchor                         # => "/"
path.root                           # => "/"
path.drive                          # => ""


archive = PurePosixPath("backup.tar.gz")

archive.name                        # => "backup.tar.gz"
archive.stem                        # => "backup.tar"
archive.suffix                      # => ".gz"
archive.suffixes                    # => [".tar", ".gz"]


PurePosixPath(".env").suffix        # => ""
PurePosixPath(".env").stem          # => ".env"

PurePosixPath("file.").suffix       # => "." in Python 3.14
PurePosixPath("file.").stem         # => "file" in Python 3.14


# -----------------------------------------------------------------------------
# 12.3 Changing path components
# -----------------------------------------------------------------------------

path = PurePosixPath("/data/orders.csv")

path.with_name("customers.csv")
# => PurePosixPath("/data/customers.csv")

path.with_stem("archive")
# => PurePosixPath("/data/archive.csv")

path.with_suffix(".json")
# => PurePosixPath("/data/orders.json")

path.with_suffix("")
# => PurePosixPath("/data/orders")


path.parent / "new.csv"

path.parent.joinpath("2025", "orders.csv")


# Paths are immutable.

path.name                           # => "orders.csv"


# -----------------------------------------------------------------------------
# 12.4 Absolute and relative paths
# -----------------------------------------------------------------------------

PurePosixPath("/data").is_absolute()    # => True
PurePosixPath("data").is_absolute()     # => False

Path("reports").absolute()

Path("reports").resolve()

# resolve() normalizes .. and resolves symbolic links.

# Path("missing").resolve(strict=True)
# FileNotFoundError if absent


path = PurePosixPath("/home/ada/reports/sales.csv")

path.relative_to("/home/ada")
# => PurePosixPath("reports/sales.csv")

path.is_relative_to("/home")        # => True
path.is_relative_to("/etc")         # => False

# path.relative_to("/etc")          # ValueError

PurePosixPath("/a/b").relative_to("/a/c", walk_up=True)
# => PurePosixPath("../b")


# An absolute component can replace preceding components.

PurePosixPath("/home/ada") / "/tmp"
# => PurePosixPath("/tmp")


# -----------------------------------------------------------------------------
# 12.5 Pure versus concrete paths
# -----------------------------------------------------------------------------

PurePosixPath("/home/ada")

PureWindowsPath(r"C:\Users\Ada")

windows = PureWindowsPath(r"C:\Users\Ada\report.txt")

windows.drive                       # => "C:"
windows.root                        # => "\\"
windows.anchor                      # => "C:\\"
windows.name                        # => "report.txt"

windows.as_posix()                  # => "C:/Users/Ada/report.txt"


PureWindowsPath("A.txt") == PureWindowsPath("a.txt")
# => True

PurePosixPath("A.txt") == PurePosixPath("a.txt")
# => False


# Pure paths perform lexical operations.
# Concrete Path objects interact with the filesystem.


# -----------------------------------------------------------------------------
# 12.6 Matching paths
# -----------------------------------------------------------------------------

path = PurePosixPath("data/2025/sales.csv")

path.match("*.csv")                 # => True

path.match("2025/*.csv")            # => True

path.full_match("*.csv")            # => False

path.full_match("**/*.csv")         # => True


# -----------------------------------------------------------------------------
# 12.7 Working area for file examples
# -----------------------------------------------------------------------------

from tempfile import TemporaryDirectory

workspace = TemporaryDirectory()

root = Path(workspace.name)

root.exists()                       # => True
root.is_dir()                       # => True

# Later examples use this temporary directory.


# =============================================================================
# 13. OPENING AND CLOSING FILES
# =============================================================================

# open(file, mode="r", buffering=-1, encoding=None,
#      errors=None, newline=None, closefd=True, opener=None)


# -----------------------------------------------------------------------------
# 13.1 Creating a file
# -----------------------------------------------------------------------------

path = root / "hello.txt"

file = open(path, "w", encoding="utf-8")

file.write("Hello")                 # => 5

file.close()

file.closed                         # => True

file.close()                        # Safe to close again

# file.read()                       # ValueError


# -----------------------------------------------------------------------------
# 13.2 Preferred form
# -----------------------------------------------------------------------------

with open(path, "r", encoding="utf-8") as file:
    text = file.read()

text                                # => "Hello"

file.closed                         # => True


# Path.open() provides the same common functionality.

with path.open("r", encoding="utf-8") as file:
    text = file.read()


# -----------------------------------------------------------------------------
# 13.3 File modes
# -----------------------------------------------------------------------------

# Mode     Read   Write   Create   Truncate   Append   Must be new
#
# r         yes     no      no        no         no         no
# w          no    yes     yes       yes         no         no
# a          no    yes     yes        no        yes         no
# x          no    yes     yes        no         no        yes
#
# r+        yes    yes      no        no         no         no
# w+        yes    yes     yes       yes         no         no
# a+        yes    yes     yes        no        yes         no
# x+        yes    yes     yes        no         no        yes
#
# t         Text mode, default
# b         Binary mode
# +         Reading and writing


# Valid examples:

# "r"       "rt"      "rb"
# "w"       "wt"      "wb"
# "a"       "at"      "ab"
# "x"       "xt"      "xb"
# "r+"      "r+b"     "rb+"
# "w+"      "w+b"     "wb+"
# "a+"      "a+b"     "ab+"
# "x+"      "x+b"     "xb+"


# Invalid modes:

# "rw"      # Two primary modes
# "rr"      # Duplicate mode
# "bt"      # Binary and text together
# "rbt"     # Binary and text together
# "+"       # Missing primary mode
# ""        # Missing primary mode
# "U"       # Obsolete universal-newline mode removed


# -----------------------------------------------------------------------------
# 13.4 Read mode
# -----------------------------------------------------------------------------

path = root / "example.txt"

path.write_text("Hello", encoding="utf-8")

with open(path, "r", encoding="utf-8") as file:
    file.readable()                 # => True
    file.writable()                 # => False
    file.read()                     # => "Hello"

    # file.write("X")               # io.UnsupportedOperation


# -----------------------------------------------------------------------------
# 13.5 Write mode
# -----------------------------------------------------------------------------

path.write_text("Original contents", encoding="utf-8")

with open(path, "w", encoding="utf-8"):
    pass

path.read_text(encoding="utf-8")    # => ""

# Opening with w truncates immediately.


# -----------------------------------------------------------------------------
# 13.6 Append mode
# -----------------------------------------------------------------------------

path.write_text("A", encoding="utf-8")

with open(path, "a", encoding="utf-8") as file:
    file.write("B")
    file.write("C")

path.read_text(encoding="utf-8")    # => "ABC"


# -----------------------------------------------------------------------------
# 13.7 Exclusive creation
# -----------------------------------------------------------------------------

new_path = root / "new.txt"

with open(new_path, "x", encoding="utf-8") as file:
    file.write("Created")


try:
    open(new_path, "x", encoding="utf-8")
except FileExistsError:
    print("Already exists")


# -----------------------------------------------------------------------------
# 13.8 Read and write mode
# -----------------------------------------------------------------------------

path.write_text("abcdef", encoding="utf-8")

with open(path, "r+", encoding="utf-8") as file:
    file.write("XY")

    file.seek(0)

    file.read()                     # => "XYcdef"


# Existing content beyond the write remains.


with open(path, "w+", encoding="utf-8") as file:
    file.write("ABC")

    file.read()                     # => ""

    file.seek(0)

    file.read()                     # => "ABC"


with open(path, "a+", encoding="utf-8") as file:
    file.seek(0)

    file.read()                     # => "ABC"

    file.seek(0)

    file.write("D")

    file.seek(0)

    file.read()                     # => "ABCD"


# Append mode directs writes to the end.


# -----------------------------------------------------------------------------
# 13.9 File attributes and capabilities
# -----------------------------------------------------------------------------

with open(path, "r", encoding="utf-8") as file:
    file.name
    file.mode                       # => "r"
    file.encoding                   # => "utf-8"
    file.errors                     # => "strict"
    file.closed                     # => False

    file.readable()                 # => True
    file.writable()                 # => False
    file.seekable()                 # => True

    file.isatty()                   # => False for this regular file
    file.fileno()                   # Operating-system file descriptor

    file.line_buffering
    file.write_through
    file.newlines


# =============================================================================
# 14. READING AND WRITING TEXT
# =============================================================================

path = root / "lines.txt"

path.write_text("Alpha\nBeta\nGamma\n", encoding="utf-8")


# -----------------------------------------------------------------------------
# 14.1 read()
# -----------------------------------------------------------------------------

with path.open(encoding="utf-8") as file:
    file.read()                     # => "Alpha\nBeta\nGamma\n"

    file.read()                     # => ""

    file.read()                     # => ""


with path.open(encoding="utf-8") as file:
    file.read(2)                    # => "Al"
    file.read(3)                    # => "pha"
    file.read(1)                    # => "\n"
    file.read(4)                    # => "Beta"

    file.read(0)                    # => ""

    file.read(-1)                   # => "\nGamma\n"


# -----------------------------------------------------------------------------
# 14.2 readline()
# -----------------------------------------------------------------------------

with path.open(encoding="utf-8") as file:
    file.readline()                 # => "Alpha\n"
    file.readline()                 # => "Beta\n"
    file.readline()                 # => "Gamma\n"
    file.readline()                 # => ""


with path.open(encoding="utf-8") as file:
    file.readline(3)                # => "Alp"
    file.readline()                 # => "ha\n"


# -----------------------------------------------------------------------------
# 14.3 Empty line versus end-of-file
# -----------------------------------------------------------------------------

with StringIO("A\n\nB") as file:
    file.readline()                 # => "A\n"
    file.readline()                 # => "\n"
    file.readline()                 # => "B"
    file.readline()                 # => ""


# -----------------------------------------------------------------------------
# 14.4 readlines()
# -----------------------------------------------------------------------------

with path.open(encoding="utf-8") as file:
    file.readlines()
    # => ["Alpha\n", "Beta\n", "Gamma\n"]


with path.open(encoding="utf-8") as file:
    file.readlines(5)
    # => ["Alpha\n"]

# The argument is a size hint.
# Complete lines are returned.


# -----------------------------------------------------------------------------
# 14.5 Iterating over files
# -----------------------------------------------------------------------------

with path.open(encoding="utf-8") as file:
    for line in file:
        print(line, end="")

# Alpha
# Beta
# Gamma


with path.open(encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(number, line.removesuffix("\n"))

# 1 Alpha
# 2 Beta
# 3 Gamma


with path.open(encoding="utf-8") as file:
    next(file)                      # => "Alpha\n"
    next(file)                      # => "Beta\n"

    list(file)                      # => ["Gamma\n"]


# -----------------------------------------------------------------------------
# 14.6 Removing line endings
# -----------------------------------------------------------------------------

line = "   Hello   \n"

line.strip()                        # => "Hello"

line.rstrip()                       # => "   Hello"

line.rstrip("\r\n")                 # => "   Hello   "

line.removesuffix("\n")             # => "   Hello   "


# -----------------------------------------------------------------------------
# 14.7 The walrus operator and files
# -----------------------------------------------------------------------------

with path.open(encoding="utf-8") as file:
    while (line := file.readline()):
        print(line.rstrip("\n"))


# -----------------------------------------------------------------------------
# 14.8 Reading in chunks
# -----------------------------------------------------------------------------

with path.open(encoding="utf-8") as file:
    while chunk := file.read(4):
        print(repr(chunk))

# 'Alph'
# 'a\nBe'
# 'ta\nG'
# 'amma'
# '\n'


from functools import partial

with path.open(encoding="utf-8") as file:
    for chunk in iter(partial(file.read, 4), ""):
        print(repr(chunk))


# -----------------------------------------------------------------------------
# 14.9 write()
# -----------------------------------------------------------------------------

with path.open("w", encoding="utf-8") as file:
    file.write("Hello")             # => 5
    file.write("World")             # => 5

path.read_text(encoding="utf-8")    # => "HelloWorld"


# write() adds no automatic newline.


# -----------------------------------------------------------------------------
# 14.10 writelines()
# -----------------------------------------------------------------------------

with path.open("w", encoding="utf-8") as file:
    file.writelines(["A", "B", "C"])

path.read_text(encoding="utf-8")    # => "ABC"


with path.open("w", encoding="utf-8") as file:
    file.writelines(["A\n", "B\n", "C\n"])

path.read_text(encoding="utf-8")    # => "A\nB\nC\n"


with path.open("w", encoding="utf-8") as file:
    file.writelines(f"{n}\n" for n in range(3))


# -----------------------------------------------------------------------------
# 14.11 print() to a file
# -----------------------------------------------------------------------------

with path.open("w", encoding="utf-8") as file:
    print("Hello", file=file)
    print("A", "B", "C", sep=",", file=file)
    print("Done", end="!", file=file)


path.read_text(encoding="utf-8")
# => "Hello\nA,B,C\nDone!"


# -----------------------------------------------------------------------------
# 14.12 Path shortcuts
# -----------------------------------------------------------------------------

path.write_text("Hello", encoding="utf-8")      # => 5

path.read_text(encoding="utf-8")                # => "Hello"

path.write_bytes(b"Hello")                     # => 5

path.read_bytes()                              # => b"Hello"


# Path.write_text() and Path.write_bytes() overwrite existing contents.


# =============================================================================
# 15. ENCODINGS AND NEWLINES
# =============================================================================

# -----------------------------------------------------------------------------
# 15.1 Characters versus bytes
# -----------------------------------------------------------------------------

text = "café"

len(text)                           # => 4

encoded = text.encode("utf-8")

encoded                             # => b'caf\xc3\xa9'

len(encoded)                        # => 5

encoded.decode("utf-8")             # => "café"


"😊".encode("utf-8")                 # => b'\xf0\x9f\x98\x8a'

len("😊")                            # => 1

len("😊".encode("utf-8"))            # => 4


# -----------------------------------------------------------------------------
# 15.2 Different encodings
# -----------------------------------------------------------------------------

"é".encode("utf-8")                 # => b"\xc3\xa9"

"é".encode("latin-1")               # => b"\xe9"

"é".encode("utf-16-le")             # => b"\xe9\x00"

"é".encode("utf-16-be")             # => b"\x00\xe9"


# "é".encode("ascii")               # UnicodeEncodeError

# b"\xe9".decode("utf-8")           # UnicodeDecodeError


# An incorrect encoding may silently produce incorrect text.

"é".encode("utf-8").decode("latin-1")
# => "Ã©"


# -----------------------------------------------------------------------------
# 15.3 Error handlers
# -----------------------------------------------------------------------------

data = b"A\xffB"

# data.decode("utf-8", errors="strict")
# UnicodeDecodeError

data.decode("utf-8", errors="ignore")
# => "AB"

data.decode("utf-8", errors="replace")
# => "A�B"

data.decode("utf-8", errors="backslashreplace")
# => "A\\xffB"


"café".encode("ascii", errors="ignore")
# => b"caf"

"café".encode("ascii", errors="replace")
# => b"caf?"

"café".encode("ascii", errors="backslashreplace")
# => b"caf\\xe9"

"café".encode("ascii", errors="xmlcharrefreplace")
# => b"caf&#233;"

"é".encode("ascii", errors="namereplace")
# => b"\\N{LATIN SMALL LETTER E WITH ACUTE}"


# Preserve undecodable bytes for later re-encoding.

text = b"A\xffB".decode("utf-8", errors="surrogateescape")

text.encode("utf-8", errors="surrogateescape")
# => b"A\xffB"


# -----------------------------------------------------------------------------
# 15.4 Explicit file encodings
# -----------------------------------------------------------------------------

path = root / "unicode.txt"

with path.open("w", encoding="utf-8") as file:
    file.write("Zoë\n東京\n😊")


with path.open(encoding="utf-8") as file:
    file.read()                     # => "Zoë\n東京\n😊"


# Python 3.14's default text encoding can depend on configuration.
# Specify an encoding for portable files.


# -----------------------------------------------------------------------------
# 15.5 Byte order marks
# -----------------------------------------------------------------------------

import codecs

codecs.BOM_UTF8                     # => b"\xef\xbb\xbf"

data = "Hello".encode("utf-8-sig")

data                                # => b"\xef\xbb\xbfHello"

data.decode("utf-8")                # => "\ufeffHello"

data.decode("utf-8-sig")            # => "Hello"


# -----------------------------------------------------------------------------
# 15.6 Newline translation
# -----------------------------------------------------------------------------

path.write_bytes(b"A\r\nB\rC\n")


with path.open(encoding="utf-8", newline=None) as file:
    file.read()                     # => "A\nB\nC\n"

    file.newlines                   # Encountered newline conventions


with path.open(encoding="utf-8", newline="") as file:
    file.read()                     # => "A\r\nB\rC\n"


with path.open(encoding="utf-8", newline="\n") as file:
    file.readlines()
    # => ["A\r\n", "B\rC\n"]


with path.open(encoding="utf-8", newline="\r\n") as file:
    file.readlines()
    # => ["A\r\n", "B\rC\n"]


# Reading:
#
# None     Recognize common endings and translate them to \n
# ""       Recognize common endings and preserve them
# "\n"     Recognize only \n
# "\r"     Recognize only \r
# "\r\n"   Recognize only \r\n


# Writing:

with path.open("w", encoding="utf-8", newline="\r\n") as file:
    file.write("A\nB\n")

path.read_bytes()                   # => b"A\r\nB\r\n"


with path.open("w", encoding="utf-8", newline="") as file:
    file.write("A\nB\n")

path.read_bytes()                   # => b"A\nB\n"


# newline=None uses platform newline translation when writing.
# newline="" and newline="\n" preserve written \n characters.


# =============================================================================
# 16. BINARY FILES AND SEEKING
# =============================================================================

# -----------------------------------------------------------------------------
# 16.1 Binary files
# -----------------------------------------------------------------------------

path = root / "data.bin"

with path.open("wb") as file:
    file.write(b"\x00\x01\x02\xff")    # => 4

with path.open("rb") as file:
    data = file.read()

data                                # => b"\x00\x01\x02\xff"

list(data)                          # => [0, 1, 2, 255]


# Binary streams use bytes-like objects.

with path.open("wb") as file:
    file.write(bytearray([1, 2, 3]))
    file.write(memoryview(b"ABC"))

    # file.write("hello")           # TypeError


# open(path, "rb", encoding="utf-8")
# ValueError


# -----------------------------------------------------------------------------
# 16.2 tell and seek
# -----------------------------------------------------------------------------

path.write_bytes(b"ABCDEFGHIJ")

with path.open("rb") as file:
    file.tell()                     # => 0

    file.read(3)                    # => b"ABC"

    file.tell()                     # => 3

    file.seek(5)                    # => 5

    file.read(2)                    # => b"FG"

    file.tell()                     # => 7

    file.seek(0)

    file.read(1)                    # => b"A"


# -----------------------------------------------------------------------------
# 16.3 Seek origins
# -----------------------------------------------------------------------------

import os

os.SEEK_SET                         # => 0
os.SEEK_CUR                         # => 1
os.SEEK_END                         # => 2


with path.open("rb") as file:
    file.seek(3, os.SEEK_SET)

    file.read(2)                    # => b"DE"

    file.seek(-1, os.SEEK_CUR)

    file.read(2)                    # => b"EF"

    file.seek(-3, os.SEEK_END)

    file.read()                     # => b"HIJ"

    file.seek(0, os.SEEK_END)

    file.tell()                     # => 10


# -----------------------------------------------------------------------------
# 16.4 Seeking beyond the end
# -----------------------------------------------------------------------------

with path.open("wb") as file:
    file.write(b"A")

    file.seek(5)

    file.write(b"B")

path.read_bytes()
# => b"A\x00\x00\x00\x00B" on ordinary filesystems


# -----------------------------------------------------------------------------
# 16.5 Truncation
# -----------------------------------------------------------------------------

path.write_bytes(b"ABCDEFGHIJ")

with path.open("r+b") as file:
    file.truncate(4)                # => 4

path.read_bytes()                   # => b"ABCD"


with path.open("r+b") as file:
    file.seek(2)

    file.truncate()

path.read_bytes()                   # => b"AB"


# truncate() does not move the current file position.


# -----------------------------------------------------------------------------
# 16.6 Text seeking
# -----------------------------------------------------------------------------

path.write_text("café\nHello\n", encoding="utf-8", newline="\n")

with path.open(encoding="utf-8") as file:
    file.read(4)                    # => "café"

    position = file.tell()

    file.readline()                 # => "\n"

    file.seek(position)

    file.readline()                 # => "\n"


# Text tell() can return an opaque position cookie.
# Save it and pass it back to seek() unchanged.

# Portable text seeking:
#
# file.seek(0)
# file.seek(previous_tell_result)
# file.seek(0, os.SEEK_END)
# file.seek(0, os.SEEK_CUR)

# file.seek(-1, os.SEEK_END)
# io.UnsupportedOperation in ordinary text mode


# -----------------------------------------------------------------------------
# 16.7 readinto()
# -----------------------------------------------------------------------------

from io import BytesIO

stream = BytesIO(b"ABCDEF")

buffer = bytearray(4)

count = stream.readinto(buffer)

count                               # => 4
buffer                              # => bytearray(b"ABCD")

count = stream.readinto(buffer)

count                               # => 2
buffer                              # => bytearray(b"EFCD")

bytes(buffer[:count])               # => b"EF"

stream.readinto(buffer)             # => 0


# Process only the bytes actually read.


def process_binary(path):
    buffer = bytearray(8192)

    with open(path, "rb") as file:
        while count := file.readinto(buffer):
            chunk = memoryview(buffer)[:count]

            print(len(chunk))


# Copy a chunk if it must survive the next read.


# =============================================================================
# 17. BUFFERS AND IN-MEMORY STREAMS
# =============================================================================

import io

# -----------------------------------------------------------------------------
# 17.1 The I/O hierarchy
# -----------------------------------------------------------------------------

# io.IOBase
# |
# +-- io.RawIOBase
# |   +-- io.FileIO
# |
# +-- io.BufferedIOBase
# |   +-- io.BytesIO
# |   +-- io.BufferedReader
# |   +-- io.BufferedWriter
# |   +-- io.BufferedRandom
# |   +-- io.BufferedRWPair
# |
# +-- io.TextIOBase
#     +-- io.StringIO
#     +-- io.TextIOWrapper


path = root / "buffer.txt"

path.write_text("Hello", encoding="utf-8")

with path.open(encoding="utf-8") as file:
    type(file)                      # => io.TextIOWrapper
    type(file.buffer)               # => io.BufferedReader
    type(file.buffer.raw)           # => io.FileIO


# Text layer       str, encoding and newline conversion
# Buffered layer   byte buffering
# Raw layer        operating-system I/O


# -----------------------------------------------------------------------------
# 17.2 Buffering options
# -----------------------------------------------------------------------------

# buffering=-1      Default buffering
# buffering=0       Unbuffered binary I/O
# buffering=1       Line-buffered text output
# buffering=8192    Explicit buffer size


with open(path, "rb", buffering=0) as file:
    type(file)                      # => io.FileIO


with open(path, "w", encoding="utf-8", buffering=1) as file:
    file.line_buffering             # => True


# open(path, "w", buffering=0)
# ValueError. Unbuffered text mode is unsupported.


# -----------------------------------------------------------------------------
# 17.3 flush() and fsync()
# -----------------------------------------------------------------------------

with path.open("w", encoding="utf-8") as file:
    file.write("Important data")

    file.flush()

    os.fsync(file.fileno())


# flush() moves Python-buffered data toward the operating system.
# fsync() requests that the operating system synchronize file data.


with path.open("w", encoding="utf-8") as file:
    print("Immediate output", file=file, flush=True)


# -----------------------------------------------------------------------------
# 17.4 StringIO
# -----------------------------------------------------------------------------

stream = io.StringIO()

stream.write("Hello")
stream.write(" ")
stream.write("World")

stream.getvalue()                   # => "Hello World"

stream.tell()                       # => 11

stream.seek(0)

stream.read(5)                      # => "Hello"

stream.getvalue()                   # => "Hello World"

stream.close()

# stream.getvalue()                 # ValueError


# -----------------------------------------------------------------------------
# 17.5 BytesIO
# -----------------------------------------------------------------------------

stream = io.BytesIO()

stream.write(b"ABC")
stream.write(b"DEF")

stream.getvalue()                   # => b"ABCDEF"

stream.seek(0)

stream.read(3)                      # => b"ABC"

stream.getvalue()                   # => b"ABCDEF"


# -----------------------------------------------------------------------------
# 17.6 getbuffer()
# -----------------------------------------------------------------------------

stream = io.BytesIO(b"Hello")

view = stream.getbuffer()

view[0] = ord("J")

stream.getvalue()                   # => b"Jello"


# stream.close()                    # BufferError while view exists

view.release()

stream.close()


# -----------------------------------------------------------------------------
# 17.7 Buffered binary methods
# -----------------------------------------------------------------------------

raw = io.BytesIO(b"ABCDEFGHIJ")

with io.BufferedReader(raw, buffer_size=4) as stream:
    stream.peek(2)                  # Available bytes, length may vary

    stream.tell()                   # => 0

    stream.read1(2)                 # => b"AB"

    buffer = bytearray(2)

    stream.readinto1(buffer)        # At most one underlying raw read


# read1() and readinto1() limit underlying raw reads.
# peek() leaves the logical stream position unchanged.


# -----------------------------------------------------------------------------
# 17.8 Wrapping binary streams
# -----------------------------------------------------------------------------

binary = io.BytesIO()

text = io.TextIOWrapper(binary, encoding="utf-8")

text.write("café")

text.flush()

binary.getvalue()                   # => b"caf\xc3\xa9"


underlying = text.detach()

underlying is binary                # => True

# text.write("Hello")               # ValueError after detach()

underlying.close()


# -----------------------------------------------------------------------------
# 17.9 reconfigure()
# -----------------------------------------------------------------------------

with path.open("w", encoding="utf-8") as file:
    file.reconfigure(
        encoding="utf-8",
        errors="strict",
        write_through=True,
    )

    file.write("Hello")


# Encoding and newline settings cannot generally change after reading.


# -----------------------------------------------------------------------------
# 17.10 Unsupported operations
# -----------------------------------------------------------------------------

issubclass(io.UnsupportedOperation, OSError)       # => True

issubclass(io.UnsupportedOperation, ValueError)    # => True


with io.StringIO("Hello") as stream:
    # stream.fileno()               # io.UnsupportedOperation
    pass


# =============================================================================
# 18. FILESYSTEM OPERATIONS
# =============================================================================

import shutil
import stat

# -----------------------------------------------------------------------------
# 18.1 Creating directories
# -----------------------------------------------------------------------------

reports = root / "reports"

reports.mkdir()

# reports.mkdir()                   # FileExistsError

reports.mkdir(exist_ok=True)


nested = root / "a" / "b" / "c"

nested.mkdir(parents=True, exist_ok=True)


# -----------------------------------------------------------------------------
# 18.2 Testing paths
# -----------------------------------------------------------------------------

path = reports / "sales.csv"

path.touch()

path.exists()                       # => True
path.is_file()                      # => True
path.is_dir()                       # => False
path.is_symlink()                   # => False

reports.is_dir()                    # => True


# Other path tests:

path.is_socket()
path.is_fifo()
path.is_block_device()
path.is_char_device()
path.is_mount()
path.is_junction()


# Python 3.14 path predicates return False for OS errors.
# Use stat() when you need the reason a check failed.


# -----------------------------------------------------------------------------
# 18.3 File metadata
# -----------------------------------------------------------------------------

path.write_bytes(b"Hello")

info = path.stat()

info.st_size                        # => 5

info.st_mtime                       # Last modification timestamp
info.st_mtime_ns                    # Nanosecond representation

info.st_atime                       # Last access timestamp
info.st_ctime                       # Meaning varies by platform

info.st_mode                        # Type and permissions

stat.S_ISREG(info.st_mode)          # => True

stat.S_IMODE(info.st_mode)          # Permission bits


# path.lstat() inspects a symbolic link itself.
# path.stat() normally follows symbolic links.


# -----------------------------------------------------------------------------
# 18.4 Listing directory contents
# -----------------------------------------------------------------------------

(reports / "january.csv").touch()
(reports / "february.csv").touch()
(reports / "notes.txt").touch()

for entry in reports.iterdir():
    print(entry.name)


sorted(entry.name for entry in reports.iterdir())

# => ["february.csv", "january.csv", "notes.txt", "sales.csv"]


# Directory order is unspecified unless you sort it.


# -----------------------------------------------------------------------------
# 18.5 glob and rglob
# -----------------------------------------------------------------------------

sorted(path.name for path in reports.glob("*.csv"))

# => ["february.csv", "january.csv", "sales.csv"]


list(root.glob("*"))

list(root.glob("reports/*.csv"))

list(root.glob("**/*.csv"))

list(root.rglob("*.csv"))

list(root.rglob("*.txt"))


# *          Zero or more characters within a component
# ?          One character
# [abc]      One character from a set
# [!abc]     One character outside a set
# **         Recursive path components


# -----------------------------------------------------------------------------
# 18.6 Directory trees
# -----------------------------------------------------------------------------

for current, directories, files in root.walk():
    print(current)
    print(directories)
    print(files)


# Avoid descending into selected directories.

for current, directories, files in root.walk(top_down=True):
    directories[:] = [
        name
        for name in directories
        if name != "__pycache__"
    ]


# -----------------------------------------------------------------------------
# 18.7 Path.info, Python 3.14+
# -----------------------------------------------------------------------------

for entry in reports.iterdir():
    entry.info.is_file()
    entry.info.is_dir()
    entry.info.is_symlink()
    entry.info.exists()


# Path.info can cache information.
# Use entry.is_file() when you need a fresh check.


# -----------------------------------------------------------------------------
# 18.8 Copying files
# -----------------------------------------------------------------------------

source = reports / "sales.csv"

destination = reports / "copy.csv"

shutil.copyfile(source, destination)

shutil.copy(source, reports / "copy2.csv")

shutil.copy2(source, reports / "copy3.csv")


# copyfile()    File contents
# copy()        Contents and permission mode
# copy2()       Contents and additional metadata when supported


# Path copying, Python 3.14+

copied = source.copy(reports / "copy4.csv")

copied.read_bytes() == source.read_bytes()   # => True


# -----------------------------------------------------------------------------
# 18.9 Copying directory trees
# -----------------------------------------------------------------------------

backup = root / "reports-backup"

shutil.copytree(reports, backup)

shutil.copytree(reports, backup, dirs_exist_ok=True)


# Python 3.14+

another_backup = reports.copy(root / "another-backup")


# -----------------------------------------------------------------------------
# 18.10 Renaming and moving
# -----------------------------------------------------------------------------

path = reports / "copy.csv"

renamed = path.rename(reports / "renamed.csv")

path.exists()                       # => False

renamed.exists()                    # => True


# Replace an existing destination.

replacement = reports / "replacement.csv"

replacement.write_text("New", encoding="utf-8")

replacement.replace(renamed)


# shutil.move() can also cross filesystems.

moved = shutil.move(renamed, root / "moved.csv")


# Path.move(), Python 3.14+

moved_again = Path(moved).move(root / "moved-again.csv")


# -----------------------------------------------------------------------------
# 18.11 Removing files and directories
# -----------------------------------------------------------------------------

temporary = root / "temporary.txt"

temporary.touch()

temporary.unlink()

temporary.unlink(missing_ok=True)


empty = root / "empty"

empty.mkdir()

empty.rmdir()


# rmdir() requires an empty directory.

discard = root / "discard"

discard.mkdir()

(discard / "example.txt").touch()

shutil.rmtree(discard)

# rmtree() recursively deletes the entire tree.


# -----------------------------------------------------------------------------
# 18.12 Symbolic and hard links
# -----------------------------------------------------------------------------

# Platform support and permissions vary.

original = root / "original.txt"

original.write_text("Hello", encoding="utf-8")


# symbolic = root / "symbolic.txt"
# symbolic.symlink_to(original)
#
# symbolic.is_symlink()             # => True
# symbolic.readlink()               # Original target path
# symbolic.resolve()                # Resolved target
# symbolic.samefile(original)       # => True


# hard = root / "hard.txt"
# hard.hardlink_to(original)
#
# hard.samefile(original)           # => True


# -----------------------------------------------------------------------------
# 18.13 os and path-like objects
# -----------------------------------------------------------------------------

os.getcwd()

os.listdir(root)

os.fspath(original)                 # Native path representation

encoded_path = os.fsencode(original)

os.fsdecode(encoded_path)


with os.scandir(reports) as entries:
    for entry in entries:
        entry.name
        entry.path
        entry.is_file()
        entry.stat()


# -----------------------------------------------------------------------------
# 18.14 Temporary changes to the current directory
# -----------------------------------------------------------------------------

previous = Path.cwd()

with chdir(reports):
    Path.cwd() == reports           # Typically True

Path.cwd() == previous              # => True


# Changing the working directory affects the entire process.


# -----------------------------------------------------------------------------
# 18.15 Restricting user-provided paths
# -----------------------------------------------------------------------------

def inside_directory(directory, name):
    base = Path(directory).resolve()

    candidate = (base / name).resolve()

    if not candidate.is_relative_to(base):
        raise ValueError("Path leaves the permitted directory")

    return candidate


inside_directory(root, "reports/sales.csv")

# inside_directory(root, "../../outside.txt")
# ValueError


# A resolve-and-check approach assumes no hostile concurrent link changes.
# Security boundaries require OS-level controls as well.


# =============================================================================
# 19. TEMPORARY FILES AND DIRECTORIES
# =============================================================================

import tempfile

# -----------------------------------------------------------------------------
# 19.1 TemporaryFile
# -----------------------------------------------------------------------------

with tempfile.TemporaryFile() as file:
    file.write(b"Temporary data")

    file.seek(0)

    file.read()                     # => b"Temporary data"


# Automatically cleaned up after closing.


# -----------------------------------------------------------------------------
# 19.2 NamedTemporaryFile
# -----------------------------------------------------------------------------

with tempfile.NamedTemporaryFile(
    mode="w+",
    encoding="utf-8",
    suffix=".txt",
) as file:
    file.write("Hello")

    file.seek(0)

    file.read()                     # => "Hello"

    name = file.name

    Path(name).exists()             # => True

Path(name).exists()                 # => False


# -----------------------------------------------------------------------------
# 19.3 Keep a named temporary file after closing
# -----------------------------------------------------------------------------

with tempfile.NamedTemporaryFile(
    mode="w",
    encoding="utf-8",
    delete=False,
) as file:
    name = Path(file.name)

    file.write("Persistent until manually removed")


try:
    name.read_text(encoding="utf-8")
finally:
    name.unlink(missing_ok=True)


# -----------------------------------------------------------------------------
# 19.4 TemporaryDirectory
# -----------------------------------------------------------------------------

with tempfile.TemporaryDirectory() as folder:
    directory = Path(folder)

    (directory / "file.txt").write_text(
        "Hello",
        encoding="utf-8",
    )

    directory.exists()              # => True

directory.exists()                  # => False


# -----------------------------------------------------------------------------
# 19.5 SpooledTemporaryFile
# -----------------------------------------------------------------------------

with tempfile.SpooledTemporaryFile(max_size=1024) as file:
    file.write(b"A" * 100)

    file.write(b"B" * 2000)

    file.seek(0)

    len(file.read())                # => 2100


# Starts in memory.
# Rolls over to a real temporary file when necessary.

with tempfile.SpooledTemporaryFile(max_size=1024) as file:
    file.rollover()                 # Force rollover


# -----------------------------------------------------------------------------
# 19.6 Low-level temporary creation
# -----------------------------------------------------------------------------

descriptor, filename = tempfile.mkstemp()

try:
    with os.fdopen(descriptor, "w", encoding="utf-8") as file:
        file.write("Hello")
finally:
    Path(filename).unlink(missing_ok=True)


# tempfile.mktemp() is unsafe because creation is separate from naming.


# =============================================================================
# 20. JSON
# =============================================================================

import json

# -----------------------------------------------------------------------------
# 20.1 JSON-compatible values
# -----------------------------------------------------------------------------

# Python                JSON
#
# dict                  object
# list, tuple           array
# str                   string
# int, float            number
# True                  true
# False                 false
# None                  null


booking = {
    "customer": "Ada",
    "seats": ["A1", "A2"],
    "paid": True,
    "discount": None,
    "total": 2500,
}


# -----------------------------------------------------------------------------
# 20.2 dumps and loads
# -----------------------------------------------------------------------------

text = json.dumps(booking)

type(text)                          # => str

restored = json.loads(text)

restored == booking                 # => True


json.dumps([1, True, None])
# => '[1, true, null]'


json.loads('{"name": "Ada", "age": 30}')
# => {"name": "Ada", "age": 30}


json.loads("42")                    # => 42
json.loads("true")                  # => True
json.loads("null")                  # => None
json.loads('"Hello"')               # => "Hello"


# -----------------------------------------------------------------------------
# 20.3 Formatting JSON
# -----------------------------------------------------------------------------

json.dumps({"b": 2, "a": 1}, sort_keys=True)
# => '{"a": 1, "b": 2}'


print(json.dumps(booking, indent=4, ensure_ascii=False))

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


json.dumps({"a": 1, "b": 2}, separators=(",", ":"))
# => '{"a":1,"b":2}'


json.dumps("café")
# => '"caf\\u00e9"'

json.dumps("café", ensure_ascii=False)
# => '"café"'


# -----------------------------------------------------------------------------
# 20.4 dump and load
# -----------------------------------------------------------------------------

path = root / "booking.json"

with path.open("w", encoding="utf-8") as file:
    json.dump(
        booking,
        file,
        indent=2,
        ensure_ascii=False,
    )


with path.open(encoding="utf-8") as file:
    restored = json.load(file)


# dumps()       Python object -> JSON string
# loads()       JSON string -> Python object
# dump()        Python object -> file
# load()        File -> Python object


# -----------------------------------------------------------------------------
# 20.5 JSON conversion surprises
# -----------------------------------------------------------------------------

json.loads(json.dumps((1, 2, 3)))
# => [1, 2, 3]


json.loads(json.dumps({1: "one"}))
# => {"1": "one"}


# json.dumps({1, 2, 3})             # TypeError

# json.dumps(b"hello")              # TypeError

# json.dumps(complex(1, 2))         # TypeError


# JSON object keys are strings.

json.dumps({True: "yes", None: "empty"})
# => '{"true": "yes", "null": "empty"}'


# -----------------------------------------------------------------------------
# 20.6 Invalid JSON
# -----------------------------------------------------------------------------

# json.loads("{'x': 1}")            # Single quotes
# json.loads('{"x": 1,}')           # Trailing comma
# json.loads("[1, 2,]")             # Trailing comma
# json.loads("True")                # Python spelling
# json.loads("None")                # Python spelling
# json.loads("1 2")                 # Multiple documents


try:
    json.loads('{"name": }')
except json.JSONDecodeError as error:
    error.msg
    error.lineno
    error.colno
    error.pos
    error.doc


issubclass(json.JSONDecodeError, ValueError)
# => True


# -----------------------------------------------------------------------------
# 20.7 Nonfinite numbers
# -----------------------------------------------------------------------------

json.dumps(float("nan"))            # => "NaN"

json.dumps(float("inf"))            # => "Infinity"


# These values are outside standard JSON.

# json.dumps(float("nan"), allow_nan=False)
# ValueError


def reject_constant(value):
    raise ValueError(f"Invalid JSON number {value}")


# json.loads("NaN", parse_constant=reject_constant)
# ValueError


# -----------------------------------------------------------------------------
# 20.8 Duplicate keys
# -----------------------------------------------------------------------------

json.loads('{"seat": "A1", "seat": "A2"}')
# => {"seat": "A2"}


def unique_keys(pairs):
    result = {}

    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate key {key!r}")

        result[key] = value

    return result


json.loads(
    '{"seat": "A1", "paid": true}',
    object_pairs_hook=unique_keys,
)

# => {"seat": "A1", "paid": True}


# json.loads('{"x": 1, "x": 2}', object_pairs_hook=unique_keys)
# ValueError


# -----------------------------------------------------------------------------
# 20.9 Custom numeric parsing
# -----------------------------------------------------------------------------

from decimal import Decimal

json.loads("1.25", parse_float=Decimal)
# => Decimal("1.25")

json.loads("123", parse_int=str)
# => "123"


# -----------------------------------------------------------------------------
# 20.10 Custom objects
# -----------------------------------------------------------------------------

from dataclasses import dataclass, asdict


@dataclass
class Customer:
    name: str
    age: int


customer = Customer("Ada", 30)

json.dumps(asdict(customer))
# => '{"name": "Ada", "age": 30}'


def encode_custom(obj):
    if isinstance(obj, Customer):
        return {
            "__type__": "Customer",
            "name": obj.name,
            "age": obj.age,
        }

    raise TypeError(f"Unsupported type {type(obj).__name__}")


def decode_custom(obj):
    if obj.get("__type__") == "Customer":
        return Customer(obj["name"], obj["age"])

    return obj


text = json.dumps(customer, default=encode_custom)

json.loads(text, object_hook=decode_custom)
# => Customer(name="Ada", age=30)


# Validate external fields before constructing trusted application objects.


# -----------------------------------------------------------------------------
# 20.11 JSONEncoder and JSONDecoder
# -----------------------------------------------------------------------------

class CustomerEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Customer):
            return asdict(obj)

        return super().default(obj)


json.dumps(customer, cls=CustomerEncoder)


encoder = json.JSONEncoder()

list(encoder.iterencode([1, 2, 3]))


decoder = json.JSONDecoder()

decoder.raw_decode('{"x":1} extra')
# => ({"x": 1}, 7)


# -----------------------------------------------------------------------------
# 20.12 JSON Lines
# -----------------------------------------------------------------------------

records = [
    {"name": "Ada", "seat": "A1"},
    {"name": "Lin", "seat": "A2"},
]

path = root / "bookings.jsonl"

with path.open("w", encoding="utf-8") as file:
    for record in records:
        print(json.dumps(record), file=file)


with path.open(encoding="utf-8") as file:
    for line in file:
        record = json.loads(line)

        print(record["name"])

# Ada
# Lin


# Repeated json.dump() calls without record boundaries do not form one JSON document.


# =============================================================================
# 21. CSV
# =============================================================================

import csv

# -----------------------------------------------------------------------------
# 21.1 Why split(",") fails
# -----------------------------------------------------------------------------

line = 'Ada,"London, UK",30'

line.split(",")
# => ["Ada", '"London', ' UK"', "30"]


next(csv.reader([line]))
# => ["Ada", "London, UK", "30"]


# -----------------------------------------------------------------------------
# 21.2 Writing CSV
# -----------------------------------------------------------------------------

path = root / "customers.csv"

with path.open("w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "city", "age"])

    writer.writerow(["Ada", "London, UK", 30])

    writer.writerow(["Lin", "Tokyo", 25])

    writer.writerows([
        ["Mia", "Paris", 27],
        ["Bo", "Rome", 40],
    ])


# Use newline="" for CSV reading and writing.


# -----------------------------------------------------------------------------
# 21.3 Reading CSV
# -----------------------------------------------------------------------------

with path.open(encoding="utf-8", newline="") as file:
    reader = csv.reader(file)

    header = next(reader)

    for row in reader:
        print(row)

# ["Ada", "London, UK", "30"]
# ["Lin", "Tokyo", "25"]
# ["Mia", "Paris", "27"]
# ["Bo", "Rome", "40"]


# Fields are normally returned as strings.


# -----------------------------------------------------------------------------
# 21.4 Dictionary readers
# -----------------------------------------------------------------------------

with path.open(encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    reader.fieldnames
    # => ["name", "city", "age"]

    for row in reader:
        name = row["name"]
        age = int(row["age"])

        print(name, age)


# -----------------------------------------------------------------------------
# 21.5 Dictionary writers
# -----------------------------------------------------------------------------

path = root / "seats.csv"

with path.open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["name", "seat"],
    )

    writer.writeheader()

    writer.writerow({
        "seat": "A1",
        "name": "Ada",
    })

    writer.writerows([
        {"name": "Lin", "seat": "A2"},
        {"name": "Mia", "seat": "A3"},
    ])


# Output column order follows fieldnames.


# -----------------------------------------------------------------------------
# 21.6 Missing and extra fields
# -----------------------------------------------------------------------------

text = "name,seat\nAda,A1,extra\nBo\n"

reader = csv.DictReader(
    StringIO(text),
    restkey="extra",
    restval="-",
)

next(reader)
# => {"name": "Ada", "seat": "A1", "extra": ["extra"]}

next(reader)
# => {"name": "Bo", "seat": "-"}


output = StringIO(newline="")

writer = csv.DictWriter(
    output,
    fieldnames=["name", "seat"],
    restval="Unknown",
    extrasaction="ignore",
)

writer.writerow({"name": "Ada", "age": 30})

output.getvalue()
# => "Ada,Unknown\r\n"


# extrasaction="raise" is the default.


# -----------------------------------------------------------------------------
# 21.7 Delimiters, quotes and escaping
# -----------------------------------------------------------------------------

text = 'Ada;"London; UK";30'

next(csv.reader([text], delimiter=";"))
# => ["Ada", "London; UK", "30"]


text = 'Ada,"She said ""Hello"""'

next(csv.reader([text]))
# => ["Ada", 'She said "Hello"']


next(csv.reader(["A, B, C"], skipinitialspace=True))
# => ["A", "B", "C"]


next(csv.reader(["A\tB\tC"], delimiter="\t"))
# => ["A", "B", "C"]


# -----------------------------------------------------------------------------
# 21.8 Quoting modes
# -----------------------------------------------------------------------------

csv.QUOTE_MINIMAL
csv.QUOTE_ALL
csv.QUOTE_NONNUMERIC
csv.QUOTE_NONE

csv.QUOTE_NOTNULL                   # Python 3.12+
csv.QUOTE_STRINGS                   # Python 3.12+


output = StringIO(newline="")

writer = csv.writer(output, quoting=csv.QUOTE_ALL)

writer.writerow(["Ada", 30])

output.getvalue()
# => '"Ada","30"\r\n'


next(csv.reader(
    ['"Ada",30'],
    quoting=csv.QUOTE_NONNUMERIC,
))

# => ["Ada", 30.0]


output = StringIO(newline="")

writer = csv.writer(
    output,
    quoting=csv.QUOTE_NOTNULL,
)

writer.writerow([None, "", "Ada", 3])

output.getvalue()
# => ',"","Ada","3"\r\n'

output.seek(0)

next(csv.reader(output, quoting=csv.QUOTE_NOTNULL))
# => [None, "", "Ada", "3"]


# -----------------------------------------------------------------------------
# 21.9 Multiline fields
# -----------------------------------------------------------------------------

stream = StringIO('1,"north\nroof"\r\n', newline="")

reader = csv.reader(stream)

next(reader)                        # => ["1", "north\nroof"]

reader.line_num                     # => 2


# One CSV record can occupy multiple physical lines.


# -----------------------------------------------------------------------------
# 21.10 Detecting a dialect
# -----------------------------------------------------------------------------

sample = "name;age\nAda;30\nLin;25\n"

sniffer = csv.Sniffer()

dialect = sniffer.sniff(sample)

dialect.delimiter                   # => ";"

sniffer.has_header(sample)          # Heuristic

list(csv.reader(StringIO(sample), dialect))


csv.list_dialects()

csv.get_dialect("excel")

csv.field_size_limit()


# -----------------------------------------------------------------------------
# 21.11 CSV validation
# -----------------------------------------------------------------------------

def read_customers(stream):
    reader = csv.DictReader(stream, strict=True)

    if reader.fieldnames != ["name", "age"]:
        raise ValueError("Expected name and age columns")

    for row in reader:
        if None in row:
            raise ValueError(f"Extra fields on line {reader.line_num}")

        if not row["name"] or row["age"] is None:
            raise ValueError(f"Missing fields on line {reader.line_num}")

        try:
            age = int(row["age"])
        except ValueError as error:
            error.add_note(f"CSV line {reader.line_num}")
            raise

        if age < 0:
            raise ValueError("Age cannot be negative")

        yield row["name"], age


data = StringIO("name,age\nAda,30\nLin,25\n")

list(read_customers(data))
# => [("Ada", 30), ("Lin", 25)]


# =============================================================================
# 22. SAFE FILE UPDATES
# =============================================================================

# -----------------------------------------------------------------------------
# 22.1 The problem with overwriting directly
# -----------------------------------------------------------------------------

# with open("settings.json", "w") as file:
#     json.dump(settings, file)
#
# Opening truncates the previous file.
# Serialization might fail halfway through.


# -----------------------------------------------------------------------------
# 22.2 Write a temporary file and replace the original
# -----------------------------------------------------------------------------

from tempfile import NamedTemporaryFile


def save_json(path, obj):
    path = Path(path)

    temporary = None

    try:
        with NamedTemporaryFile(
            mode="w",
            dir=path.parent,
            encoding="utf-8",
            delete=False,
        ) as file:
            temporary = Path(file.name)

            json.dump(
                obj,
                file,
                ensure_ascii=False,
                allow_nan=False,
            )

            file.flush()

            os.fsync(file.fileno())

        os.replace(temporary, path)

        temporary = None

    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


path = root / "settings.json"

save_json(path, {"theme": "dark"})

json.loads(path.read_text(encoding="utf-8"))
# => {"theme": "dark"}


try:
    save_json(path, {"theme": float("nan")})
except ValueError:
    print("Save failed")


json.loads(path.read_text(encoding="utf-8"))
# => {"theme": "dark"}


# The original survived the serialization failure.
#
# Same-directory temporary files support atomic replacement.
# Replacement can change permissions and other metadata.
# Full crash durability may require syncing the parent directory.
# Concurrent read-modify-write operations still need coordination.


# =============================================================================
# 23. PICKLE AND OBJECT SERIALIZATION
# =============================================================================

import pickle

# WARNING
# Loading pickle data can execute arbitrary code.
# Load only trusted, authenticated pickle data.


# -----------------------------------------------------------------------------
# 23.1 Pickle round trips
# -----------------------------------------------------------------------------

data = {
    "numbers": {1, 2, 3},
    "coordinates": (10, 20),
    "payload": b"ABC",
    "value": complex(1, 2),
}

encoded = pickle.dumps(data)

type(encoded)                       # => bytes

restored = pickle.loads(encoded)

restored == data                    # => True


# -----------------------------------------------------------------------------
# 23.2 File operations
# -----------------------------------------------------------------------------

path = root / "state.pkl"

with path.open("wb") as file:
    pickle.dump(data, file)


with path.open("rb") as file:
    restored = pickle.load(file)


# -----------------------------------------------------------------------------
# 23.3 Protocols
# -----------------------------------------------------------------------------

pickle.DEFAULT_PROTOCOL             # => 5 in Python 3.14
pickle.HIGHEST_PROTOCOL             # => 5 in Python 3.14

pickle.dumps(data, protocol=4)

pickle.dumps(data, protocol=pickle.HIGHEST_PROTOCOL)


# -----------------------------------------------------------------------------
# 23.4 Shared references
# -----------------------------------------------------------------------------

shared = [1, 2]

original = [shared, shared]

restored = pickle.loads(pickle.dumps(original))

restored[0] is restored[1]          # => True

restored[0] is shared               # => False


# -----------------------------------------------------------------------------
# 23.5 Recursive structures
# -----------------------------------------------------------------------------

recursive = []

recursive.append(recursive)

restored = pickle.loads(pickle.dumps(recursive))

restored[0] is restored             # => True


# json.dumps(recursive)             # ValueError


# -----------------------------------------------------------------------------
# 23.6 Pickling classes
# -----------------------------------------------------------------------------

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


point = Point(3, 4)

restored = pickle.loads(pickle.dumps(point))

restored.x                          # => 3
restored.y                          # => 4

type(restored) is Point             # => True


# Classes and functions are generally located by module and qualified name.
# Their definitions must be available when loading.


# pickle.dumps(lambda x: x + 1)
# Usually fails because a lambda lacks a suitable importable name.


# -----------------------------------------------------------------------------
# 23.7 __getstate__ and __setstate__
# -----------------------------------------------------------------------------

class SearchIndex:
    def __init__(self, words):
        self.words = list(words)
        self.cache = {}

    def __getstate__(self):
        return {
            "version": 1,
            "words": self.words,
        }

    def __setstate__(self, state):
        if state["version"] != 1:
            raise ValueError("Unsupported saved version")

        self.words = state["words"]
        self.cache = {}


index = SearchIndex(["Python", "Java"])

index.cache["Python"] = 10

restored = pickle.loads(pickle.dumps(index))

restored.words                      # => ["Python", "Java"]
restored.cache                      # => {}


# __init__ is generally skipped during ordinary unpickling.


# -----------------------------------------------------------------------------
# 23.8 __getnewargs__
# -----------------------------------------------------------------------------

class Span(tuple):
    def __new__(cls, start, end):
        return super().__new__(cls, (start, end))

    def __getnewargs__(self):
        return tuple(self)


span = Span(2, 5)

restored = pickle.loads(pickle.dumps(span))

restored                            # => (2, 5)

type(restored) is Span              # => True


# -----------------------------------------------------------------------------
# 23.9 __getnewargs_ex__
# -----------------------------------------------------------------------------

class Label(str):
    def __new__(cls, text, *, loud):
        obj = super().__new__(cls, text)

        obj.loud = loud

        return obj

    def __getnewargs_ex__(self):
        return ((str(self),), {"loud": self.loud})


label = Label("Ada", loud=True)

restored = pickle.loads(pickle.dumps(label))

restored                            # => "Ada"
restored.loud                       # => True


# -----------------------------------------------------------------------------
# 23.10 __reduce__ and __reduce_ex__
# -----------------------------------------------------------------------------

class Coordinates:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __reduce__(self):
        return (type(self), (self.x, self.y))


point = Coordinates(5, 7)

restored = pickle.loads(pickle.dumps(point))

(restored.x, restored.y)            # => (5, 7)


class VersionedCoordinates(Coordinates):
    def __reduce_ex__(self, protocol):
        return (type(self), (self.x, self.y))


# A reduction tuple may contain 2 through 6 elements:
#
# 1. Reconstruction callable
# 2. Positional arguments
# 3. Optional object state
# 4. Optional iterator of list items
# 5. Optional iterator of dictionary pairs
# 6. Optional state-setting callable


# -----------------------------------------------------------------------------
# 23.11 Object copying connections
# -----------------------------------------------------------------------------

import copy

original = {"data": [[1, 2], [3, 4]]}

shallow = copy.copy(original)
deep = copy.deepcopy(original)

shallow["data"] is original["data"]     # => True
deep["data"] is original["data"]        # => False


# copy can use the same reconstruction protocols as pickle.


# =============================================================================
# 24. REGULAR EXPRESSIONS
# =============================================================================

import re

# -----------------------------------------------------------------------------
# 24.1 Literal matches
# -----------------------------------------------------------------------------

text = "Python is fun"

re.search("Python", text)

re.search("Java", text)             # => None


bool(re.search("fun", text))        # => True

"fun" in text                       # => True


# Use string methods for simple literal operations.


# -----------------------------------------------------------------------------
# 24.2 Raw strings
# -----------------------------------------------------------------------------

"\n"                                # Newline

r"\n"                               # Backslash followed by n

"\\d+"                              # Same string as r"\d+"

r"\d+"                              # Regex for one or more digits


# r"abc\"                           # SyntaxError
# A raw string cannot end with an odd number of backslashes.


# -----------------------------------------------------------------------------
# 24.3 search, match and fullmatch
# -----------------------------------------------------------------------------

text = "abc123"

re.search(r"\d+", text).group()     # => "123"

re.match(r"\d+", text)              # => None

re.fullmatch(r"\d+", text)          # => None


re.match(r"\d+", "123abc").group()
# => "123"

re.fullmatch(r"\d+", "123abc")
# => None

re.fullmatch(r"\d+", "123").group()
# => "123"


# search()       Anywhere
# match()        Beginning
# fullmatch()    Entire region


# -----------------------------------------------------------------------------
# 24.4 Character classes
# -----------------------------------------------------------------------------

re.findall(r"[abc]", "cab123")      # => ["c", "a", "b"]

re.findall(r"[a-z]", "aB3z")        # => ["a", "z"]

re.findall(r"[A-Z]", "aB3Z")        # => ["B", "Z"]

re.findall(r"[0-9]", "A1B2")        # => ["1", "2"]

re.findall(r"[^0-9]", "A1B2")       # => ["A", "B"]

re.findall(r"[a-zA-Z0-9]", "A-1!")  # => ["A", "1"]


re.findall(r"[-a]", "a-b")          # => ["a", "-"]

re.findall(r"[.]", "a.b")           # => ["."]


# Inside [], most regex metacharacters lose their special behavior.


# -----------------------------------------------------------------------------
# 24.5 Shorthand character classes
# -----------------------------------------------------------------------------

re.findall(r"\d+", "a12 b34")
# => ["12", "34"]

re.findall(r"\D+", "a12 b34")
# => ["a", " b"]

re.findall(r"\w+", "Ada_Lin 123!")
# => ["Ada_Lin", "123"]

re.findall(r"\W+", "Ada_Lin 123!")
# => [" ", "!"]

re.findall(r"\s+", "A B\tC\nD")
# => [" ", "\t", "\n"]

re.findall(r"\S+", "A B\tC\nD")
# => ["A", "B", "C", "D"]


# Unicode by default in str patterns.

re.fullmatch(r"\d+", "１２３") is not None    # => True

re.fullmatch(r"[0-9]+", "１２３")             # => None

re.fullmatch(r"\d+", "１２３", re.ASCII)      # => None


# -----------------------------------------------------------------------------
# 24.6 The dot
# -----------------------------------------------------------------------------

re.findall(r".", "A\nB")            # => ["A", "B"]

re.findall(r".", "A\nB", re.DOTALL)
# => ["A", "\n", "B"]

re.findall(r"\.", "a.b.c")          # => [".", "."]


# -----------------------------------------------------------------------------
# 24.7 Quantifiers
# -----------------------------------------------------------------------------

# *         Zero or more
# +         One or more
# ?         Zero or one
# {3}       Exactly three
# {2,5}     Two through five
# {2,}      At least two
# {,5}      At most five


re.fullmatch(r"ab*c", "ac")         # Match

re.fullmatch(r"ab+c", "ac")         # => None

re.fullmatch(r"ab?c", "abc")        # Match

re.fullmatch(r"ab?c", "abbc")       # => None


re.findall(r"\d{3}", "1234567")
# => ["123", "456"]

re.findall(r"\d{2,4}", "1234567")
# => ["1234", "567"]


# Quantifiers apply to the immediately preceding atom.

re.fullmatch(r"ab{3}", "abbb")      # Match

re.fullmatch(r"(?:ab){3}", "ababab")
# Match


# -----------------------------------------------------------------------------
# 24.8 Greedy, lazy and possessive quantifiers
# -----------------------------------------------------------------------------

html = "<b>Hello</b><i>World</i>"

re.findall(r"<.*>", html)
# => ["<b>Hello</b><i>World</i>"]

re.findall(r"<.*?>", html)
# => ["<b>", "</b>", "<i>", "</i>"]


# Greedy           *    +    ?    {m,n}
# Lazy             *?   +?   ??   {m,n}?
# Possessive       *+   ++   ?+   {m,n}+
#
# Possessive quantifiers were added in Python 3.11.


re.fullmatch(r"a*a", "aaa")         # Match

re.fullmatch(r"a*+a", "aaa")        # => None


# Possessive matching prevents backtracking into that repetition.


# -----------------------------------------------------------------------------
# 24.9 Anchors and boundaries
# -----------------------------------------------------------------------------

re.search(r"^Hello", "Hello world")     # Match

re.search(r"world$", "Hello world")     # Match

re.search(r"\AHello", "Hello world")    # Match

re.search(r"world\Z", "Hello world")    # Match

re.search(r"world\z", "Hello world")    # Match, Python 3.14+


re.search(r"OK$", "OK\n")               # Match

re.search(r"OK\z", "OK\n")              # => None


re.findall(r"\bcat\b", "cat scatter cat")
# => ["cat", "cat"]

re.findall(r"\Bcat", "cat scatter")
# => ["cat"]


# Python 3.14 changed \B to also match empty input.

re.fullmatch(r"\B", "")             # Match in Python 3.14


# Inside a character class, \b represents a backspace.


# -----------------------------------------------------------------------------
# 24.10 Alternation
# -----------------------------------------------------------------------------

re.findall(r"cat|dog", "cat dog bird")
# => ["cat", "dog"]


re.search(r"a|ab", "ab").group()    # => "a"

re.search(r"ab|a", "ab").group()    # => "ab"


# Alternatives are tried left to right.

re.fullmatch(r"(?:cat|dog)s?", "dogs")   # Match


# -----------------------------------------------------------------------------
# 24.11 Capturing groups
# -----------------------------------------------------------------------------

match = re.fullmatch(r"([A-Z])(\d+)", "A123")

match.group()                       # => "A123"
match.group(0)                      # => "A123"
match.group(1)                      # => "A"
match.group(2)                      # => "123"

match.groups()                      # => ("A", "123")

match.group(1, 2)                   # => ("A", "123")

match[0]                            # => "A123"
match[1]                            # => "A"
match[2]                            # => "123"


match.start()                       # => 0
match.end()                         # => 4
match.span()                        # => (0, 4)

match.span(1)                       # => (0, 1)
match.span(2)                       # => (1, 4)


# -----------------------------------------------------------------------------
# 24.12 Named groups
# -----------------------------------------------------------------------------

pattern = r"(?P<row>[A-Z])(?P<number>[0-9]+)"

match = re.fullmatch(pattern, "B42")

match.group("row")                  # => "B"
match["number"]                     # => "42"

match.groupdict()
# => {"row": "B", "number": "42"}


match.lastindex                     # => 2
match.lastgroup                     # => "number"

match.string                        # => "B42"
match.pos                           # => 0
match.endpos                        # => 3

match.regs
# => ((0, 3), (0, 1), (1, 3))


# -----------------------------------------------------------------------------
# 24.13 Optional groups
# -----------------------------------------------------------------------------

match = re.fullmatch(r"([A-Z])([0-9]+)?", "A")

match.group(2)                      # => None

match.groups()                      # => ("A", None)

match.groups("missing")             # => ("A", "missing")

match.span(2)                       # => (-1, -1)


match = re.fullmatch(r"(a)+", "aaa")

match.group(1)                      # => "a"

match.span(1)                       # => (2, 3)

# A repeated capturing group retains its last capture.


# -----------------------------------------------------------------------------
# 24.14 Noncapturing groups
# -----------------------------------------------------------------------------

re.findall(r"(cat|dog)s?", "cats dogs")
# => ["cat", "dog"]

re.findall(r"(?:cat|dog)s?", "cats dogs")
# => ["cats", "dogs"]


# -----------------------------------------------------------------------------
# 24.15 findall versus finditer
# -----------------------------------------------------------------------------

text = "A12 B34 C56"

re.findall(r"[A-Z]\d+", text)
# => ["A12", "B34", "C56"]

re.findall(r"[A-Z](\d+)", text)
# => ["12", "34", "56"]

re.findall(r"([A-Z])(\d+)", text)
# => [("A", "12"), ("B", "34"), ("C", "56")]


for match in re.finditer(r"[A-Z]\d+", text):
    print(match.group(), match.span())

# A12 (0, 3)
# B34 (4, 7)
# C56 (8, 11)


# -----------------------------------------------------------------------------
# 24.16 Backreferences
# -----------------------------------------------------------------------------

re.fullmatch(r"(\w+)\s+\1", "hello hello")
# Match

re.fullmatch(r"(\w+)\s+\1", "hello world")
# => None


pattern = r"(?P<word>\w+)\s+(?P=word)"

re.search(pattern, "Python Python").group()
# => "Python Python"


re.findall(r"\b(\w+)\s+\1\b", "the the cat cat")
# => ["the", "cat"]


# -----------------------------------------------------------------------------
# 24.17 Lookaround
# -----------------------------------------------------------------------------

# (?=...)       Positive lookahead
# (?!...)       Negative lookahead
# (?<=...)      Positive lookbehind
# (?<!...)      Negative lookbehind


re.findall(r"\d+(?= USD)", "10 USD 20 EUR 30 USD")
# => ["10", "30"]


re.findall(r"\b\d+\b(?! USD)", "10 USD 20 EUR 30 USD")
# => ["20"]


re.findall(r"(?<=USD )\d+", "USD 10 EUR 20 USD 30")
# => ["10", "30"]


re.findall(r"(?<!\$)\b\d+\b", "$10 20 $30")
# => ["20"]


# Standard re lookbehind requires a fixed-width pattern.

# re.compile(r"(?<=a+)b")
# re.PatternError


# -----------------------------------------------------------------------------
# 24.18 Overlapping matches
# -----------------------------------------------------------------------------

re.findall(r"ana", "banana")
# => ["ana"]

re.findall(r"(?=(ana))", "banana")
# => ["ana", "ana"]


# -----------------------------------------------------------------------------
# 24.19 Splitting
# -----------------------------------------------------------------------------

re.split(r"[,;\s]+", "A,B;C D")
# => ["A", "B", "C", "D"]


re.split(r"(\d+)", "A10B2")
# => ["A", "10", "B", "2", ""]


re.split(r",", "A,B,C,D", maxsplit=2)
# => ["A", "B", "C,D"]


# Capturing groups retain matched separators.


# -----------------------------------------------------------------------------
# 24.20 Substitution
# -----------------------------------------------------------------------------

re.sub(r"\d+", "#", "A12 B34")
# => "A# B#"


re.sub(r"\d+", "#", "A12 B34", count=1)
# => "A# B34"


re.subn(r"\d+", "#", "A12 B34")
# => ("A# B#", 2)


re.sub(r"(\w+), (\w+)", r"\2 \1", "Lovelace, Ada")
# => "Ada Lovelace"


re.sub(r"(\d+)", r"[\g<1>0]", "A23 B17")
# => "A[230] B[170]"


re.sub(
    r"(?P<row>[A-Z])(?P<num>\d+)",
    r"\g<row>-\g<num>",
    "A1 B2",
)
# => "A-1 B-2"


# -----------------------------------------------------------------------------
# 24.21 Callable replacements
# -----------------------------------------------------------------------------

def double_number(match):
    return str(int(match.group()) * 2)


re.sub(r"\d+", double_number, "A10 B20")
# => "A20 B40"


re.sub(
    r"\b\w+\b",
    lambda match: match.group().upper(),
    "hello world",
)
# => "HELLO WORLD"


# -----------------------------------------------------------------------------
# 24.22 Compiled patterns
# -----------------------------------------------------------------------------

seat_pattern = re.compile(
    r"(?P<row>[A-Z])(?P<number>[1-9][0-9]*)"
)

seat_pattern.pattern
seat_pattern.flags
seat_pattern.groups                 # => 2

seat_pattern.groupindex
# => {"row": 1, "number": 2}


seat_pattern.fullmatch("A12")

seat_pattern.search("Seat A12")

seat_pattern.findall("A1 B2 C3")

list(seat_pattern.finditer("A1 B2 C3"))

seat_pattern.sub("SEAT", "A1 B2")


# Restrict a search to a region.

pattern = re.compile(r"\d+")

pattern.search("A12B34", 3, 6).group()
# => "34"


# -----------------------------------------------------------------------------
# 24.23 Flags
# -----------------------------------------------------------------------------

re.IGNORECASE                       # re.I
re.MULTILINE                        # re.M
re.DOTALL                           # re.S
re.VERBOSE                          # re.X
re.ASCII                            # re.A
re.LOCALE                           # re.L, bytes patterns only
re.UNICODE                          # re.U, redundant for str patterns
re.DEBUG
re.NOFLAG


re.findall(r"python", "Python PYTHON", re.I)
# => ["Python", "PYTHON"]


re.findall(r"^\w+", "A1\nB2\nC3", re.M)
# => ["A1", "B2", "C3"]


re.findall(r"^a", "A\na\nB", re.I | re.M)
# => ["A", "a"]


# -----------------------------------------------------------------------------
# 24.24 Inline flags
# -----------------------------------------------------------------------------

re.fullmatch(r"(?i)python", "PyThOn")
# Match

re.fullmatch(r"(?i:python)ABC", "PythonABC")
# Match

re.fullmatch(r"(?i:python)ABC", "Pythonabc")
# => None


# Global inline flags must appear at the beginning.
# Scoped flags affect only their group.


# -----------------------------------------------------------------------------
# 24.25 Verbose patterns
# -----------------------------------------------------------------------------

seat_pattern = re.compile(
    r"""
    (?P<row>[A-Z])           # Uppercase seat row
    (?P<number>
        [1-9]                # First nonzero digit
        [0-9]*               # Remaining digits
    )
    """,
    re.VERBOSE,
)

seat_pattern.fullmatch("C123").groupdict()
# => {"row": "C", "number": "123"}


# Whitespace is generally ignored in verbose mode.
# Use [ ] or \  to match a literal space.


# -----------------------------------------------------------------------------
# 24.26 Conditional groups
# -----------------------------------------------------------------------------

pattern = re.compile(r"(\()?([0-9]+)(?(1)\))")

pattern.fullmatch("123")            # Match
pattern.fullmatch("(123)")          # Match

pattern.fullmatch("(123")           # => None
pattern.fullmatch("123)")           # => None


# -----------------------------------------------------------------------------
# 24.27 Atomic groups
# -----------------------------------------------------------------------------

re.fullmatch(r"(a|ab)c", "abc")      # Match

re.fullmatch(r"(?>a|ab)c", "abc")    # => None


# An atomic group discards internal backtracking points.
# Python 3.11+


# -----------------------------------------------------------------------------
# 24.28 Escaping literal input
# -----------------------------------------------------------------------------

literal = "a+b.c?"

pattern = re.escape(literal)

re.fullmatch(pattern, "a+b.c?")     # Match


# re.escape() prepares literal pattern text.
# Replacement strings have separate escaping rules.


# -----------------------------------------------------------------------------
# 24.29 Regex errors
# -----------------------------------------------------------------------------

try:
    re.compile(r"[abc")
except re.PatternError as error:
    error.msg
    error.pattern
    error.pos
    error.lineno
    error.colno


re.error is re.PatternError         # => True


# String and byte patterns cannot be mixed.

re.search(rb"\d+", b"A123").group()
# => b"123"

# re.search(r"\d+", b"A123")        # TypeError


# Avoid ambiguous nested repetitions on large untrusted input.
# Prefer simple bounded validation patterns.


# =============================================================================
# 25. MATHEMATICS
# =============================================================================

import math
import cmath

# -----------------------------------------------------------------------------
# 25.1 Mathematical constants
# -----------------------------------------------------------------------------

math.pi                             # 3.141592653589793

math.tau                            # 2 * pi

math.e                              # 2.718281828459045

math.inf

-math.inf

math.nan


# -----------------------------------------------------------------------------
# 25.2 Rounding and decomposition
# -----------------------------------------------------------------------------

math.floor(3.9)                     # => 3
math.floor(-3.9)                    # => -4

math.ceil(3.1)                      # => 4
math.ceil(-3.1)                     # => -3

math.trunc(3.9)                     # => 3
math.trunc(-3.9)                    # => -3

math.fabs(-5)                       # => 5.0

math.modf(3.25)                     # => (0.25, 3.0)
math.modf(-3.25)                    # => (-0.25, -3.0)

math.copysign(5, -3)                # => -5.0

math.copysign(1, -0.0)              # => -1.0


# -----------------------------------------------------------------------------
# 25.3 Integer mathematics
# -----------------------------------------------------------------------------

math.factorial(5)                   # => 120

math.factorial(0)                   # => 1

# math.factorial(-1)                # ValueError
# math.factorial(5.0)               # TypeError


math.gcd(12, 18)                    # => 6

math.gcd(12, 18, 24)                # => 6

math.gcd()                          # => 0

math.lcm(4, 6)                      # => 12

math.lcm(0, 10)                     # => 0

math.lcm()                          # => 1


math.isqrt(25)                      # => 5
math.isqrt(26)                      # => 5


math.comb(5, 2)                     # => 10

math.perm(5, 2)                     # => 20

math.perm(5)                        # => 120

math.comb(3, 5)                     # => 0


# -----------------------------------------------------------------------------
# 25.4 Powers, roots and logarithms
# -----------------------------------------------------------------------------

math.sqrt(25)                       # => 5.0

math.cbrt(27)                       # Approximately 3.0

math.cbrt(-8)                       # Approximately -2.0

# math.sqrt(-1)                     # ValueError


pow(2, 10)                          # => 1024

math.pow(2, 10)                     # => 1024.0


math.exp(0)                         # => 1.0

math.exp2(5)                        # => 32.0

math.expm1(0.000001)                # More accurate for exp(x) - 1 near zero


math.log(math.e)                    # => 1.0

math.log(8, 2)                      # => 3.0

math.log2(1024)                     # => 10.0

math.log10(1000)                    # => 3.0

math.log1p(0.000001)                # More accurate for log(1 + x) near zero


# -----------------------------------------------------------------------------
# 25.5 Remainders
# -----------------------------------------------------------------------------

-7 % 4                              # => 1

math.fmod(-7, 4)                    # => -3.0

math.remainder(7, 4)                # => -1.0


# % follows the divisor's sign.
# fmod follows the dividend's sign.
# remainder uses a nearest-integer quotient.


# -----------------------------------------------------------------------------
# 25.6 Summation and products
# -----------------------------------------------------------------------------

numbers = [1e16, 1.0, -1e16]

math.fsum(numbers)                  # => 1.0

math.prod([2, 3, 4])                # => 24

math.prod([], start=10)             # => 10

math.sumprod([1, 2], [3, 4])        # => 11

# math.sumprod([1], [2, 3])         # ValueError


math.fma(2, 3, 4)                   # => 10.0

# fma(x, y, z) computes x*y + z with one final rounding.


# -----------------------------------------------------------------------------
# 25.7 Trigonometry
# -----------------------------------------------------------------------------

math.radians(180)                   # => pi

math.degrees(math.pi)               # => 180.0


math.sin(math.pi / 2)               # => 1.0

math.cos(0)                         # => 1.0

math.tan(0)                         # => 0.0


math.asin(1)
math.acos(1)
math.atan(1)

math.atan2(1, 1)                    # => pi / 4


math.sinh(1)
math.cosh(1)
math.tanh(1)

math.asinh(1)
math.acosh(1)
math.atanh(0.5)


# -----------------------------------------------------------------------------
# 25.8 Distances
# -----------------------------------------------------------------------------

math.hypot(3, 4)                    # => 5.0

math.hypot(2, 3, 6)                 # => 7.0

math.dist((0, 0), (3, 4))           # => 5.0


# -----------------------------------------------------------------------------
# 25.9 Floating-point accuracy
# -----------------------------------------------------------------------------

0.1 + 0.2 == 0.3                    # => False

math.isclose(0.1 + 0.2, 0.3)        # => True


math.isclose(
    100.0,
    100.01,
    rel_tol=0.001,
)
# => True


math.isclose(0.0000001, 0.0)
# => False

math.isclose(0.0000001, 0.0, abs_tol=0.000001)
# => True


math.isfinite(42)                   # => True

math.isfinite(math.inf)             # => False

math.isinf(-math.inf)               # => True

math.isnan(math.nan)                # => True


math.nan == math.nan                # => False

math.isclose(math.nan, math.nan)    # => False


# -----------------------------------------------------------------------------
# 25.10 Floating-point representation
# -----------------------------------------------------------------------------

math.frexp(8.0)                     # => (0.5, 4)

math.ldexp(0.5, 4)                  # => 8.0

math.ulp(1.0)                       # => 2.220446049250313e-16

math.nextafter(1.0, math.inf)
# => 1.0000000000000002


# -----------------------------------------------------------------------------
# 25.11 Special functions
# -----------------------------------------------------------------------------

math.gamma(5)                       # => 24.0

math.lgamma(5)                      # Natural log of abs(gamma(5))

math.erf(0)                         # => 0.0

math.erfc(0)                        # => 1.0


# -----------------------------------------------------------------------------
# 25.12 Complex mathematics
# -----------------------------------------------------------------------------

cmath.sqrt(-1)                      # => 1j

cmath.log(-1)                       # => 3.141592653589793j

cmath.phase(1j)                     # => pi / 2

cmath.polar(1j)                     # => (1.0, pi / 2)

cmath.rect(1, math.pi / 2)           # Approximately 1j


cmath.exp(1j * math.pi)              # Approximately -1 + 0j

cmath.isclose(
    cmath.exp(1j * math.pi),
    -1,
    abs_tol=1e-12,
)
# => True


cmath.sin(1j)
cmath.cos(1j)
cmath.tan(1j)

cmath.asin(1j)
cmath.acos(1j)
cmath.atan(2j)

cmath.sinh(1j)
cmath.cosh(1j)
cmath.tanh(1j)

cmath.asinh(1j)
cmath.acosh(1j)
cmath.atanh(1j)

cmath.isfinite(1 + 2j)              # => True


# =============================================================================
# 26. DECIMAL AND FRACTION
# =============================================================================

# -----------------------------------------------------------------------------
# 26.1 Decimal
# -----------------------------------------------------------------------------

from decimal import (
    Decimal,
    getcontext,
    localcontext,
    ROUND_HALF_EVEN,
    ROUND_HALF_UP,
    ROUND_DOWN,
    ROUND_UP,
    ROUND_FLOOR,
    ROUND_CEILING,
    ROUND_HALF_DOWN,
    ROUND_05UP,
    InvalidOperation,
    DivisionByZero,
    Inexact,
)


Decimal("0.1") + Decimal("0.2")
# => Decimal("0.3")


Decimal("0.1")
# => Decimal("0.1")

Decimal(0.1)
# => Decimal("0.1000000000000000055511151231257827021181583404541015625")


Decimal.from_float(0.1) == Decimal(0.1)
# => True


# Construct decimal currency amounts from strings or integer units.


# -----------------------------------------------------------------------------
# 26.2 Decimal arithmetic
# -----------------------------------------------------------------------------

price = Decimal("12.50")

quantity = 3

price * quantity                    # => Decimal("37.50")


Decimal("10") / Decimal("4")        # => Decimal("2.5")


# Decimal("1.2") + 0.3              # TypeError

Decimal("1.2") + 3                  # => Decimal("4.2")


# -----------------------------------------------------------------------------
# 26.3 Precision
# -----------------------------------------------------------------------------

getcontext().prec                   # Normally 28

with localcontext() as context:
    context.prec = 6

    Decimal(1) / Decimal(3)
    # => Decimal("0.333333")


with localcontext() as context:
    context.prec = 3

    Decimal("1234") + Decimal("0")
    # => Decimal("1.23E+3")


# Precision controls significant digits during calculations.


# -----------------------------------------------------------------------------
# 26.4 quantize()
# -----------------------------------------------------------------------------

amount = Decimal("2.345")

amount.quantize(
    Decimal("0.01"),
    rounding=ROUND_HALF_EVEN,
)
# => Decimal("2.34")


amount.quantize(
    Decimal("0.01"),
    rounding=ROUND_HALF_UP,
)
# => Decimal("2.35")


Decimal("2.351").quantize(
    Decimal("0.01"),
    rounding=ROUND_DOWN,
)
# => Decimal("2.35")


Decimal("-2.351").quantize(
    Decimal("0.01"),
    rounding=ROUND_FLOOR,
)
# => Decimal("-2.36")


# ROUND_DOWN        Toward zero
# ROUND_UP          Away from zero
# ROUND_FLOOR       Toward negative infinity
# ROUND_CEILING     Toward positive infinity
# ROUND_HALF_EVEN   Nearest, ties to even
# ROUND_HALF_UP     Nearest, ties away from zero
# ROUND_HALF_DOWN   Nearest, ties toward zero
# ROUND_05UP        Specialized decimal rounding


# -----------------------------------------------------------------------------
# 26.5 Decimal methods
# -----------------------------------------------------------------------------

x = Decimal("12.3400")

x.as_tuple()

x.as_integer_ratio()                # => (617, 50)

x.normalize()                       # => Decimal("12.34")

x.adjusted()                        # => 1

x.scaleb(2)                         # => Decimal("1234.00")

x.to_integral_value()               # => Decimal("12")

x.is_finite()                       # => True

x.is_signed()                       # => False

x.is_zero()                         # => False


Decimal("-5").copy_abs()            # => Decimal("5")

Decimal("5").copy_negate()          # => Decimal("-5")

Decimal("4").sqrt()                 # => Decimal("2")

Decimal("2").fma(3, 4)              # => Decimal("10")

Decimal("100").log10()              # => Decimal("2")


# -----------------------------------------------------------------------------
# 26.6 Decimal exceptions and traps
# -----------------------------------------------------------------------------

with localcontext() as context:
    context.traps[Inexact] = True

    try:
        Decimal(1) / Decimal(3)
    except Inexact:
        print("Result requires rounding")


with localcontext() as context:
    context.traps[DivisionByZero] = False

    Decimal(1) / Decimal(0)
    # => Decimal("Infinity")


# -----------------------------------------------------------------------------
# 26.7 Practical currency conversion
# -----------------------------------------------------------------------------

def parse_cents(text):
    try:
        amount = Decimal(text)
    except InvalidOperation as error:
        raise ValueError("Invalid monetary amount") from error

    if not amount.is_finite():
        raise ValueError("Amount must be finite")

    if not Decimal("0") <= amount <= Decimal("1000000"):
        raise ValueError("Amount outside permitted range")

    with localcontext() as context:
        context.traps[Inexact] = True

        try:
            amount = amount.quantize(Decimal("0.01"))
        except Inexact as error:
            raise ValueError("Too many decimal places") from error

    return int(amount * 100)


parse_cents("12.50")                # => 1250

parse_cents("7.5")                  # => 750

parse_cents("0.000")                # => 0

# parse_cents("1.234")              # ValueError
# parse_cents("NaN")                # ValueError


# -----------------------------------------------------------------------------
# 26.8 Fraction
# -----------------------------------------------------------------------------

from fractions import Fraction

Fraction(1, 3)                      # => Fraction(1, 3)

Fraction(2, 4)                      # => Fraction(1, 2)

Fraction(-2, -4)                    # => Fraction(1, 2)

Fraction(2, -4)                     # => Fraction(-1, 2)


Fraction("3/4")                     # => Fraction(3, 4)

Fraction("0.125")                   # => Fraction(1, 8)

Fraction("1.5e2")                   # => Fraction(150, 1)


# Fraction(1, 0)                    # ZeroDivisionError


# -----------------------------------------------------------------------------
# 26.9 Exact rational arithmetic
# -----------------------------------------------------------------------------

Fraction(1, 3) + Fraction(1, 6)
# => Fraction(1, 2)

Fraction(1, 3) * 3
# => Fraction(1, 1)

Fraction(2, 3) / Fraction(4, 5)
# => Fraction(5, 6)


Fraction(1, 2) == 0.5               # => True

Fraction(1, 3) == 1 / 3             # => False


# -----------------------------------------------------------------------------
# 26.10 Fraction methods
# -----------------------------------------------------------------------------

x = Fraction(6, 8)

x.numerator                         # => 3

x.denominator                       # => 4

x.as_integer_ratio()                # => (3, 4)

x.is_integer()                      # => False


Fraction.from_float(0.125)          # => Fraction(1, 8)

Fraction.from_decimal(Decimal("0.1"))
# => Fraction(1, 10)


Fraction.from_number(0.125)
# => Fraction(1, 8), Python 3.14+


Fraction(0.1)
# => Fraction(3602879701896397, 36028797018963968)


Fraction(0.1).limit_denominator()
# => Fraction(1, 10)

Fraction(math.pi).limit_denominator(1000)
# => Fraction(355, 113)


# =============================================================================
# 27. STATISTICS
# =============================================================================

import statistics as stats

data = [1, 2, 2, 3, 7]

# -----------------------------------------------------------------------------
# 27.1 Averages
# -----------------------------------------------------------------------------

stats.mean(data)                    # => 3

stats.fmean(data)                   # => 3.0

stats.mean([Fraction(1, 3), Fraction(2, 3)])
# => Fraction(1, 2)


stats.fmean([80, 90], weights=[1, 3])
# => 87.5


stats.geometric_mean([4, 16])       # Approximately 8.0

stats.harmonic_mean([2, 6])         # => 3.0


# -----------------------------------------------------------------------------
# 27.2 Medians and modes
# -----------------------------------------------------------------------------

stats.median(data)                  # => 2

stats.median([1, 2, 3, 4])          # => 2.5

stats.median_low([1, 2, 3, 4])      # => 2

stats.median_high([1, 2, 3, 4])     # => 3

stats.median_grouped([10, 10, 20, 20, 20], interval=10)


stats.mode(data)                    # => 2

stats.mode(["A", "B", "B", "A"])    # => "A"

stats.multimode(["A", "B", "B", "A"])
# => ["A", "B"]


# -----------------------------------------------------------------------------
# 27.3 Variance and standard deviation
# -----------------------------------------------------------------------------

data = [1, 2, 3]

stats.pvariance(data)               # => 0.6666666666666666

stats.variance(data)                # => 1

stats.pstdev(data)                  # Approximately 0.8165

stats.stdev(data)                   # => 1.0


# pvariance and pstdev use population formulas.
# variance and stdev use sample formulas.


# -----------------------------------------------------------------------------
# 27.4 Quantiles
# -----------------------------------------------------------------------------

stats.quantiles([1, 2, 3, 4], n=4)
# => [1.25, 2.5, 3.75]


stats.quantiles(
    [1, 2, 3, 4],
    n=4,
    method="inclusive",
)
# => [1.75, 2.5, 3.25]


# -----------------------------------------------------------------------------
# 27.5 Correlation and regression
# -----------------------------------------------------------------------------

x = [1, 2, 3]
y = [3, 5, 7]

stats.covariance(x, y)              # => 2.0

stats.correlation(x, y)             # => 1.0


line = stats.linear_regression(x, y)

line.slope                          # => 2.0

line.intercept                      # => 1.0

line.slope * 10 + line.intercept    # => 21.0


# -----------------------------------------------------------------------------
# 27.6 Normal distributions
# -----------------------------------------------------------------------------

distribution = stats.NormalDist(mu=100, sigma=15)

distribution.mean                   # => 100.0

distribution.stdev                  # => 15.0

distribution.cdf(100)               # => 0.5

distribution.inv_cdf(0.5)           # => 100.0

distribution.zscore(115)            # => 1.0

distribution.pdf(100)

distribution.samples(5, seed=42)


# -----------------------------------------------------------------------------
# 27.7 Kernel density estimation, Python 3.13+
# -----------------------------------------------------------------------------

density = stats.kde([1, 2, 3, 4, 5], h=1.0)

density(3)


sample = stats.kde_random(
    [1, 2, 3, 4, 5],
    h=1.0,
    seed=42,
)

sample()


# -----------------------------------------------------------------------------
# 27.8 Empty and insufficient data
# -----------------------------------------------------------------------------

# stats.mean([])                    # StatisticsError

# stats.variance([10])              # StatisticsError

stats.multimode([])                 # => []


issubclass(stats.StatisticsError, ValueError)
# => True


# Remove NaN values before applying ordering-based statistics.

data = [1.0, math.nan, 3.0]

clean = [x for x in data if not math.isnan(x)]

stats.mean(clean)                   # => 2.0


# =============================================================================
# 28. RANDOMNESS
# =============================================================================

import random

# -----------------------------------------------------------------------------
# 28.1 Random values
# -----------------------------------------------------------------------------

random.random()                     # 0.0 <= result < 1.0

random.uniform(1.5, 4.5)            # Float in the requested range

random.randint(1, 6)                # Includes both endpoints

random.randrange(1, 7)              # 1 through 6

random.randrange(0, 20, 2)          # Even integer from 0 through 18

random.getrandbits(8)               # 0 through 255

random.randbytes(8)                 # Eight pseudorandom bytes


# random.randrange(10.0)            # TypeError in modern Python

# random.randrange(1, 1)            # ValueError


# -----------------------------------------------------------------------------
# 28.2 Choosing elements
# -----------------------------------------------------------------------------

names = ["Ada", "Lin", "Mia", "Bo"]

random.choice(names)

random.choices(names, k=10)         # With replacement

random.sample(names, k=2)           # Without replacement


# random.choice([])                 # IndexError

# random.sample(names, 10)          # ValueError


# -----------------------------------------------------------------------------
# 28.3 Weighted choices
# -----------------------------------------------------------------------------

random.choices(
    ["common", "rare"],
    weights=[95, 5],
    k=10,
)


random.choices(
    ["common", "rare"],
    cum_weights=[95, 100],
    k=10,
)


random.sample(
    ["red", "blue"],
    counts=[4, 2],
    k=3,
)


# -----------------------------------------------------------------------------
# 28.4 Shuffling
# -----------------------------------------------------------------------------

cards = list(range(10))

result = random.shuffle(cards)

result                              # => None

cards                               # Shuffled in place


original = [1, 2, 3, 4]

shuffled_copy = random.sample(original, k=len(original))

original                            # => [1, 2, 3, 4]


# -----------------------------------------------------------------------------
# 28.5 Reproducibility
# -----------------------------------------------------------------------------

rng1 = random.Random(42)

rng2 = random.Random(42)

rng1.random() == rng2.random()      # => True

rng1.randint(1, 100) == rng2.randint(1, 100)
# => True


rng = random.Random(123)

state = rng.getstate()

first = rng.random()

rng.setstate(state)

second = rng.random()

first == second                     # => True


# Prefer independent Random instances for reproducible simulations.


# -----------------------------------------------------------------------------
# 28.6 Distributions
# -----------------------------------------------------------------------------

rng = random.Random(42)

rng.gauss(mu=100, sigma=15)

rng.normalvariate(mu=100, sigma=15)

rng.triangular(0, 10, 5)

rng.expovariate(2)

rng.lognormvariate(0, 1)

rng.betavariate(2, 5)

rng.gammavariate(2, 3)

rng.paretovariate(2)

rng.weibullvariate(1, 2)

rng.vonmisesvariate(0, 1)

rng.binomialvariate(n=10, p=0.5)    # Python 3.12+


# -----------------------------------------------------------------------------
# 28.7 Secure randomness
# -----------------------------------------------------------------------------

import secrets
import string

secrets.choice(["A", "B", "C"])

secrets.randbelow(10)               # 0 through 9

secrets.randbits(64)

secrets.token_bytes(16)             # 16 random bytes

secrets.token_hex(16)               # 32 hexadecimal characters

secrets.token_urlsafe(32)           # URL-safe random token


alphabet = string.ascii_letters + string.digits

password = "".join(
    secrets.choice(alphabet)
    for _ in range(24)
)


secrets.compare_digest(b"abc", b"abc")   # => True

secrets.compare_digest(b"abc", b"abd")   # => False


# random     Simulations, games and reproducible experiments
# secrets    Passwords, authentication tokens and security-sensitive values


# =============================================================================
# 29. DATES, TIMES AND TIME ZONES
# =============================================================================

from datetime import (
    date,
    time,
    datetime,
    timedelta,
    timezone,
    UTC,
)

import calendar

# -----------------------------------------------------------------------------
# 29.1 Dates
# -----------------------------------------------------------------------------

day = date(2024, 2, 29)

day.year                            # => 2024

day.month                           # => 2

day.day                             # => 29

day.isoformat()                     # => "2024-02-29"


date.today()

date.fromisoformat("2024-02-29")

date.fromisoformat("20240229")


# date(2023, 2, 29)                 # ValueError

# date(2025, 13, 1)                 # ValueError

# date(2025, 1, 0)                  # ValueError


# -----------------------------------------------------------------------------
# 29.2 Date properties and methods
# -----------------------------------------------------------------------------

day = date(2024, 2, 29)

day.weekday()                       # => 3, Monday is 0

day.isoweekday()                    # => 4, Monday is 1

day.isocalendar()
# => datetime.IsoCalendarDate(year=2024, week=9, weekday=4)


day.replace(day=28)

day.toordinal()

date.fromordinal(day.toordinal()) == day
# => True


date.fromisocalendar(2024, 9, 4)
# => date(2024, 2, 29)


date.min                            # => date(1, 1, 1)

date.max                            # => date(9999, 12, 31)

date.resolution                     # => timedelta(days=1)


# -----------------------------------------------------------------------------
# 29.3 Times
# -----------------------------------------------------------------------------

clock = time(14, 30, 15, 123456)

clock.hour                          # => 14
clock.minute                        # => 30
clock.second                        # => 15
clock.microsecond                   # => 123456

clock.isoformat()                   # => "14:30:15.123456"

clock.isoformat(timespec="minutes") # => "14:30"


time.fromisoformat("14:30:15")

time(12).replace(hour=18)


# time(24, 0)                       # ValueError

# time(12, 60)                      # ValueError

# time(12, 0, 60)                   # ValueError

# Python datetime does not represent leap seconds.


# -----------------------------------------------------------------------------
# 29.4 Datetimes
# -----------------------------------------------------------------------------

event = datetime(2025, 6, 15, 19, 30)

event.date()                        # => date(2025, 6, 15)

event.time()                        # => time(19, 30)

event.isoformat()                   # => "2025-06-15T19:30:00"

event.isoformat(sep=" ")
# => "2025-06-15 19:30:00"


datetime.combine(
    date(2025, 6, 15),
    time(19, 30),
)
# => datetime(2025, 6, 15, 19, 30)


datetime.now()                      # Local naive datetime

datetime.now(UTC)                   # UTC-aware datetime


# datetime.utcnow() is deprecated.
# Prefer datetime.now(UTC).


# -----------------------------------------------------------------------------
# 29.5 timedelta
# -----------------------------------------------------------------------------

duration = timedelta(
    days=2,
    hours=3,
    minutes=30,
)

duration.days                       # => 2

duration.seconds                    # => 12600

duration.microseconds               # => 0

duration.total_seconds()            # => 185400.0


timedelta(weeks=1) == timedelta(days=7)
# => True

timedelta(hours=25)
# => timedelta(days=1, seconds=3600)


negative = timedelta(seconds=-1)

negative.days                       # => -1

negative.seconds                    # => 86399

negative.total_seconds()            # => -1.0


# .seconds contains the within-day component.
# .total_seconds() represents the complete duration.


# -----------------------------------------------------------------------------
# 29.6 Date arithmetic
# -----------------------------------------------------------------------------

start = date(2024, 2, 28)

start + timedelta(days=1)
# => date(2024, 2, 29)

start + timedelta(days=2)
# => date(2024, 3, 1)


date(2025, 1, 10) - date(2025, 1, 1)
# => timedelta(days=9)


event = datetime(2025, 1, 1, 23, 30)

event + timedelta(hours=2)
# => datetime(2025, 1, 2, 1, 30)


timedelta(hours=2) * 3              # => timedelta(hours=6)

timedelta(hours=3) / 2              # => timedelta(minutes=90)

timedelta(hours=3) / timedelta(hours=1)
# => 3.0


# A date ignores timedelta sub-day components.

date(2025, 1, 1) + timedelta(hours=23)
# => date(2025, 1, 1)


# Months have variable lengths.

# timedelta(months=1)               # TypeError


# -----------------------------------------------------------------------------
# 29.7 Formatting dates with strftime
# -----------------------------------------------------------------------------

event = datetime(2025, 6, 15, 19, 30, 45)

event.strftime("%Y-%m-%d")
# => "2025-06-15"

event.strftime("%d/%m/%Y")
# => "15/06/2025"

event.strftime("%H:%M:%S")
# => "19:30:45"


f"{event:%Y-%m-%d %H:%M}"
# => "2025-06-15 19:30"


# %Y    Four-digit year
# %y    Two-digit year
# %m    Month number
# %B    Full month name
# %b    Abbreviated month name
# %d    Day of month
# %A    Weekday name
# %a    Abbreviated weekday name
# %j    Day of year
# %H    24-hour clock hour
# %I    12-hour clock hour
# %p    AM or PM
# %M    Minute
# %S    Second
# %f    Microsecond
# %z    UTC offset
# %Z    Time-zone name
# %%    Literal percent sign


# Some directives depend on locale or platform.


# -----------------------------------------------------------------------------
# 29.8 Parsing dates with strptime
# -----------------------------------------------------------------------------

datetime.strptime(
    "15/06/2025 19:30",
    "%d/%m/%Y %H:%M",
)
# => datetime(2025, 6, 15, 19, 30)


datetime.strptime("2025-06-15", "%Y-%m-%d").date()
# => date(2025, 6, 15)


# Python 3.14+

date.strptime("15/06/2025", "%d/%m/%Y")
# => date(2025, 6, 15)

time.strptime("19:30", "%H:%M")
# => time(19, 30)


# Include a suitable year for month/day parsing.

date.strptime("02/29;2000", "%m/%d;%Y")
# => date(2000, 2, 29)


# -----------------------------------------------------------------------------
# 29.9 ISO 8601
# -----------------------------------------------------------------------------

datetime.fromisoformat("2025-01-01T12:30:00")

datetime.fromisoformat("2025-01-01 12:30:00")

datetime.fromisoformat("2025-01-01T12:30:00+02:00")

datetime.fromisoformat("2025-01-01T12:30:00Z")


# The Z suffix indicates UTC.


# -----------------------------------------------------------------------------
# 29.10 Naive and aware datetimes
# -----------------------------------------------------------------------------

naive = datetime(2025, 1, 1, 12)

aware = datetime(2025, 1, 1, 12, tzinfo=UTC)

naive.tzinfo                        # => None

aware.tzinfo                        # => UTC

naive == aware                      # => False

# naive < aware                     # TypeError

# aware - naive                     # TypeError


# -----------------------------------------------------------------------------
# 29.11 Fixed UTC offsets
# -----------------------------------------------------------------------------

offset = timezone(timedelta(hours=5, minutes=30))

local = datetime(2025, 1, 1, 12, tzinfo=offset)

local.isoformat()
# => "2025-01-01T12:00:00+05:30"


local.astimezone(UTC).isoformat()
# => "2025-01-01T06:30:00+00:00"


local.utcoffset()
# => timedelta(seconds=19800)


# -----------------------------------------------------------------------------
# 29.12 replace versus astimezone
# -----------------------------------------------------------------------------

local = datetime(
    2025, 1, 1, 12,
    tzinfo=timezone(timedelta(hours=2)),
)

local.replace(tzinfo=UTC)
# => 12:00 UTC

local.astimezone(UTC)
# => 10:00 UTC


# replace() changes the attached time-zone information.
# astimezone() preserves the instant.


# -----------------------------------------------------------------------------
# 29.13 Geographic time zones
# -----------------------------------------------------------------------------

from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

# Requires an installed IANA time-zone database.

new_york = ZoneInfo("America/New_York")

london = ZoneInfo("Europe/London")

tokyo = ZoneInfo("Asia/Tokyo")


event = datetime(
    2025, 7, 1, 12,
    tzinfo=new_york,
)

event.astimezone(UTC).isoformat()
# => "2025-07-01T16:00:00+00:00"

event.astimezone(london).isoformat()
# => "2025-07-01T17:00:00+01:00"

event.astimezone(tokyo).isoformat()
# => "2025-07-02T01:00:00+09:00"


# -----------------------------------------------------------------------------
# 29.14 Daylight saving and fold
# -----------------------------------------------------------------------------

first = datetime(
    2025, 11, 2, 1, 30,
    tzinfo=new_york,
    fold=0,
)

second = first.replace(fold=1)


first.isoformat()
# => "2025-11-02T01:30:00-04:00"

second.isoformat()
# => "2025-11-02T01:30:00-05:00"


first.astimezone(UTC).isoformat()
# => "2025-11-02T05:30:00+00:00"

second.astimezone(UTC).isoformat()
# => "2025-11-02T06:30:00+00:00"


first == second                     # => True

second - first                      # => timedelta(0)


# Shared tzinfo triggers wall-clock comparison and subtraction.

second.astimezone(UTC) - first.astimezone(UTC)
# => timedelta(seconds=3600)


# Convert to UTC when measuring elapsed time across transitions.


# -----------------------------------------------------------------------------
# 29.15 Nonexistent local times
# -----------------------------------------------------------------------------

gap = datetime(
    2025, 3, 9, 2, 30,
    tzinfo=new_york,
)

# This local clock time was skipped.

round_trip = gap.astimezone(UTC).astimezone(new_york)

round_trip.isoformat()
# => "2025-03-09T03:30:00-04:00"


# Attaching ZoneInfo alone does not validate local-time existence.


# -----------------------------------------------------------------------------
# 29.16 Unix timestamps
# -----------------------------------------------------------------------------

epoch = datetime.fromtimestamp(0, UTC)

epoch.isoformat()
# => "1970-01-01T00:00:00+00:00"

epoch.timestamp()                   # => 0.0


now = datetime.now(UTC)

datetime.fromtimestamp(now.timestamp(), UTC)


# Naive datetime.timestamp() assumes the system's local time zone.


# -----------------------------------------------------------------------------
# 29.17 Calendar utilities
# -----------------------------------------------------------------------------

calendar.isleap(2024)               # => True

calendar.isleap(1900)               # => False

calendar.isleap(2000)               # => True

calendar.leapdays(2000, 2025)       # => 7


calendar.monthrange(2024, 2)
# => (3, 29)


calendar.weekday(2024, 2, 29)       # => 3

calendar.monthcalendar(2025, 1)

print(calendar.month(2025, 1))


# -----------------------------------------------------------------------------
# 29.18 Measuring execution time
# -----------------------------------------------------------------------------

import time as clock

clock.time()                        # Wall-clock timestamp

clock.time_ns()                     # Integer nanoseconds

clock.monotonic()                   # Monotonic clock

clock.monotonic_ns()

clock.perf_counter()                # High-resolution elapsed time

clock.perf_counter_ns()

clock.process_time()                # Process CPU time

clock.thread_time()                 # Current thread CPU time


start = clock.perf_counter()

result = sum(range(100_000))

elapsed = clock.perf_counter() - start


# clock.sleep(0.5)                  # Pause for approximately half a second


# =============================================================================
# 30. ENVIRONMENT VARIABLES AND COMMAND-LINE ARGUMENTS
# =============================================================================

import os
import sys

# -----------------------------------------------------------------------------
# 30.1 Environment variables
# -----------------------------------------------------------------------------

os.environ                          # Environment mapping

os.getenv("HOME")

os.getenv("MISSING_SETTING")        # => None, if absent

os.getenv("APP_PORT", "8000")       # Default if absent


os.environ["OBSERVATORY_MODE"] = "development"

os.environ["OBSERVATORY_MODE"]
# => "development"

os.getenv("OBSERVATORY_MODE")
# => "development"


del os.environ["OBSERVATORY_MODE"]

os.environ.pop("OBSERVATORY_MODE", None)


# Environment variable values are strings.

# os.environ["PORT"] = 8000         # TypeError

os.environ["PORT"] = "8000"

port = int(os.environ["PORT"])


# A present empty string does not trigger the default.

os.environ["EXAMPLE_SETTING"] = ""

os.getenv("EXAMPLE_SETTING", "default")
# => ""


# -----------------------------------------------------------------------------
# 30.2 Reading configuration safely
# -----------------------------------------------------------------------------

def read_port(environ):
    raw = environ.get("APP_PORT", "8000")

    try:
        port = int(raw)
    except ValueError as error:
        raise ValueError("APP_PORT must be an integer") from error

    if not 1 <= port <= 65535:
        raise ValueError("APP_PORT outside permitted range")

    return port


read_port({})                       # => 8000

read_port({"APP_PORT": "9000"})     # => 9000


def read_bool(value):
    match value.strip().lower():
        case "true" | "1" | "yes" | "on":
            return True

        case "false" | "0" | "no" | "off":
            return False

        case _:
            raise ValueError("Invalid boolean setting")


read_bool("false")                  # => False

bool("false")                       # => True


# -----------------------------------------------------------------------------
# 30.3 sys.argv
# -----------------------------------------------------------------------------

# Terminal command:
#
# python app.py Ada 3 --verbose


# Inside app.py:

# sys.argv
# => ["app.py", "Ada", "3", "--verbose"]


program = sys.argv[0]

arguments = sys.argv[1:]


# Arguments arrive as strings.


# -----------------------------------------------------------------------------
# 30.4 Standard streams
# -----------------------------------------------------------------------------

sys.stdin
sys.stdout
sys.stderr


print("Normal output", file=sys.stdout)

print("Diagnostic output", file=sys.stderr)


# text = sys.stdin.read()

# for line in sys.stdin:
#     print(line.rstrip())


# sys.stdout.write("Hello\n")
# sys.stdout.flush()


# Binary stream access when supported:

# sys.stdout.buffer.write(b"Hello\n")


# -----------------------------------------------------------------------------
# 30.5 Exit statuses
# -----------------------------------------------------------------------------

# sys.exit()                        # Success, status 0
# sys.exit(0)                       # Success
# sys.exit(1)                       # Failure
# sys.exit("Invalid input")         # Prints message, failure status


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]

    if not argv:
        print("Missing arguments", file=sys.stderr)
        return 1

    print(argv)

    return 0


# if __name__ == "__main__":
#     raise SystemExit(main())


# =============================================================================
# 31. ARGPARSE
# =============================================================================

import argparse

# -----------------------------------------------------------------------------
# 31.1 Positional arguments
# -----------------------------------------------------------------------------

parser = argparse.ArgumentParser(
    prog="greet",
    description="Greet a customer",
)

parser.add_argument("name")

args = parser.parse_args(["Ada"])

args.name                           # => "Ada"

vars(args)                          # => {"name": "Ada"}


# -----------------------------------------------------------------------------
# 31.2 Optional arguments
# -----------------------------------------------------------------------------

parser = argparse.ArgumentParser(prog="book")

parser.add_argument("customer")

parser.add_argument(
    "-n",
    "--quantity",
    type=int,
    default=1,
)

parser.add_argument(
    "-v",
    "--verbose",
    action="store_true",
)


args = parser.parse_args(["Ada"])

args.customer                       # => "Ada"
args.quantity                       # => 1
args.verbose                        # => False


args = parser.parse_args(["Ada", "-n", "4", "--verbose"])

args.quantity                       # => 4
args.verbose                        # => True


parser.parse_args(["Ada", "--quantity=3"]).quantity
# => 3


# -----------------------------------------------------------------------------
# 31.3 Choices
# -----------------------------------------------------------------------------

parser = argparse.ArgumentParser()

parser.add_argument(
    "--kind",
    choices=["adult", "child"],
    default="adult",
)

parser.parse_args(["--kind", "child"]).kind
# => "child"


# parser.parse_args(["--kind", "unknown"])
# Prints an error and normally raises SystemExit(2).


# -----------------------------------------------------------------------------
# 31.4 nargs
# -----------------------------------------------------------------------------

parser = argparse.ArgumentParser()

parser.add_argument("seats", nargs="+")

parser.parse_args(["A1", "A2"]).seats
# => ["A1", "A2"]


# nargs=2       Exactly two values
# nargs="?"     Zero or one
# nargs="*"     Zero or more
# nargs="+"     One or more


parser = argparse.ArgumentParser()

parser.add_argument("--color", nargs="?", const="auto", default="never")

parser.parse_args([]).color
# => "never"

parser.parse_args(["--color"]).color
# => "auto"

parser.parse_args(["--color", "always"]).color
# => "always"


# -----------------------------------------------------------------------------
# 31.5 Common actions
# -----------------------------------------------------------------------------

parser = argparse.ArgumentParser()

parser.add_argument("-v", "--verbose", action="count", default=0)

parser.add_argument("--tag", action="append")

parser.add_argument("--quiet", action="store_true")

parser.add_argument("--enable", action=argparse.BooleanOptionalAction)


args = parser.parse_args([
    "-vvv",
    "--tag", "python",
    "--tag", "files",
    "--no-enable",
])

args.verbose                        # => 3

args.tag                            # => ["python", "files"]

args.quiet                          # => False

args.enable                         # => False


# -----------------------------------------------------------------------------
# 31.6 Custom validators
# -----------------------------------------------------------------------------

def quantity(text):
    try:
        number = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError("Expected an integer") from None

    if not 1 <= number <= 8:
        raise argparse.ArgumentTypeError("Expected 1 through 8")

    return number


parser = argparse.ArgumentParser()

parser.add_argument("quantity", type=quantity)

parser.parse_args(["4"]).quantity   # => 4


# -----------------------------------------------------------------------------
# 31.7 Mutually exclusive arguments
# -----------------------------------------------------------------------------

parser = argparse.ArgumentParser()

group = parser.add_mutually_exclusive_group(required=True)

group.add_argument("--json", action="store_true")

group.add_argument("--csv", action="store_true")


parser.parse_args(["--json"])

# parser.parse_args([])             # Error

# parser.parse_args(["--json", "--csv"])
# Error


# -----------------------------------------------------------------------------
# 31.8 Subcommands
# -----------------------------------------------------------------------------

parser = argparse.ArgumentParser(prog="office")

commands = parser.add_subparsers(
    dest="command",
    required=True,
)

sell = commands.add_parser("sell")

sell.add_argument("customer")

sell.add_argument("seats", nargs="+")


cancel = commands.add_parser("cancel")

cancel.add_argument("number", type=int)


commands.add_parser("list")


args = parser.parse_args(["sell", "Ada", "A1", "A2"])

vars(args)
# => {"command": "sell", "customer": "Ada", "seats": ["A1", "A2"]}


args = parser.parse_args(["cancel", "12"])

vars(args)
# => {"command": "cancel", "number": 12}


# -----------------------------------------------------------------------------
# 31.9 Help and parsing behavior
# -----------------------------------------------------------------------------

parser.format_help()

parser.format_usage()

# parser.print_help()

# parser.print_usage()


parser = argparse.ArgumentParser(
    allow_abbrev=False,
    suggest_on_error=True,          # Python 3.14+
    color=False,                    # Python 3.14+
)

parser.add_argument("--verbose", action="store_true")

known, unknown = parser.parse_known_args([
    "--verbose",
    "--external-option",
])

known.verbose                       # => True

unknown                             # => ["--external-option"]


# -----------------------------------------------------------------------------
# 31.10 End of options
# -----------------------------------------------------------------------------

parser = argparse.ArgumentParser()

parser.add_argument("filename")

parser.parse_args(["--", "-report.txt"]).filename
# => "-report.txt"


# -- marks the end of option processing.


# =============================================================================
# 32. RUNNING EXTERNAL PROGRAMS
# =============================================================================

import subprocess

# -----------------------------------------------------------------------------
# 32.1 subprocess.run()
# -----------------------------------------------------------------------------

result = subprocess.run(
    [sys.executable, "-c", 'print("Hello")'],
    capture_output=True,
    text=True,
)

result.returncode                   # => 0

result.stdout                       # => "Hello\n"

result.stderr                       # => ""

result.args


# -----------------------------------------------------------------------------
# 32.2 Binary output
# -----------------------------------------------------------------------------

result = subprocess.run(
    [sys.executable, "-c", 'print("Hello")'],
    capture_output=True,
)

result.stdout                       # => b"Hello\n" on Unix


# -----------------------------------------------------------------------------
# 32.3 Nonzero exit statuses
# -----------------------------------------------------------------------------

result = subprocess.run(
    [sys.executable, "-c", "raise SystemExit(7)"],
    capture_output=True,
)

result.returncode                   # => 7


try:
    result.check_returncode()
except subprocess.CalledProcessError as error:
    error.returncode                # => 7


# -----------------------------------------------------------------------------
# 32.4 check=True
# -----------------------------------------------------------------------------

try:
    subprocess.run(
        [sys.executable, "-c", "raise SystemExit(3)"],
        check=True,
        capture_output=True,
    )
except subprocess.CalledProcessError as error:
    error.cmd
    error.returncode
    error.stdout
    error.stderr


# -----------------------------------------------------------------------------
# 32.5 Supplying input
# -----------------------------------------------------------------------------

result = subprocess.run(
    [
        sys.executable,
        "-c",
        "import sys\nprint(sys.stdin.read().upper())",
    ],
    input="hello",
    text=True,
    capture_output=True,
    check=True,
)

result.stdout                       # => "HELLO\n"


# -----------------------------------------------------------------------------
# 32.6 Timeouts
# -----------------------------------------------------------------------------

try:
    subprocess.run(
        [
            sys.executable,
            "-c",
            "import time\ntime.sleep(10)",
        ],
        timeout=0.1,
    )
except subprocess.TimeoutExpired:
    print("Process took too long")


# -----------------------------------------------------------------------------
# 32.7 Working directories and environments
# -----------------------------------------------------------------------------

result = subprocess.run(
    [
        sys.executable,
        "-c",
        'import os\nprint(os.getenv("APP_MODE"))',
    ],
    cwd=root,
    env={**os.environ, "APP_MODE": "test"},
    capture_output=True,
    text=True,
    check=True,
)

result.stdout                       # => "test\n"


# Passing env replaces the inherited environment mapping.
# Copy os.environ when you want to extend it.


# -----------------------------------------------------------------------------
# 32.8 Streaming processes
# -----------------------------------------------------------------------------

with subprocess.Popen(
    [sys.executable, "-c", "print(42)"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
) as process:
    output, errors = process.communicate()

    process.returncode              # => 0

output                              # => "42\n"


# communicate() drains both pipes and waits for completion.
# Capturing unlimited output can consume substantial memory.


# -----------------------------------------------------------------------------
# 32.9 Argument safety
# -----------------------------------------------------------------------------

name = "Ada Lovelace"

result = subprocess.run(
    [
        sys.executable,
        "-c",
        "import sys\nprint(sys.argv[1])",
        name,
    ],
    capture_output=True,
    text=True,
    check=True,
)

result.stdout                       # => "Ada Lovelace\n"


# Keep the executable and each argument separate.
# Avoid constructing shell commands from external input.
# shell=False is the default.


# =============================================================================
# 33. SQLITE AND RELATIONAL DATABASES
# =============================================================================

import sqlite3

# -----------------------------------------------------------------------------
# 33.1 Connections
# -----------------------------------------------------------------------------

db = sqlite3.connect(":memory:", autocommit=False)

sqlite3.sqlite_version

db.in_transaction                   # => True


# ":memory:" creates a private in-memory database.

# Persistent database:

# db = sqlite3.connect(root / "office.db", autocommit=False)


# -----------------------------------------------------------------------------
# 33.2 Creating a table
# -----------------------------------------------------------------------------

db.execute("""
    CREATE TABLE customers (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER NOT NULL CHECK (age >= 0),
        email TEXT UNIQUE
    )
""")

db.commit()


# INTEGER      Whole numbers
# REAL         Floating-point numbers
# TEXT         Text
# BLOB         Binary values
# NULL         Missing values


# -----------------------------------------------------------------------------
# 33.3 Inserting records
# -----------------------------------------------------------------------------

cursor = db.execute(
    """
    INSERT INTO customers(name, age, email)
    VALUES (?, ?, ?)
    """,
    ("Ada", 30, "ada@example.com"),
)

cursor.lastrowid                    # => 1

cursor.rowcount                     # => 1


db.execute(
    """
    INSERT INTO customers(name, age)
    VALUES (:name, :age)
    """,
    {"name": "Lin", "age": 25},
)


db.executemany(
    "INSERT INTO customers(name, age) VALUES (?, ?)",
    [
        ("Mia", 27),
        ("Bo", 40),
        ("Eli", 19),
    ],
)

db.commit()


# -----------------------------------------------------------------------------
# 33.4 Parameter binding
# -----------------------------------------------------------------------------

name = "O'Neil"

db.execute(
    "INSERT INTO customers(name, age) VALUES (?, ?)",
    (name, 35),
)

db.commit()


# Always bind external values using placeholders.

# db.execute(f"SELECT * FROM customers WHERE name = '{name}'")
# Unsafe and fragile.


# A single positional parameter requires a sequence.

db.execute(
    "SELECT * FROM customers WHERE id = ?",
    (1,),
)

# (1) is an integer.
# (1,) is a one-element tuple.


# Named placeholders require mappings in Python 3.14.

db.execute(
    "SELECT * FROM customers WHERE id = :id",
    {"id": 1},
)


# -----------------------------------------------------------------------------
# 33.5 Selecting records
# -----------------------------------------------------------------------------

cursor = db.execute("""
    SELECT id, name, age
    FROM customers
    ORDER BY id
""")

cursor.fetchone()                   # => (1, "Ada", 30)

cursor.fetchmany(2)
# => [(2, "Lin", 25), (3, "Mia", 27)]

cursor.fetchall()
# => [(4, "Bo", 40), (5, "Eli", 19), (6, "O'Neil", 35)]

cursor.fetchone()                   # => None

cursor.fetchall()                   # => []


# -----------------------------------------------------------------------------
# 33.6 Filtering and sorting
# -----------------------------------------------------------------------------

rows = db.execute(
    """
    SELECT name, age
    FROM customers
    WHERE age >= ?
    ORDER BY age DESC, name
    """,
    (30,),
)

list(rows)

# => [("Bo", 40), ("O'Neil", 35), ("Ada", 30)]


db.execute("""
    SELECT name
    FROM customers
    ORDER BY age
    LIMIT 2
""").fetchall()

# => [("Eli",), ("Lin",)]


# -----------------------------------------------------------------------------
# 33.7 Aggregate queries
# -----------------------------------------------------------------------------

db.execute("""
    SELECT COUNT(*), MIN(age), MAX(age)
    FROM customers
""").fetchone()

# => (6, 19, 40)


db.execute("""
    SELECT AVG(age)
    FROM customers
""").fetchone()


# -----------------------------------------------------------------------------
# 33.8 NULL
# -----------------------------------------------------------------------------

db.execute("""
    SELECT name
    FROM customers
    WHERE email IS NULL
    ORDER BY id
""").fetchall()


# WHERE email = NULL does not perform the intended test.

db.execute("SELECT NULL IS NULL").fetchone()
# => (1,)

db.execute("SELECT NULL = NULL").fetchone()
# => (None,)


# -----------------------------------------------------------------------------
# 33.9 Updating records
# -----------------------------------------------------------------------------

cursor = db.execute(
    "UPDATE customers SET age = ? WHERE name = ?",
    (31, "Ada"),
)

cursor.rowcount                     # => 1

db.commit()


# -----------------------------------------------------------------------------
# 33.10 Deleting records
# -----------------------------------------------------------------------------

cursor = db.execute(
    "DELETE FROM customers WHERE name = ?",
    ("Eli",),
)

cursor.rowcount                     # => 1

db.commit()


# -----------------------------------------------------------------------------
# 33.11 Transactions
# -----------------------------------------------------------------------------

db.execute(
    "UPDATE customers SET age = ? WHERE name = ?",
    (99, "Ada"),
)

db.rollback()

db.execute(
    "SELECT age FROM customers WHERE name = ?",
    ("Ada",),
).fetchone()

# => (31,)


# -----------------------------------------------------------------------------
# 33.12 Connection context manager
# -----------------------------------------------------------------------------

with db:
    db.execute(
        "INSERT INTO customers(name, age) VALUES (?, ?)",
        ("Jo", 28),
    )


# Commits on successful exit.
# Rolls back if an exception escapes.
# Leaves the connection open.


try:
    with db:
        db.execute(
            "INSERT INTO customers(name, age) VALUES (?, ?)",
            ("First", 20),
        )

        db.execute(
            "INSERT INTO customers(name, age) VALUES (?, ?)",
            ("Invalid", -1),
        )

except sqlite3.IntegrityError:
    print("Transaction rolled back")


db.execute(
    "SELECT name FROM customers WHERE name = ?",
    ("First",),
).fetchone()

# => None


# Catch transaction failures outside the with block.


# -----------------------------------------------------------------------------
# 33.13 Connection lifetime
# -----------------------------------------------------------------------------

db.close()


with closing(sqlite3.connect(":memory:", autocommit=False)) as db:
    with db:
        db.execute("CREATE TABLE examples(value INTEGER)")

        db.execute("INSERT INTO examples VALUES (?)", (42,))

    db.execute("SELECT * FROM examples").fetchall()
    # => [(42,)]


# db.execute("SELECT 1")
# sqlite3.ProgrammingError after closing


# -----------------------------------------------------------------------------
# 33.14 Autocommit behavior
# -----------------------------------------------------------------------------

# autocommit=False
# Python maintains an open transaction.
# commit() and rollback() begin a new transaction afterward.

# autocommit=True
# SQLite operates in autocommit mode.
# Connection.commit() and rollback() have no effect.

# sqlite3.LEGACY_TRANSACTION_CONTROL
# Historical behavior controlled partly by isolation_level.

# Choose the transaction mode explicitly.


# -----------------------------------------------------------------------------
# 33.15 Foreign keys
# -----------------------------------------------------------------------------

db = sqlite3.connect(":memory:", autocommit=True)

db.execute("PRAGMA foreign_keys = ON")

db.execute("PRAGMA foreign_keys").fetchone()
# => (1,)

db.autocommit = False


# Enable foreign keys before starting a transaction.


with db:
    db.execute("""
        CREATE TABLE customers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)

    db.execute("""
        CREATE TABLE bookings (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            seat TEXT NOT NULL UNIQUE,
            cents INTEGER NOT NULL CHECK (cents >= 0),

            FOREIGN KEY (customer_id)
                REFERENCES customers(id)
        )
    """)

    db.execute(
        "INSERT INTO customers(name) VALUES (?)",
        ("Ada",),
    )

    db.executemany(
        """
        INSERT INTO bookings(customer_id, seat, cents)
        VALUES (?, ?, ?)
        """,
        [
            (1, "A1", 1250),
            (1, "A2", 750),
        ],
    )


# -----------------------------------------------------------------------------
# 33.16 JOIN queries
# -----------------------------------------------------------------------------

db.execute("""
    SELECT customers.name, bookings.seat, bookings.cents
    FROM customers
    JOIN bookings
        ON customers.id = bookings.customer_id
    ORDER BY bookings.seat
""").fetchall()

# => [("Ada", "A1", 1250), ("Ada", "A2", 750)]


db.execute("""
    SELECT
        c.name,
        COUNT(b.id),
        COALESCE(SUM(b.cents), 0)
    FROM customers AS c
    LEFT JOIN bookings AS b
        ON c.id = b.customer_id
    GROUP BY c.id, c.name
""").fetchall()

# => [("Ada", 2, 2000)]


# -----------------------------------------------------------------------------
# 33.17 sqlite3.Row
# -----------------------------------------------------------------------------

db.row_factory = sqlite3.Row

row = db.execute("""
    SELECT id, name FROM customers
""").fetchone()

row[0]                              # => 1

row["name"]                         # => "Ada"

row.keys()                          # => ["id", "name"]

dict(row)                           # => {"id": 1, "name": "Ada"}


# -----------------------------------------------------------------------------
# 33.18 Conflict handling
# -----------------------------------------------------------------------------

with db:
    cursor = db.execute(
        """
        INSERT INTO bookings(customer_id, seat, cents)
        VALUES (?, ?, ?)
        ON CONFLICT(seat) DO NOTHING
        """,
        (1, "A1", 1250),
    )

    cursor.rowcount                 # => 0


# -----------------------------------------------------------------------------
# 33.19 Indexes
# -----------------------------------------------------------------------------

with db:
    db.execute("""
        CREATE INDEX IF NOT EXISTS bookings_customer
        ON bookings(customer_id)
    """)


plan = db.execute("""
    EXPLAIN QUERY PLAN
    SELECT * FROM bookings WHERE customer_id = 1
""").fetchall()


# Indexes can accelerate reads.
# They require storage and additional work during writes.


# -----------------------------------------------------------------------------
# 33.20 Python values and SQLite values
# -----------------------------------------------------------------------------

# None          NULL
# int           INTEGER, signed 64-bit
# float         REAL
# str           TEXT
# bytes         BLOB


# Explicitly convert application-specific values.

stamp = datetime.now(UTC).isoformat()

parsed = datetime.fromisoformat(stamp)


# Default date/datetime adapters and converters are deprecated.


# -----------------------------------------------------------------------------
# 33.21 Multiple SQL statements
# -----------------------------------------------------------------------------

with db:
    db.executescript("""
        CREATE TABLE notes (
            id INTEGER PRIMARY KEY,
            body TEXT NOT NULL
        );

        CREATE INDEX notes_body
        ON notes(body);
    """)


# execute() accepts a single statement.
# executescript() accepts a SQL script and has no parameter binding.
# Use fixed, trusted schema scripts.


# -----------------------------------------------------------------------------
# 33.22 Database backup
# -----------------------------------------------------------------------------

db.commit()

with closing(sqlite3.connect(":memory:", autocommit=True)) as backup:
    db.backup(backup)

    backup.execute("SELECT COUNT(*) FROM bookings").fetchone()
    # => (2,)


list(db.iterdump())

db.close()


# -----------------------------------------------------------------------------
# 33.23 SQLite exception hierarchy
# -----------------------------------------------------------------------------

# sqlite3.Error
# |
# +-- sqlite3.InterfaceError
# |
# +-- sqlite3.DatabaseError
#     +-- sqlite3.DataError
#     +-- sqlite3.OperationalError
#     +-- sqlite3.IntegrityError
#     +-- sqlite3.InternalError
#     +-- sqlite3.ProgrammingError
#     +-- sqlite3.NotSupportedError


# IntegrityError      Constraint violation
# OperationalError    Locked database, missing table, inaccessible file
# ProgrammingError    Incorrect parameter count, closed connection
# DataError           Data-related failure


# Parameter placeholders represent values.
# Use an explicit allowlist for dynamic column names.

columns = {
    "customer": "customer_id",
    "seat": "seat",
    "price": "cents",
}

requested = "price"

column = columns[requested]

query = f"SELECT * FROM bookings ORDER BY {column}"


# =============================================================================
# 34. HTTP, URLS AND APIS
# =============================================================================

from urllib.parse import (
    urlparse,
    urlsplit,
    urlunparse,
    urlunsplit,
    urlencode,
    parse_qs,
    parse_qsl,
    quote,
    unquote,
    quote_plus,
    unquote_plus,
    urljoin,
)

from urllib.request import Request, urlopen

from urllib.error import HTTPError, URLError

# Network examples use illustrative URLs.
# Later examples use mocked responses without network access.


# -----------------------------------------------------------------------------
# 34.1 URL components
# -----------------------------------------------------------------------------

url = "https://example.org:443/api/seats?row=A&limit=5#results"

parts = urlparse(url)

parts.scheme                        # => "https"

parts.netloc                        # => "example.org:443"

parts.hostname                      # => "example.org"

parts.port                          # => 443

parts.path                          # => "/api/seats"

parts.query                         # => "row=A&limit=5"

parts.fragment                      # => "results"


urlunparse(parts) == url            # => True


# -----------------------------------------------------------------------------
# 34.2 Encoding query parameters
# -----------------------------------------------------------------------------

params = {
    "name": "Ada Lovelace",
    "row": "A",
    "limit": 5,
}

query = urlencode(params)

query
# => "name=Ada+Lovelace&row=A&limit=5"


url = f"https://example.org/api/seats?{query}"


urlencode(
    {"seat": ["A1", "A2"]},
    doseq=True,
)
# => "seat=A1&seat=A2"


parse_qs("seat=A1&seat=A2&row=A")
# => {"seat": ["A1", "A2"], "row": ["A"]}


parse_qsl("seat=A1&seat=A2")
# => [("seat", "A1"), ("seat", "A2")]


# -----------------------------------------------------------------------------
# 34.3 URL escaping
# -----------------------------------------------------------------------------

quote("Ada Lovelace")                # => "Ada%20Lovelace"

quote_plus("Ada Lovelace")           # => "Ada+Lovelace"

unquote("Ada%20Lovelace")            # => "Ada Lovelace"

unquote_plus("Ada+Lovelace")         # => "Ada Lovelace"


quote("A/B", safe="")               # => "A%2FB"


urljoin(
    "https://example.org/api/",
    "seats",
)
# => "https://example.org/api/seats"


# An absolute second URL can replace the host.
# Validate external URLs before using them.


# -----------------------------------------------------------------------------
# 34.4 GET requests
# -----------------------------------------------------------------------------

request = Request(
    "https://example.org/api/seats",
    headers={
        "Accept": "application/json",
        "User-Agent": "Observatory/1.0",
    },
    method="GET",
)

request.full_url

request.get_method()                # => "GET"


# with urlopen(request, timeout=5) as response:
#     response.status
#     response.headers
#     response.geturl()
#
#     raw = response.read()
#
#     data = json.loads(raw.decode("utf-8"))


# -----------------------------------------------------------------------------
# 34.5 POST requests
# -----------------------------------------------------------------------------

payload = {
    "name": "Ada",
    "seats": ["A1", "A2"],
}

body = json.dumps(payload).encode("utf-8")

request = Request(
    "https://example.org/api/bookings",
    data=body,
    method="POST",
    headers={
        "Content-Type": "application/json",
        "Accept": "application/json",
    },
)


# -----------------------------------------------------------------------------
# 34.6 HTTP status codes
# -----------------------------------------------------------------------------

# 200   OK
# 201   Created
# 204   No Content
# 301   Moved Permanently
# 302   Found
# 304   Not Modified
# 400   Bad Request
# 401   Unauthorized
# 403   Forbidden
# 404   Not Found
# 409   Conflict
# 422   Unprocessable Content
# 429   Too Many Requests
# 500   Internal Server Error
# 502   Bad Gateway
# 503   Service Unavailable
# 504   Gateway Timeout


# -----------------------------------------------------------------------------
# 34.7 Handling HTTP errors
# -----------------------------------------------------------------------------

def fetch_bytes(url):
    try:
        with urlopen(url, timeout=5) as response:
            return response.read(1_000_000)

    except HTTPError as error:
        with error:
            raise RuntimeError(
                f"HTTP request failed with status {error.code}"
            ) from error

    except URLError as error:
        raise RuntimeError(
            f"Network request failed: {error.reason}"
        ) from error

    except TimeoutError as error:
        raise RuntimeError("Request timed out") from error


issubclass(HTTPError, URLError)      # => True

# Catch HTTPError before URLError.


# -----------------------------------------------------------------------------
# 34.8 A bounded JSON client
# -----------------------------------------------------------------------------

def get_json(url, *, opener=urlopen, limit=1_000_000):
    request = Request(
        url,
        headers={"Accept": "application/json"},
    )

    with opener(request, timeout=5) as response:
        if response.headers.get_content_type() != "application/json":
            raise ValueError("Expected JSON")

        raw = response.read(limit + 1)

    if len(raw) > limit:
        raise ValueError("Response too large")

    return json.loads(raw.decode("utf-8"))


# A socket timeout may apply to individual operations.
# It does not guarantee an overall request deadline.


# -----------------------------------------------------------------------------
# 34.9 Validating a response
# -----------------------------------------------------------------------------

def parse_available_seats(data):
    if not isinstance(data, dict):
        raise ValueError("Expected an object")

    seats = data.get("free")

    if not isinstance(seats, list):
        raise ValueError("Expected a seat list")

    if not all(
        isinstance(seat, str)
        and re.fullmatch(r"[A-Z][1-9][0-9]*", seat)
        for seat in seats
    ):
        raise ValueError("Invalid seat format")

    if len(set(seats)) != len(seats):
        raise ValueError("Duplicate seat")

    return tuple(seats)


parse_available_seats({"free": ["A1", "B2"]})
# => ("A1", "B2")


# parse_available_seats({"free": "A1"})
# ValueError


# Parsing valid JSON does not guarantee valid application data.


# =============================================================================
# 35. COMPILE, EVAL, EXEC AND ABSTRACT SYNTAX TREES
# =============================================================================

# These tools work with Python source code.
# Never run untrusted code through eval() or exec().


# -----------------------------------------------------------------------------
# 35.1 compile()
# -----------------------------------------------------------------------------

source = "2 + 3 * 4"

code = compile(source, "<expression>", "eval")

type(code)                          # => code

eval(code)                          # => 14


# compile(source, filename, mode, flags=0,
#         dont_inherit=False, optimize=-1)


# -----------------------------------------------------------------------------
# 35.2 Compilation modes
# -----------------------------------------------------------------------------

expression = compile("2 + 2", "<example>", "eval")

statements = compile(
    "x = 10\ny = x * 2",
    "<example>",
    "exec",
)

interactive = compile("2 + 2", "<example>", "single")


eval(expression)                    # => 4

exec(interactive)                   # Displays 4 in normal interactive semantics


# compile("x = 1", "<example>", "eval")
# SyntaxError


# "eval"       A single expression
# "exec"       A suite of statements
# "single"     A single interactive input


# -----------------------------------------------------------------------------
# 35.3 eval()
# -----------------------------------------------------------------------------

eval("10 + 20")                     # => 30

eval("[x * x for x in range(4)]")
# => [0, 1, 4, 9]

eval("max(1, 2, 3)")                # => 3


# eval("x = 10")                    # SyntaxError

# eval("return 10")                 # SyntaxError


# Expressions can contain function calls and side effects.


# -----------------------------------------------------------------------------
# 35.4 Globals and locals
# -----------------------------------------------------------------------------

namespace = {"x": 10, "y": 5}

eval("x + y", namespace)            # => 15


global_values = {"x": 10}

local_values = {"x": 20, "y": 3}

eval("x + y", global_values, local_values)
# => 23


# Python can insert __builtins__ into a globals dictionary.

namespace = {}

eval("1 + 2", namespace)

"__builtins__" in namespace         # => True


# Removing built-ins does not create a secure sandbox.


# -----------------------------------------------------------------------------
# 35.5 exec()
# -----------------------------------------------------------------------------

namespace = {}

result = exec(
    """
x = 10
y = x * 2
""",
    namespace,
)

result                              # => None

namespace["x"]                      # => 10

namespace["y"]                      # => 20


# -----------------------------------------------------------------------------
# 35.6 Defining functions dynamically
# -----------------------------------------------------------------------------

namespace = {}

exec(
    """
def square(value):
    return value * value
""",
    namespace,
)

namespace["square"](8)              # => 64


# -----------------------------------------------------------------------------
# 35.7 Separate globals and locals
# -----------------------------------------------------------------------------

global_values = {}

local_values = {}

exec(
    """
x = 3

def get_x():
    return x
""",
    global_values,
    local_values,
)

local_values["x"]                   # => 3

# local_values["get_x"]()
# NameError


# The function looks for x in its globals dictionary.


namespace = {}

exec(
    """
x = 3

def get_x():
    return x
""",
    namespace,
)

namespace["get_x"]()                # => 3


# Use an explicit namespace for results.
# Changes to default function locals have special semantics.


# -----------------------------------------------------------------------------
# 35.8 Reusing compiled code
# -----------------------------------------------------------------------------

code = compile("price * quantity", "<pricing>", "eval")

eval(code, {"price": 1250, "quantity": 3})
# => 3750

eval(code, {"price": 750, "quantity": 2})
# => 1500


# -----------------------------------------------------------------------------
# 35.9 ast.literal_eval()
# -----------------------------------------------------------------------------

import ast

ast.literal_eval("[1, 2, 3]")
# => [1, 2, 3]

ast.literal_eval("{'name': 'Ada', 'age': 30}")
# => {"name": "Ada", "age": 30}

ast.literal_eval("(1, 2, None)")
# => (1, 2, None)

ast.literal_eval("{1, 2, 3}")
# => {1, 2, 3}

ast.literal_eval("b'ABC'")
# => b"ABC"


# ast.literal_eval("1 + 2")         # ValueError

# ast.literal_eval("len([1, 2])")   # ValueError


# literal_eval avoids general code execution.
# Large or deeply nested input can exhaust memory or stack space.
# Apply size limits to external data.


# -----------------------------------------------------------------------------
# 35.10 Abstract syntax trees
# -----------------------------------------------------------------------------

tree = ast.parse("2 * 3", mode="eval")

ast.dump(tree)

# => "Expression(body=BinOp(left=Constant(value=2),
#     op=Mult(), right=Constant(value=3)))"


type(tree)                          # => ast.Expression

type(tree.body)                     # => ast.BinOp

type(tree.body.op)                  # => ast.Mult

tree.body.left.value                # => 2

tree.body.right.value               # => 3


ast.unparse(tree)                   # => "2 * 3"


# -----------------------------------------------------------------------------
# 35.11 Walking a syntax tree
# -----------------------------------------------------------------------------

tree = ast.parse("""
x = 10
y = x + 5
print(y)
""")

for node in ast.walk(tree):
    if isinstance(node, ast.Name):
        print(node.id)


# -----------------------------------------------------------------------------
# 35.12 NodeVisitor
# -----------------------------------------------------------------------------

class FunctionFinder(ast.NodeVisitor):
    def __init__(self):
        self.names = []

    def visit_FunctionDef(self, node):
        self.names.append(node.name)

        self.generic_visit(node)


tree = ast.parse("""
def first():
    pass

def second():
    pass
""")

visitor = FunctionFinder()

visitor.visit(tree)

visitor.names                       # => ["first", "second"]


# -----------------------------------------------------------------------------
# 35.13 NodeTransformer
# -----------------------------------------------------------------------------

class DoubleIntegers(ast.NodeTransformer):
    def visit_Constant(self, node):
        if type(node.value) is int:
            return ast.copy_location(
                ast.Constant(value=node.value * 2),
                node,
            )

        return node


tree = ast.parse("2 + 3", mode="eval")

tree = DoubleIntegers().visit(tree)

ast.fix_missing_locations(tree)

ast.unparse(tree)                   # => "4 + 6"

eval(compile(tree, "<tree>", "eval"))
# => 10


# =============================================================================
# 36. DEBUGGING
# =============================================================================

# -----------------------------------------------------------------------------
# 36.1 Inspecting values
# -----------------------------------------------------------------------------

customer = " Ada\n"

print(customer)

print(repr(customer))

print(f"{customer=}")

print(f"{type(customer)=}")

print(f"{len(customer)=}")


# -----------------------------------------------------------------------------
# 36.2 Inspecting function calls
# -----------------------------------------------------------------------------

def calculate_total(price, quantity):
    print(f"{price=}, {quantity=}")

    total = price * quantity

    print(f"{total=}")

    return total


calculate_total(1250, 3)

# price=1250, quantity=3
# total=3750


# -----------------------------------------------------------------------------
# 36.3 breakpoint()
# -----------------------------------------------------------------------------

def calculate_total(price, quantity):
    subtotal = price * quantity

    # breakpoint()

    discount = 200 if quantity >= 4 else 0

    return subtotal - discount


# Uncomment breakpoint() to open the configured debugger.


# -----------------------------------------------------------------------------
# 36.4 pdb commands
# -----------------------------------------------------------------------------

# h                 Help
# w                 View stack
# l                 List nearby source code
# ll                List entire current function
# n                 Next line
# s                 Step into a function
# r                 Continue until current function returns
# c                 Continue execution
# p variable        Print expression
# pp variable       Pretty-print expression
# a                 Show function arguments
# u                 Move up the stack
# d                 Move down the stack
# b 42              Set breakpoint at line 42
# b function        Set function breakpoint
# cl                Clear breakpoints
# q                 Quit debugging


# Terminal commands:
#
# python -m pdb app.py
# python -m pdb -m package_name


# -----------------------------------------------------------------------------
# 36.5 Postmortem debugging
# -----------------------------------------------------------------------------

import pdb

# try:
#     calculate_total(None, 4)
# except Exception:
#     pdb.post_mortem()


# -----------------------------------------------------------------------------
# 36.6 Inspecting objects and functions
# -----------------------------------------------------------------------------

import inspect

inspect.signature(calculate_total)

inspect.isfunction(calculate_total)     # => True

inspect.isclass(Customer)               # => True

inspect.ismethod("hello".upper)         # => False, built-in method

inspect.isbuiltin("hello".upper)        # => True


# inspect.getsource(calculate_total)
# Requires available source code.

inspect.getdoc(calculate_total)


# -----------------------------------------------------------------------------
# 36.7 Pretty printing
# -----------------------------------------------------------------------------

from pprint import pprint, pformat

data = {
    "customers": [
        {"name": "Ada", "seats": ["A1", "A2"]},
        {"name": "Lin", "seats": ["B1"]},
    ],
}

pprint(data, width=40, sort_dicts=False)

formatted = pformat(data, width=40)


# -----------------------------------------------------------------------------
# 36.8 Distinguish symptoms from causes
# -----------------------------------------------------------------------------

def find_customer(customers, name):
    return next(
        (customer for customer in customers if customer["name"] == name),
        None,
    )


customer = find_customer([], "Ada")

# customer["name"]                  # TypeError

# The missing lookup result caused the later failure.

if customer is None:
    print("Customer not found")


# =============================================================================
# 37. LOGGING
# =============================================================================

import logging

# -----------------------------------------------------------------------------
# 37.1 Logging levels
# -----------------------------------------------------------------------------

logging.DEBUG                       # => 10

logging.INFO                        # => 20

logging.WARNING                     # => 30

logging.ERROR                       # => 40

logging.CRITICAL                    # => 50


# -----------------------------------------------------------------------------
# 37.2 Basic configuration
# -----------------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(name)s %(message)s",
)

logger = logging.getLogger("observatory")


logger.debug("Detailed diagnostic information")

logger.info("Application started")

logger.warning("Low seat availability")

logger.error("Booking failed")

logger.critical("Database unavailable")


# At INFO level, DEBUG messages are filtered out.


# -----------------------------------------------------------------------------
# 37.3 Parameterized logging
# -----------------------------------------------------------------------------

customer = "Ada"

seat = "A1"

logger.info(
    "Reserved seat %s for %s",
    seat,
    customer,
)


# Formatting can be deferred until the message is emitted.


# -----------------------------------------------------------------------------
# 37.4 Exception logging
# -----------------------------------------------------------------------------

try:
    int("bad")
except ValueError:
    logger.exception("Failed to parse quantity")


# logger.exception() includes the active traceback.


try:
    1 / 0
except ZeroDivisionError:
    logger.error("Calculation failed", exc_info=True)


# -----------------------------------------------------------------------------
# 37.5 Named loggers and module hierarchy
# -----------------------------------------------------------------------------

application_logger = logging.getLogger("observatory")

sales_logger = logging.getLogger("observatory.sales")

database_logger = logging.getLogger("observatory.database")


# Common module-level pattern:

logger = logging.getLogger(__name__)


# -----------------------------------------------------------------------------
# 37.6 Custom handlers
# -----------------------------------------------------------------------------

stream = StringIO()

handler = logging.StreamHandler(stream)

formatter = logging.Formatter(
    "%(levelname)s | %(name)s | %(message)s"
)

handler.setFormatter(formatter)

logger = logging.getLogger("lesson.example")

logger.setLevel(logging.DEBUG)

logger.propagate = False

logger.addHandler(handler)

try:
    logger.info("Hello")
finally:
    logger.removeHandler(handler)
    handler.close()


stream.getvalue()
# => "INFO | lesson.example | Hello\n"


# -----------------------------------------------------------------------------
# 37.7 File logging and rotation
# -----------------------------------------------------------------------------

from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler(
    root / "application.log",
    maxBytes=1_000_000,
    backupCount=3,
    encoding="utf-8",
)

handler.setLevel(logging.INFO)

handler.setFormatter(logging.Formatter(
    "%(asctime)s %(levelname)s %(name)s %(message)s"
))

logger = logging.getLogger("observatory.file")

logger.setLevel(logging.INFO)

logger.propagate = False

logger.addHandler(handler)

try:
    logger.info("Application started")

    logger.warning("Only one seat remains")
finally:
    logger.removeHandler(handler)

    handler.close()


# -----------------------------------------------------------------------------
# 37.8 Contextual logging
# -----------------------------------------------------------------------------

logger = logging.getLogger("observatory.booking")

adapter = logging.LoggerAdapter(
    logger,
    {"booking_id": 42},
)

adapter.info("Payment received")


# A handler formatter can use %(booking_id)s.


# Avoid logging passwords, authentication tokens and sensitive personal data.


# =============================================================================
# 38. TESTING WITH UNITTEST
# =============================================================================

import unittest

# -----------------------------------------------------------------------------
# 38.1 A function to test
# -----------------------------------------------------------------------------

def ticket_total(kind, quantity):
    prices = {
        "adult": 1250,
        "child": 750,
    }

    if kind not in prices:
        raise ValueError("Unknown ticket type")

    if type(quantity) is not int:
        raise TypeError("Expected integer quantity")

    if not 1 <= quantity <= 8:
        raise ValueError("Quantity outside permitted range")

    subtotal = prices[kind] * quantity

    discount = 200 if quantity >= 4 else 0

    return subtotal - discount


ticket_total("adult", 1)             # => 1250

ticket_total("adult", 4)             # => 4800

ticket_total("child", 4)             # => 2800


# -----------------------------------------------------------------------------
# 38.2 Writing tests
# -----------------------------------------------------------------------------

class TicketTests(unittest.TestCase):
    def test_one_adult(self):
        self.assertEqual(ticket_total("adult", 1), 1250)

    def test_one_child(self):
        self.assertEqual(ticket_total("child", 1), 750)

    def test_group_discount(self):
        self.assertEqual(ticket_total("child", 4), 2800)

    def test_invalid_kind(self):
        with self.assertRaises(ValueError):
            ticket_total("unknown", 1)

    def test_wrong_type(self):
        with self.assertRaises(TypeError):
            ticket_total("adult", True)


# Terminal:
#
# python -m unittest
# python -m unittest -v
# python -m unittest test_tickets
# python -m unittest test_tickets.TicketTests
# python -m unittest test_tickets.TicketTests.test_one_adult


# -----------------------------------------------------------------------------
# 38.3 Common unittest checks
# -----------------------------------------------------------------------------

class ExampleTests(unittest.TestCase):
    def test_comparisons(self):
        self.assertEqual(2 + 2, 4)

        self.assertNotEqual(2, 3)

        self.assertTrue(10 > 5)

        self.assertFalse(10 < 5)

        self.assertGreater(10, 5)

        self.assertGreaterEqual(10, 10)

        self.assertLess(5, 10)

        self.assertLessEqual(5, 5)

    def test_identity(self):
        obj = []

        self.assertIs(obj, obj)

        self.assertIsNot([], [])

        self.assertIsNone(None)

        self.assertIsNotNone(42)

    def test_membership(self):
        self.assertIn("A1", ["A1", "A2"])

        self.assertNotIn("B1", ["A1", "A2"])

    def test_types(self):
        self.assertIsInstance(42, int)

        self.assertNotIsInstance("42", int)

    def test_floats(self):
        self.assertAlmostEqual(0.1 + 0.2, 0.3)

        self.assertAlmostEqual(10.02, 10.0, delta=0.05)

    def test_collections(self):
        self.assertListEqual([1, 2], [1, 2])

        self.assertTupleEqual((1, 2), (1, 2))

        self.assertDictEqual({"a": 1}, {"a": 1})

        self.assertSetEqual({1, 2}, {2, 1})

        self.assertCountEqual([1, 1, 2], [2, 1, 1])

    def test_strings(self):
        self.assertRegex("A123", r"^[A-Z]\d+$")

        self.assertNotRegex("ABC", r"\d+")

        self.assertMultiLineEqual("A\nB", "A\nB")


# -----------------------------------------------------------------------------
# 38.4 Additional Python 3.14 checks
# -----------------------------------------------------------------------------

class ModernTests(unittest.TestCase):
    def test_strings(self):
        self.assertStartsWith("Python", "Py")

        self.assertEndsWith("Python", "on")

        self.assertNotStartsWith("Python", "Java")

        self.assertNotEndsWith("Python", "xyz")

    def test_attributes(self):
        self.assertHasAttr("hello", "upper")

        self.assertNotHasAttr("hello", "append")

    def test_inheritance(self):
        self.assertIsSubclass(bool, int)

        self.assertNotIsSubclass(str, int)


# -----------------------------------------------------------------------------
# 38.5 Testing exceptions
# -----------------------------------------------------------------------------

class ErrorTests(unittest.TestCase):
    def test_zero_quantity(self):
        with self.assertRaises(ValueError) as caught:
            ticket_total("adult", 0)

        self.assertIn("Quantity", str(caught.exception))

    def test_invalid_type(self):
        with self.assertRaisesRegex(TypeError, "integer"):
            ticket_total("adult", 2.5)


# -----------------------------------------------------------------------------
# 38.6 Parameterized cases with subTest
# -----------------------------------------------------------------------------

class BoundaryTests(unittest.TestCase):
    def test_discount_boundary(self):
        cases = [
            ("adult", 1, 1250),
            ("adult", 3, 3750),
            ("adult", 4, 4800),
            ("adult", 8, 9800),
            ("child", 3, 2250),
            ("child", 4, 2800),
            ("child", 8, 5800),
        ]

        for kind, quantity, expected in cases:
            with self.subTest(kind=kind, quantity=quantity):
                self.assertEqual(
                    ticket_total(kind, quantity),
                    expected,
                )

    def test_invalid_quantities(self):
        for quantity in [-10, -1, 0, 9, 100]:
            with self.subTest(quantity=quantity):
                with self.assertRaises(ValueError):
                    ticket_total("adult", quantity)


# -----------------------------------------------------------------------------
# 38.7 Fixtures
# -----------------------------------------------------------------------------

class FileTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()

        self.path = Path(self.directory.name) / "data.txt"

    def tearDown(self):
        self.directory.cleanup()

    def test_save(self):
        self.path.write_text("Hello", encoding="utf-8")

        self.assertEqual(
            self.path.read_text(encoding="utf-8"),
            "Hello",
        )

    def test_directory_starts_empty(self):
        self.assertFalse(self.path.exists())


# setUp() and tearDown() run around each test.


# -----------------------------------------------------------------------------
# 38.8 Automatic cleanup
# -----------------------------------------------------------------------------

class SaferFileTests(unittest.TestCase):
    def setUp(self):
        folder = self.enterContext(
            tempfile.TemporaryDirectory()
        )

        self.root = Path(folder)

    def test_file(self):
        path = self.root / "example.txt"

        path.touch()

        self.assertTrue(path.exists())


# enterContext() registers cleanup even if a later setup operation fails.


class CleanupTests(unittest.TestCase):
    def setUp(self):
        self.stream = StringIO()

        self.addCleanup(self.stream.close)

    def test_stream(self):
        self.stream.write("Hello")

        self.assertEqual(self.stream.getvalue(), "Hello")


# -----------------------------------------------------------------------------
# 38.9 Class-wide fixtures
# -----------------------------------------------------------------------------

class SharedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.values = (1, 2, 3)

    @classmethod
    def tearDownClass(cls):
        del cls.values

    def test_length(self):
        self.assertEqual(len(self.values), 3)


# Avoid sharing mutable state across independent tests.


# -----------------------------------------------------------------------------
# 38.10 Skipping tests
# -----------------------------------------------------------------------------

class PlatformTests(unittest.TestCase):
    @unittest.skip("Feature unavailable in this example")
    def test_unavailable(self):
        pass

    @unittest.skipUnless(sys.platform == "win32", "Windows only")
    def test_windows(self):
        pass

    @unittest.skipIf(sys.platform == "win32", "Unix example")
    def test_unix(self):
        pass


# @unittest.expectedFailure documents a known failing test.
# An unexpected success is reported separately.


# -----------------------------------------------------------------------------
# 38.11 Testing warnings and logs
# -----------------------------------------------------------------------------

class DiagnosticTests(unittest.TestCase):
    def test_warning(self):
        with self.assertWarns(DeprecationWarning):
            old_function()

    def test_log(self):
        logger = logging.getLogger("test.example")

        with self.assertLogs("test.example", level="INFO") as result:
            logger.info("Hello")

        self.assertIn("Hello", result.output[0])

    def test_no_errors(self):
        with self.assertNoLogs("test.example", level="ERROR"):
            pass


# -----------------------------------------------------------------------------
# 38.12 Running tests programmatically
# -----------------------------------------------------------------------------

suite = unittest.defaultTestLoader.loadTestsFromTestCase(TicketTests)

runner = unittest.TextTestRunner(verbosity=2)

# result = runner.run(suite)

# result.wasSuccessful()
# result.testsRun
# result.failures
# result.errors
# result.skipped


# -----------------------------------------------------------------------------
# 38.13 doctest
# -----------------------------------------------------------------------------

import doctest


def square(x):
    """
    Return the square of x.

    >>> square(3)
    9

    >>> square(-4)
    16

    >>> square(0)
    0
    """
    return x * x


# doctest.testmod()

# Terminal:
#
# python -m doctest -v calculations.py


# =============================================================================
# 39. MOCKING AND DEPENDENCY INJECTION
# =============================================================================

from unittest.mock import (
    Mock,
    MagicMock,
    patch,
    call,
    create_autospec,
    mock_open,
)

# -----------------------------------------------------------------------------
# 39.1 Mock
# -----------------------------------------------------------------------------

payment = Mock()

payment.charge.return_value = True

payment.charge(1250)                # => True

payment.charge.called               # => True

payment.charge.call_count           # => 1

payment.charge.call_args            # => call(1250)


payment.charge.assert_called_once_with(1250)


# -----------------------------------------------------------------------------
# 39.2 Multiple calls
# -----------------------------------------------------------------------------

sender = Mock()

sender.send("A")

sender.send("B")

sender.send("C")

sender.send.call_args_list
# => [call("A"), call("B"), call("C")]


sender.send.assert_any_call("B")

sender.send.assert_has_calls([
    call("A"),
    call("B"),
    call("C"),
])


sender.reset_mock()

sender.send.call_count              # => 0


# -----------------------------------------------------------------------------
# 39.3 side_effect
# -----------------------------------------------------------------------------

service = Mock()

service.fetch.side_effect = [
    TimeoutError("Temporary failure"),
    {"status": "ok"},
]

try:
    service.fetch()
except TimeoutError:
    print("Retrying")


service.fetch()                     # => {"status": "ok"}

# service.fetch()                   # StopIteration


calculator = Mock()

calculator.double.side_effect = lambda x: x * 2

calculator.double(5)                # => 10


# -----------------------------------------------------------------------------
# 39.4 Mock specifications
# -----------------------------------------------------------------------------

class PaymentService:
    def charge(self, amount, *, currency):
        raise NotImplementedError


service = create_autospec(
    PaymentService,
    instance=True,
    spec_set=True,
)

service.charge.return_value = True

service.charge(1250, currency="USD")
# => True


# service.charge(1250)              # TypeError

# service.unknown()                 # AttributeError


# -----------------------------------------------------------------------------
# 39.5 Dependency injection
# -----------------------------------------------------------------------------

def process_payment(service, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")

    return service.charge(amount, currency="USD")


service = Mock()

service.charge.return_value = True

process_payment(service, 1250)      # => True

service.charge.assert_called_once_with(
    1250,
    currency="USD",
)


# -----------------------------------------------------------------------------
# 39.6 patch()
# -----------------------------------------------------------------------------

with patch("builtins.input", return_value="Ada"):
    name = input("Name? ")

name                                # => "Ada"


with patch("builtins.print") as mocked_print:
    print("Hello")

mocked_print.assert_called_once_with("Hello")


# Patch the name where the code under test looks it up.


# Suppose shop.py contains:
#
# from payments import charge
#
# def buy():
#     return charge(1250)
#
# Correct target:
#
# with patch("shop.charge", return_value=True):
#     shop.buy()


# -----------------------------------------------------------------------------
# 39.7 patch.object()
# -----------------------------------------------------------------------------

class Exchange:
    def rate(self):
        return 1.1


exchange = Exchange()

with patch.object(exchange, "rate", return_value=1.5):
    exchange.rate()                 # => 1.5

exchange.rate()                     # => 1.1


# -----------------------------------------------------------------------------
# 39.8 patch.dict()
# -----------------------------------------------------------------------------

settings = {"mode": "production"}

with patch.dict(settings, {"mode": "test"}):
    settings["mode"]                # => "test"

settings["mode"]                    # => "production"


with patch.dict(os.environ, {"APP_PORT": "9000"}):
    read_port(os.environ)           # => 9000


# -----------------------------------------------------------------------------
# 39.9 mock_open()
# -----------------------------------------------------------------------------

fake_open = mock_open(read_data="Hello\nWorld\n")

with patch("builtins.open", fake_open):
    with open("example.txt", encoding="utf-8") as file:
        text = file.read()

text                                # => "Hello\nWorld\n"

fake_open.assert_called_once_with(
    "example.txt",
    encoding="utf-8",
)


# Real temporary files provide stronger coverage for filesystem behavior.


# -----------------------------------------------------------------------------
# 39.10 Mocking an HTTP response
# -----------------------------------------------------------------------------

opener = MagicMock()

response = opener.return_value.__enter__.return_value

response.headers.get_content_type.return_value = "application/json"

response.read.return_value = b'{"free":["A2"]}'


data = get_json(
    "https://example.org/api/seats",
    opener=opener,
)

data                                # => {"free": ["A2"]}

parse_available_seats(data)         # => ("A2",)


opener.call_args.kwargs             # => {"timeout": 5}

response.read.assert_called_once_with(1_000_001)


# -----------------------------------------------------------------------------
# 39.11 Mocking time
# -----------------------------------------------------------------------------

def elapsed_operation(operation, *, timer=clock.perf_counter):
    start = timer()

    result = operation()

    elapsed = timer() - start

    return result, elapsed


timer = Mock(side_effect=[10.0, 12.5])

elapsed_operation(lambda: 42, timer=timer)
# => (42, 2.5)


# -----------------------------------------------------------------------------
# 39.12 Unit versus integration tests
# -----------------------------------------------------------------------------

# Unit test:
#     Test ticket pricing using ordinary Python values.
#
# Integration test:
#     Save and retrieve a booking through a real SQLite database.
#
# End-to-end test:
#     Launch the command-line application as a subprocess.
#
# Regression test:
#     Reproduce a past bug and verify its fix.
#
# Boundary test:
#     Test quantities 0, 1, 3, 4, 8 and 9.
#
# Property-style test:
#     Verify a relationship across many generated inputs.


class PricingProperties(unittest.TestCase):
    def test_prices_are_positive(self):
        for kind in ("adult", "child"):
            for quantity in range(1, 9):
                with self.subTest(kind=kind, quantity=quantity):
                    total = ticket_total(kind, quantity)

                    self.assertIs(type(total), int)

                    self.assertGreater(total, 0)


# =============================================================================
# 40. PROJECT — A PERSISTENT OBSERVATORY BOOKING APPLICATION
# =============================================================================
#
# Previous parts:
#
# Part 1    Ticket pricing
# Part 2    Seat reservations and waiting lists
# Part 3    Functions, generators and booking events
# Part 4    Booking objects and pricing policies
#
# Part 5    Persistent storage, validation, transactions and a CLI
#
# This version is self-contained.
#
# Features:
#
# - SQLite persistence
# - Eight available seats, A1 through A8
# - Adult and child tickets
# - Mixed ticket types
# - Group discounts
# - Duplicate-seat prevention
# - Historical sale prices
# - Cancellation and refunds
# - Transaction rollback
# - Command-line interface
# - Automated tests
#
# The project below was tested on CPython 3.14.
# It uses SQLite 3.24+ for UPSERT syntax.
#
# =============================================================================
# FILE 1 — office.py
# =============================================================================

import argparse
import re
import sqlite3
import sys

from contextlib import closing, contextmanager


# -----------------------------------------------------------------------------
# 40.1 Configuration
# -----------------------------------------------------------------------------

PRICES = {
    "adult": 1250,
    "child": 750,
}

LAYOUT = tuple(f"A{n}" for n in range(1, 9))


# -----------------------------------------------------------------------------
# 40.2 Database schema
# -----------------------------------------------------------------------------

SCHEMA = """
CREATE TABLE IF NOT EXISTS sales (
    id       INTEGER PRIMARY KEY,
    customer TEXT NOT NULL,
    cents    INTEGER NOT NULL CHECK (cents >= 0)
);

CREATE TABLE IF NOT EXISTS tickets (
    sale_id  INTEGER NOT NULL REFERENCES sales(id),
    seat     TEXT NOT NULL,
    kind     TEXT NOT NULL CHECK (kind IN ('adult', 'child')),
    released INTEGER NOT NULL DEFAULT 0
             CHECK (released IN (0, 1)),

    PRIMARY KEY (sale_id, seat)
);

CREATE UNIQUE INDEX IF NOT EXISTS occupied
ON tickets(seat)
WHERE released = 0;
"""


# Only active tickets participate in the unique seat index.
# Cancelled tickets remain available for historical reporting.


# -----------------------------------------------------------------------------
# 40.3 Application exception
# -----------------------------------------------------------------------------

class BookingError(ValueError):
    pass


# -----------------------------------------------------------------------------
# 40.4 Database lifetime
# -----------------------------------------------------------------------------

@contextmanager
def database(path):
    with closing(sqlite3.connect(path, autocommit=True)) as db:
        db.execute("PRAGMA foreign_keys = ON")

        db.autocommit = False

        with db:
            db.executescript(SCHEMA)

        yield db


# -----------------------------------------------------------------------------
# 40.5 Parse a ticket specification
# -----------------------------------------------------------------------------

def parse_ticket(spec):
    seat, separator, kind = spec.partition(":")

    match = re.fullmatch(
        r"([A-Za-z])0*([1-9][0-9]*)",
        seat.strip(),
    )

    kind = kind.strip().lower()

    if not match or not separator or kind not in PRICES:
        raise BookingError(f"invalid ticket {spec!r}")

    code = match[1].upper() + match[2]

    if code not in LAYOUT:
        raise BookingError(f"unknown seat {code}")

    return code, kind


# Examples:

# parse_ticket("A1:adult")          # => ("A1", "adult")

# parse_ticket("a01:child")         # => ("A1", "child")

# parse_ticket(" A2 : ADULT ")      # => ("A2", "adult")

# parse_ticket("A0:adult")          # BookingError

# parse_ticket("A9:adult")          # BookingError

# parse_ticket("A1:unknown")        # BookingError


# -----------------------------------------------------------------------------
# 40.6 Pricing
# -----------------------------------------------------------------------------

def quote(tickets):
    subtotal = sum(
        PRICES[kind]
        for seat, kind in tickets
    )

    return subtotal - (200 if len(tickets) >= 4 else 0)


# quote([("A1", "adult")])
# => 1250

# quote([
#     ("A1", "adult"),
#     ("A2", "child"),
# ])
# => 2000


# -----------------------------------------------------------------------------
# 40.7 Selling tickets
# -----------------------------------------------------------------------------

def sell(db, customer, specs):
    customer = customer.strip()

    if not customer or not 1 <= len(specs) <= 8:
        raise BookingError("provide a name and 1 to 8 tickets")

    tickets = [parse_ticket(spec) for spec in specs]

    seats = {seat for seat, kind in tickets}

    if len(seats) != len(tickets):
        raise BookingError("duplicate seat")

    cents = quote(tickets)

    with db:
        cursor = db.execute(
            """
            INSERT INTO sales(customer, cents)
            VALUES (?, ?)
            """,
            (customer, cents),
        )

        number = cursor.lastrowid

        for seat, kind in tickets:
            cursor = db.execute(
                """
                INSERT INTO tickets(sale_id, seat, kind)
                VALUES (?, ?, ?)

                ON CONFLICT(seat)
                WHERE released = 0
                DO NOTHING
                """,
                (number, seat, kind),
            )

            if cursor.rowcount == 0:
                raise BookingError(f"{seat} is occupied")

    return number, cents


# If any requested seat is occupied, the entire sale rolls back.


# -----------------------------------------------------------------------------
# 40.8 Cancelling a sale
# -----------------------------------------------------------------------------

def cancel(db, number):
    if type(number) is not int or not 1 <= number < 2**63:
        raise BookingError("invalid sale number")

    with db:
        cursor = db.execute(
            """
            UPDATE tickets
            SET released = 1

            WHERE sale_id = ?
              AND released = 0
            """,
            (number,),
        )

        if cursor.rowcount == 0:
            raise BookingError("no active sale with that number")

        cents, = db.execute(
            """
            SELECT cents
            FROM sales
            WHERE id = ?
            """,
            (number,),
        ).fetchone()

    return cents


# Refund the original stored amount.
# Changes to current ticket prices do not affect historical refunds.


# -----------------------------------------------------------------------------
# 40.9 Available seats
# -----------------------------------------------------------------------------

def available(db):
    with db:
        taken = {
            seat
            for (seat,) in db.execute(
                """
                SELECT seat
                FROM tickets
                WHERE released = 0
                """
            )
        }

    return [
        seat
        for seat in LAYOUT
        if seat not in taken
    ]


# -----------------------------------------------------------------------------
# 40.10 Formatting currency
# -----------------------------------------------------------------------------

def money(cents):
    whole, part = divmod(cents, 100)

    return f"${whole}.{part:02d}"


# money(1250)                       # => "$12.50"

# money(750)                        # => "$7.50"

# money(2800)                       # => "$28.00"


# -----------------------------------------------------------------------------
# 40.11 The command-line interface
# -----------------------------------------------------------------------------

def main(argv=None):
    parser = argparse.ArgumentParser(prog="office")

    parser.add_argument(
        "--db",
        default="office.sqlite3",
    )

    commands = parser.add_subparsers(
        dest="action",
        required=True,
    )

    buy = commands.add_parser("sell")

    buy.add_argument("customer")

    buy.add_argument(
        "tickets",
        nargs="+",
        metavar="SEAT:KIND",
    )

    refund = commands.add_parser("cancel")

    refund.add_argument("number", type=int)

    commands.add_parser("free")

    args = parser.parse_args(argv)

    try:
        with database(args.db) as db:
            match args.action:
                case "sell":
                    number, cents = sell(
                        db,
                        args.customer,
                        args.tickets,
                    )

                    result = f"sale {number} charged {money(cents)}"

                case "cancel":
                    cents = cancel(db, args.number)

                    result = f"refund {money(cents)}"

                case "free":
                    result = " ".join(available(db)) or "sold out"

    except BookingError as error:
        print(error, file=sys.stderr)

        return 1

    except sqlite3.Error as error:
        print(f"database error: {error}", file=sys.stderr)

        return 3

    print(result)

    return 0


# -----------------------------------------------------------------------------
# 40.12 Entry point
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    raise SystemExit(main())


# =============================================================================
# END OF office.py
# =============================================================================

# -----------------------------------------------------------------------------
# 40.13 Example terminal session
# -----------------------------------------------------------------------------

# python office.py free
#
# A1 A2 A3 A4 A5 A6 A7 A8


# python office.py sell Ada A1:child A2:child A3:child A4:child
#
# sale 1 charged $28.00


# python office.py free
#
# A5 A6 A7 A8


# python office.py sell Bo A5:adult A1:child
#
# A1 is occupied


# python office.py free
#
# A5 A6 A7 A8


# A5 remained free because the failed transaction rolled back.


# python office.py cancel 1
#
# refund $28.00


# python office.py free
#
# A1 A2 A3 A4 A5 A6 A7 A8


# python office.py cancel 1
#
# no active sale with that number


# python office.py sell Lin A1:adult
#
# sale 2 charged $12.50


# python office.py --db alternative.sqlite3 free
#
# A1 A2 A3 A4 A5 A6 A7 A8


# -----------------------------------------------------------------------------
# 40.14 Exit statuses
# -----------------------------------------------------------------------------

# 0    Successful command
# 1    Booking validation failure
# 2    Invalid command-line arguments
# 3    SQLite database failure


# -----------------------------------------------------------------------------
# 40.15 Current design boundaries
# -----------------------------------------------------------------------------

# One observatory performance.
# Eight fixed seats.
# One SQLite database file.
# Prices stored as integer cents.
# Sales retained after cancellation.
# Each application operation owns its transaction.
#
# Waiting-list integration and concurrent application workers
# are left for extensions and Part 6.


# =============================================================================
# 41. PROJECT — AUTOMATED TESTS
# =============================================================================
#
# Place the following test module next to office.py.
#
# office.py
# test_office.py
#
# =============================================================================
# FILE 2 — test_office.py
# =============================================================================

import io
import tempfile
import unittest

from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
from unittest.mock import patch

import office


class OfficeTests(unittest.TestCase):
    def setUp(self):
        folder = self.enterContext(
            tempfile.TemporaryDirectory()
        )

        self.path = Path(folder) / "test.db"

    # -------------------------------------------------------------------------
    # 41.1 Price boundaries
    # -------------------------------------------------------------------------

    def test_price_boundary(self):
        cases = [
            (1, 750),
            (3, 2250),
            (4, 2800),
            (8, 5800),
        ]

        for quantity, cents in cases:
            with self.subTest(quantity=quantity):
                tickets = [
                    (seat, "child")
                    for seat in office.LAYOUT[:quantity]
                ]

                self.assertEqual(
                    office.quote(tickets),
                    cents,
                )

    # -------------------------------------------------------------------------
    # 41.2 Invalid orders
    # -------------------------------------------------------------------------

    def test_reject_bad_input(self):
        with office.database(self.path) as db:
            cases = [
                [],
                ["A0:adult"],
                ["A9:child"],
                ["A1"],
                ["A1:free"],
                ["a01:child", "A1:adult"],
            ]

            for row in cases:
                with (
                    self.subTest(row=row),
                    self.assertRaises(office.BookingError),
                ):
                    office.sell(db, "Ada", row)

            self.assertEqual(
                office.available(db),
                list(office.LAYOUT),
            )

    # -------------------------------------------------------------------------
    # 41.3 Transaction rollback and persistence
    # -------------------------------------------------------------------------

    def test_rollback(self):
        with office.database(self.path) as db:
            office.sell(db, "Ada", ["A2:adult"])

            with self.assertRaisesRegex(
                office.BookingError,
                "A2 is occupied",
            ):
                office.sell(
                    db,
                    "Bo",
                    ["A1:child", "A2:child"],
                )

        # Reopen the database to verify persisted state.

        with office.database(self.path) as db:
            self.assertIn("A1", office.available(db))

            self.assertNotIn("A2", office.available(db))

            row = db.execute(
                "SELECT COUNT(*) FROM sales"
            ).fetchone()

            self.assertEqual(row, (1,))

    # -------------------------------------------------------------------------
    # 41.4 Refunds and historical pricing
    # -------------------------------------------------------------------------

    def test_refund(self):
        with office.database(self.path) as db:
            number, price = office.sell(
                db,
                "O'Neil",
                ["a01:child", "A2:adult"],
            )

            self.assertEqual(price, 2000)

        with office.database(self.path) as db:
            with patch.dict(office.PRICES, child=900):
                self.assertEqual(
                    office.cancel(db, number),
                    2000,
                )

            self.assertIn("A2", office.available(db))

            new_number, _ = office.sell(
                db,
                "Bo",
                ["A1:adult"],
            )

            self.assertNotEqual(new_number, number)

            with self.assertRaises(office.BookingError):
                office.cancel(db, number)

            self.assertNotIn("A1", office.available(db))

    # -------------------------------------------------------------------------
    # 41.5 Command-line behavior
    # -------------------------------------------------------------------------

    def test_cli(self):
        output = io.StringIO()

        errors = io.StringIO()

        args = [
            "--db",
            str(self.path),
            "sell",
            "Ada",
            "A1:adult",
        ]

        with (
            redirect_stdout(output),
            redirect_stderr(errors),
        ):
            self.assertEqual(office.main(args), 0)

            self.assertEqual(office.main(args), 1)

        self.assertEqual(
            output.getvalue(),
            "sale 1 charged $12.50\n",
        )

        self.assertIn(
            "A1 is occupied",
            errors.getvalue(),
        )


# =============================================================================
# END OF test_office.py
# =============================================================================

# Terminal:
#
# python -m unittest -v
#
# test_cli ......................... ok
# test_price_boundary .............. ok
# test_refund ...................... ok
# test_reject_bad_input ............ ok
# test_rollback .................... ok
#
# Ran 5 tests
#
# OK


# =============================================================================
# 42. MASTERY EXERCISES
# =============================================================================
#
# Predict the results before running the examples.
# Then implement the exercises without referring to the lesson.
#
# =============================================================================
# LEVEL 1 — PREDICT THE OUTPUT
# =============================================================================

# -----------------------------------------------------------------------------
# Exercise 1
# -----------------------------------------------------------------------------

try:
    print("A")
    int("bad")
    print("B")
except ValueError:
    print("C")
else:
    print("D")
finally:
    print("E")


# -----------------------------------------------------------------------------
# Exercise 2
# -----------------------------------------------------------------------------

def example():
    try:
        return 42
    finally:
        print("Cleanup")


print(example())


# -----------------------------------------------------------------------------
# Exercise 3
# -----------------------------------------------------------------------------

try:
    1 / 0
except ArithmeticError:
    print("A")
except ZeroDivisionError:
    print("B")


# -----------------------------------------------------------------------------
# Exercise 4
# -----------------------------------------------------------------------------

def example():
    items = []

    try:
        return items
    finally:
        items.append(42)


print(example())


# -----------------------------------------------------------------------------
# Exercise 5
# -----------------------------------------------------------------------------

try:
    int("abc")
except ValueError as error:
    print(type(error).__name__)

# What happens here?
#
# print(error)


# -----------------------------------------------------------------------------
# Exercise 6
# -----------------------------------------------------------------------------

with StringIO("A\n\nB") as file:
    print(repr(file.readline()))
    print(repr(file.readline()))
    print(repr(file.readline()))
    print(repr(file.readline()))


# -----------------------------------------------------------------------------
# Exercise 7
# -----------------------------------------------------------------------------

stream = BytesIO(b"ABCDE")

stream.seek(2)

stream.write(b"XY")

print(stream.getvalue())


# -----------------------------------------------------------------------------
# Exercise 8
# -----------------------------------------------------------------------------

stream = BytesIO(b"abcdef")

buffer = bytearray(4)

stream.readinto(buffer)

count = stream.readinto(buffer)

print(buffer)
print(count)
print(buffer[:count])


# -----------------------------------------------------------------------------
# Exercise 9
# -----------------------------------------------------------------------------

data = {
    1: (2, 3),
    "paid": True,
}

print(json.loads(json.dumps(data)))


# -----------------------------------------------------------------------------
# Exercise 10
# -----------------------------------------------------------------------------

print(json.loads('{"x": 1, "x": 2}'))


# -----------------------------------------------------------------------------
# Exercise 11
# -----------------------------------------------------------------------------

print(re.findall(r"(\d+)", "A12 B34"))

print(re.findall(r"([A-Z])(\d+)", "A12 B34"))

print(re.findall(r"(?:[A-Z])\d+", "A12 B34"))


# -----------------------------------------------------------------------------
# Exercise 12
# -----------------------------------------------------------------------------

print(re.search(r"a|ab", "ab").group())

print(re.search(r"ab|a", "ab").group())


# -----------------------------------------------------------------------------
# Exercise 13
# -----------------------------------------------------------------------------

print(re.findall(r"ana", "banana"))

print(re.findall(r"(?=(ana))", "banana"))


# -----------------------------------------------------------------------------
# Exercise 14
# -----------------------------------------------------------------------------

print(Decimal("0.1") + Decimal("0.2"))

print(Decimal(0.1) == Decimal("0.1"))

print(Fraction(1, 3) * 3)


# -----------------------------------------------------------------------------
# Exercise 15
# -----------------------------------------------------------------------------

duration = timedelta(seconds=-1)

print(duration.days)

print(duration.seconds)

print(duration.total_seconds())


# -----------------------------------------------------------------------------
# Exercise 16
# -----------------------------------------------------------------------------

with suppress(ValueError):
    print("A")

    int("wrong")

    print("B")

print("C")


# -----------------------------------------------------------------------------
# Exercise 17
# -----------------------------------------------------------------------------

try:
    raise ExceptionGroup(
        "Errors",
        [
            ValueError(),
            ValueError(),
            KeyError(),
        ],
    )
except* ValueError as group:
    print(len(group.exceptions))
except* LookupError as group:
    print(len(group.exceptions))


# -----------------------------------------------------------------------------
# Exercise 18
# -----------------------------------------------------------------------------

path = PurePosixPath("/data/archive.tar.gz")

print(path.stem)

print(path.suffix)

print(path.suffixes)

print(path.with_suffix(".zip"))


# -----------------------------------------------------------------------------
# Exercise 19
# -----------------------------------------------------------------------------

a = [1]

data = [a, a]

restored = pickle.loads(pickle.dumps(data))

print(restored[0] is restored[1])

print(restored[0] is a)


# -----------------------------------------------------------------------------
# Exercise 20
# -----------------------------------------------------------------------------

namespace = {}

exec("x = 3\ny = x * 4", namespace)

print(namespace["y"])

print(eval("x + y", namespace))


# =============================================================================
# LEVEL 2 — FIND AND REPAIR THE BUG
# =============================================================================

# -----------------------------------------------------------------------------
# Exercise 21 — Exception ordering
# -----------------------------------------------------------------------------

def broken_parse(text):
    try:
        return int(text)
    except Exception:
        return "General failure"
    except ValueError:
        return "Invalid integer"


# Make the ValueError handler reachable.


# -----------------------------------------------------------------------------
# Exercise 22 — Incorrect exception syntax
# -----------------------------------------------------------------------------

def broken_parse(text):
    try:
        return int(text)
    except ValueError or TypeError:
        return None


# Handle both invalid strings and None.


# -----------------------------------------------------------------------------
# Exercise 23 — Missing cleanup
# -----------------------------------------------------------------------------

def broken_read(path):
    file = open(path, encoding="utf-8")

    return file.read()

    file.close()


# Guarantee closure on success and failure.


# -----------------------------------------------------------------------------
# Exercise 24 — Incorrect file mode
# -----------------------------------------------------------------------------

def broken_append(path, message):
    with open(path, "w", encoding="utf-8") as file:
        file.write(message)


# Preserve previous log messages.


# -----------------------------------------------------------------------------
# Exercise 25 — Incorrect CSV parsing
# -----------------------------------------------------------------------------

def broken_csv(line):
    return line.split(",")


# broken_csv('Ada,"London, UK",30')


# -----------------------------------------------------------------------------
# Exercise 26 — Incorrect financial arithmetic
# -----------------------------------------------------------------------------

def broken_total():
    return 0.1 + 0.2 == 0.3


# Produce an exact decimal result.


# -----------------------------------------------------------------------------
# Exercise 27 — Incomplete seat validation
# -----------------------------------------------------------------------------

def broken_seat(text):
    return bool(re.match(r"[A-Z]\d+", text))


# broken_seat("A1invalid")          # Currently True
# broken_seat("A0")                 # Currently True
# broken_seat("A１２")              # Currently True


# -----------------------------------------------------------------------------
# Exercise 28 — Incorrect duration calculation
# -----------------------------------------------------------------------------

def broken_duration(start, end):
    return (end - start).seconds


# Support durations longer than one day and negative durations.


# -----------------------------------------------------------------------------
# Exercise 29 — Dangerous database binding
# -----------------------------------------------------------------------------

# def broken_find(db, name):
#     return db.execute(
#         f"SELECT * FROM customers WHERE name = '{name}'"
#     ).fetchall()


# Support arbitrary customer names using parameter binding.


# -----------------------------------------------------------------------------
# Exercise 30 — Partial transaction
# -----------------------------------------------------------------------------

# def broken_transfer(db):
#     with db:
#         db.execute("UPDATE accounts SET balance = balance - 10 WHERE id = 1")
#
#         try:
#             db.execute("UPDATE accounts SET balance = balance + 10 WHERE id = 2")
#         except sqlite3.Error:
#             print("Failed")


# Ensure a failed second update rolls back the first.
# Also detect missing account IDs.


# =============================================================================
# LEVEL 3 — IMPLEMENT FUNCTIONS
# =============================================================================

# -----------------------------------------------------------------------------
# Exercise 31 — Strict integer parser
# -----------------------------------------------------------------------------

def parse_integer(text, *, minimum=None, maximum=None):
    ...


# parse_integer("42")                               => 42

# parse_integer(" 42 ")                             => 42

# parse_integer("-10", minimum=-20)                 => -10

# parse_integer("1_000")                            => ValueError

# parse_integer("１２")                             => ValueError

# parse_integer("12.5")                             => ValueError

# parse_integer(None)                               => TypeError

# parse_integer("9", minimum=1, maximum=8)           => ValueError


# -----------------------------------------------------------------------------
# Exercise 32 — Robust text reader
# -----------------------------------------------------------------------------

def read_nonempty_lines(path):
    ...


# Input:
#
# Hello
#
#    Python
# World
#
# Expected:
#
# ["Hello", "Python", "World"]


# -----------------------------------------------------------------------------
# Exercise 33 — File statistics
# -----------------------------------------------------------------------------

def file_statistics(path):
    ...


# Input file:
#
# Hello world
# Python is fun
#
# Expected keys:
#
# {
#     "lines": ...,
#     "words": ...,
#     "characters": ...,
#     "bytes": ...,
#     "longest_line": ...,
# }


# Support files larger than available memory.


# -----------------------------------------------------------------------------
# Exercise 34 — Binary file comparison
# -----------------------------------------------------------------------------

def files_equal(first, second, *, chunk_size=8192):
    ...


# Compare files incrementally.

# Handle:
#
# Empty files
# Identical files
# Different lengths
# One differing byte
# Invalid chunk sizes


# -----------------------------------------------------------------------------
# Exercise 35 — CSV importer
# -----------------------------------------------------------------------------

def import_customers(path):
    ...


# Required columns:
#
# name,age,email
#
# Reject empty names.
# Reject negative ages.
# Reject missing and extra columns.
# Report source line numbers.
# Collect independent errors into an ExceptionGroup.


# -----------------------------------------------------------------------------
# Exercise 36 — Strict JSON configuration
# -----------------------------------------------------------------------------

def load_settings(path):
    ...


# Required JSON structure:
#
# {
#     "port": 8000,
#     "debug": false,
#     "allowed_rows": ["A", "B"]
# }
#
# Reject duplicate keys.
# Reject nonfinite numbers.
# Validate all field types.
# Reject bool as a port.
# Require unique uppercase row letters.


# -----------------------------------------------------------------------------
# Exercise 37 — Atomic configuration update
# -----------------------------------------------------------------------------

def update_settings(path, changes):
    ...


# Load the current settings.
# Validate changes.
# Write the replacement safely.
# Preserve the previous file if serialization fails.


# -----------------------------------------------------------------------------
# Exercise 38 — A custom context manager
# -----------------------------------------------------------------------------

class TemporarySetting:
    def __init__(self, mapping, key, value):
        ...

    def __enter__(self):
        ...

    def __exit__(self, exc_type, exc_value, tb):
        ...


settings = {"mode": "production"}

# with TemporarySetting(settings, "mode", "test"):
#     settings["mode"]              # => "test"
#
# settings["mode"]                  # => "production"


# Also support keys that did not originally exist.
# Restore the original state even if an exception occurs.


# -----------------------------------------------------------------------------
# Exercise 39 — Retry decorator
# -----------------------------------------------------------------------------

def retry(*, attempts, exceptions):
    ...


# @retry(attempts=3, exceptions=(TimeoutError,))
# def load_data():
#     ...


# Retry only the specified exception types.
# Preserve function metadata.
# Re-raise the final failure.
# Reject invalid attempt counts.
# Test using Mock.side_effect.
# Apply retries only to operations safe to repeat.


# -----------------------------------------------------------------------------
# Exercise 40 — Log parser
# -----------------------------------------------------------------------------

def parse_log_line(line):
    ...


# Input:
#
# "2025-06-15 19:30:00 ERROR booking A1 occupied"
#
# Expected:
#
# {
#     "timestamp": datetime(2025, 6, 15, 19, 30),
#     "level": "ERROR",
#     "message": "booking A1 occupied",
# }


# -----------------------------------------------------------------------------
# Exercise 41 — Currency parser
# -----------------------------------------------------------------------------

def parse_price(text):
    ...


# parse_price("$12.50")             => 1250

# parse_price("12")                 => 1200

# parse_price("7.5")                => 750

# parse_price("0.01")               => 1

# parse_price("-1")                 => ValueError

# parse_price("1.234")              => ValueError

# parse_price("Infinity")           => ValueError


# -----------------------------------------------------------------------------
# Exercise 42 — Date range generator
# -----------------------------------------------------------------------------

def date_range(start, stop, *, step=1):
    ...


# list(date_range(date(2024, 2, 28), date(2024, 3, 2)))
#
# => [
#     date(2024, 2, 28),
#     date(2024, 2, 29),
#     date(2024, 3, 1),
# ]


# Support negative steps and reject zero.


# -----------------------------------------------------------------------------
# Exercise 43 — Time-zone conversion
# -----------------------------------------------------------------------------

def convert_event(timestamp, source_zone, destination_zone):
    ...


# Convert between IANA time zones.
# Detect nonexistent local times.
# Require explicit selection for ambiguous local times.


# -----------------------------------------------------------------------------
# Exercise 44 — Directory inventory
# -----------------------------------------------------------------------------

def inventory(directory):
    ...


# Expected:
#
# {
#     ".txt": {"count": 10, "bytes": 1200},
#     ".csv": {"count": 3, "bytes": 840},
#     ".json": {"count": 2, "bytes": 350},
# }


# Recurse into subdirectories.
# Define symbolic-link behavior.
# Handle inaccessible entries deliberately.


# -----------------------------------------------------------------------------
# Exercise 45 — Streaming JSON Lines
# -----------------------------------------------------------------------------

def read_json_lines(path):
    ...


# Yield records individually.
# Skip empty lines.
# Attach the file path and line number to malformed-record errors.
# Avoid loading the entire file.


# =============================================================================
# LEVEL 4 — DATABASE EXERCISES
# =============================================================================

# -----------------------------------------------------------------------------
# Exercise 46 — Customer repository
# -----------------------------------------------------------------------------

class CustomerRepository:
    def __init__(self, connection):
        ...

    def create(self, name, email):
        ...

    def get(self, customer_id):
        ...

    def find_by_email(self, email):
        ...

    def update(self, customer_id, *, name, email):
        ...

    def delete(self, customer_id):
        ...

    def all(self):
        ...


# Use:
#
# INTEGER PRIMARY KEY
# UNIQUE email
# Parameterized queries
# Transactions
# Custom exceptions
# Isolated temporary-database tests


# -----------------------------------------------------------------------------
# Exercise 47 — Sales reports
# -----------------------------------------------------------------------------

def sales_report(db):
    ...


# Calculate:
#
# Total historical sales
# Active sales
# Cancelled sales
# Active tickets
# Available seats
# Historical charged cents
# Refunded cents
# Net revenue


# A sale can contain multiple tickets.
# Avoid counting its total once for every joined ticket.


# -----------------------------------------------------------------------------
# Exercise 48 — Export to CSV
# -----------------------------------------------------------------------------

def export_sales(db, path):
    ...


# Required columns:
#
# sale_id,customer,seat,kind,total_cents,status
#
# Export in stable order.
# Include cancelled sales.
# Define how sale-level totals appear across multiple ticket rows.


# -----------------------------------------------------------------------------
# Exercise 49 — Database migration
# -----------------------------------------------------------------------------

def migrate(db):
    ...


# Add:
#
# created_at
# cancelled_at
# schema_version
#
# Preserve the existing data.
# Make migration safe to run more than once.


# -----------------------------------------------------------------------------
# Exercise 50 — Command-line extensions
# -----------------------------------------------------------------------------

# Implement:
#
# python office.py history
# python office.py show 12
# python office.py report
# python office.py export sales.csv
# python office.py backup backup.sqlite3
#
# Test successful and unsuccessful commands.


# =============================================================================
# LEVEL 5 — INDEPENDENT PROJECT
# =============================================================================
#
# BUILD A PERSISTENT LIBRARY MANAGEMENT SYSTEM
#
# =============================================================================

# -----------------------------------------------------------------------------
# 51.1 Domain objects
# -----------------------------------------------------------------------------

from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    isbn: str
    title: str
    author: str


@dataclass(frozen=True)
class Member:
    number: int
    name: str
    email: str


@dataclass(frozen=True)
class Loan:
    number: int
    isbn: str
    member_number: int
    borrowed_at: datetime
    due_at: datetime


# -----------------------------------------------------------------------------
# 51.2 Required exceptions
# -----------------------------------------------------------------------------

class LibraryError(Exception):
    pass


class UnknownBookError(LibraryError):
    pass


class UnknownMemberError(LibraryError):
    pass


class BookUnavailableError(LibraryError):
    pass


class InvalidLoanError(LibraryError):
    pass


# -----------------------------------------------------------------------------
# 51.3 Required application interface
# -----------------------------------------------------------------------------

class Library:
    def __init__(self, database_path):
        ...

    def add_book(self, book):
        ...

    def add_member(self, member):
        ...

    def borrow(self, isbn, member_number):
        ...

    def return_book(self, loan_number):
        ...

    def renew(self, loan_number):
        ...

    def available_books(self):
        ...

    def active_loans(self):
        ...

    def overdue_loans(self, now):
        ...

    def export_inventory(self, path):
        ...

    def import_inventory(self, path):
        ...

    def backup(self, path):
        ...


# -----------------------------------------------------------------------------
# 51.4 Storage model
# -----------------------------------------------------------------------------

# books
#     isbn                 PRIMARY KEY
#     title
#     author
#
# members
#     number               PRIMARY KEY
#     name
#     email                UNIQUE
#
# loans
#     number               PRIMARY KEY
#     isbn                 FOREIGN KEY
#     member_number        FOREIGN KEY
#     borrowed_at
#     due_at
#     returned_at
#
# For this project, each ISBN represents one lendable copy.


# -----------------------------------------------------------------------------
# 51.5 Business rules
# -----------------------------------------------------------------------------

# A member may borrow at most five books.
# A loan normally lasts fourteen days.
# A returned book becomes available immediately.
# A book cannot have two active loans.
# A returned loan cannot be returned again.
# Historical loan records must remain available.
# Store timestamps in UTC.
# Use integer cents for any fines.


# -----------------------------------------------------------------------------
# 51.6 Command-line interface
# -----------------------------------------------------------------------------

# python library.py add-book ...
#
# python library.py add-member ...
#
# python library.py borrow ...
#
# python library.py return ...
#
# python library.py renew ...
#
# python library.py available
#
# python library.py overdue
#
# python library.py export inventory.csv
#
# python library.py import inventory.csv
#
# python library.py backup library-backup.db


# -----------------------------------------------------------------------------
# 51.7 Required tests
# -----------------------------------------------------------------------------

# 01. Add a valid book.
# 02. Reject a duplicate ISBN.
# 03. Reject an invalid email.
# 04. Reject a duplicate member email.
# 05. Borrow a valid book.
# 06. Reject an unknown book.
# 07. Reject an unknown member.
# 08. Reject an already borrowed book.
# 09. Reject a sixth active loan.
# 10. Return a book.
# 11. Reject a duplicate return.
# 12. Borrow a returned book.
# 13. Preserve previous loan history.
# 14. Identify overdue loans.
# 15. Handle leap-year due dates.
# 16. Export valid CSV.
# 17. Import valid CSV.
# 18. Roll back an invalid import.
# 19. Reopen a persistent database.
# 20. Verify a database backup.
# 21. Verify CLI output.
# 22. Verify CLI exit statuses.
# 23. Verify cleanup after failure.
# 24. Verify stored UTC timestamps.
# 25. Verify failed transactions leave no partial state.


# =============================================================================
# LEVEL 6 — ADVANCED CHALLENGES
# =============================================================================

# -----------------------------------------------------------------------------
# Challenge A — Transaction decorator
# -----------------------------------------------------------------------------

# Implement a reusable transaction decorator.
#
# Support nested operations using SQLite SAVEPOINT.
# Roll back the inner operation independently.
# Preserve exception chaining.
# Preserve wrapped function metadata.


# -----------------------------------------------------------------------------
# Challenge B — Versioned JSON persistence
# -----------------------------------------------------------------------------

# Design a JSON format with schema versions.
#
# Version 1:
#
# {"name": "Ada", "seat": "A1"}
#
# Version 2:
#
# {
#     "customer": {"name": "Ada"},
#     "tickets": [{"seat": "A1", "kind": "adult"}]
# }
#
# Automatically migrate old records.
# Reject unsupported future versions.
# Preserve the original file on migration failure.


# -----------------------------------------------------------------------------
# Challenge C — An extensible validation framework
# -----------------------------------------------------------------------------

# Implement validators as callable objects.

class Validator:
    def __call__(self, value):
        ...


class IntegerRange(Validator):
    ...


class RegexMatch(Validator):
    ...


class RequiredString(Validator):
    ...


class OneOf(Validator):
    ...


# Example desired API:
#
# schema = {
#     "name": RequiredString(),
#     "age": IntegerRange(0, 120),
#     "seat": RegexMatch(r"[A-Z][1-9][0-9]*"),
#     "kind": OneOf("adult", "child"),
# }
#
# validate(record, schema)
#
# Return validated data or raise an ExceptionGroup.


# -----------------------------------------------------------------------------
# Challenge D — A testable API client
# -----------------------------------------------------------------------------

# Build a JSON API client with:
#
# Configurable base URL
# Request timeouts
# Bounded response sizes
# Strict response validation
# Custom application exceptions
# Explicit HTTP error handling
# Injectable transport
# Mock-based tests
# Logging
# Retries for safe transient failures


# -----------------------------------------------------------------------------
# Challenge E — Event history and replay
# -----------------------------------------------------------------------------

# Record observatory events in an SQLite events table.
#
# BOOKED
# CANCELLED
# WAITLISTED
# PROMOTED
#
# Rebuild current seat availability by replaying the events.
# Compare replayed state against the ordinary database tables.
# Detect invalid event sequences.


# =============================================================================
# 43. MASTERY CHECKLIST
# =============================================================================

# You should now be able to explain and implement the following.

# -----------------------------------------------------------------------------
# Exceptions
# -----------------------------------------------------------------------------

# [ ] Distinguish syntax, runtime and logical errors.
# [ ] Explain exception propagation.
# [ ] Order exception handlers correctly.
# [ ] Use try, except, else and finally.
# [ ] Predict control flow involving return, break and continue.
# [ ] Explain the complete public built-in exception hierarchy.
# [ ] Inspect exception attributes and tracebacks.
# [ ] Design custom exception hierarchies.
# [ ] Use raise, bare raise and raise from.
# [ ] Explain __cause__, __context__ and __suppress_context__.
# [ ] Add diagnostic notes.
# [ ] Handle ExceptionGroup and except*.
# [ ] Distinguish warnings from exceptions.
# [ ] Explain why assert cannot enforce required validation.

# -----------------------------------------------------------------------------
# Context managers
# -----------------------------------------------------------------------------

# [ ] Implement __enter__ and __exit__.
# [ ] Explain exception suppression.
# [ ] Predict nested cleanup order.
# [ ] Implement generator-based context managers.
# [ ] Use ExitStack for dynamic resources.
# [ ] Manage caller-owned resources correctly.

# -----------------------------------------------------------------------------
# Files and directories
# -----------------------------------------------------------------------------

# [ ] Explain every open() mode.
# [ ] Distinguish text from binary I/O.
# [ ] Explain encoding and decoding.
# [ ] Handle Unicode failures.
# [ ] Explain newline translation.
# [ ] Read files incrementally.
# [ ] Use seek, tell and truncate correctly.
# [ ] Reuse byte buffers safely.
# [ ] Explain buffering, flush and fsync.
# [ ] Work with StringIO and BytesIO.
# [ ] Traverse filesystem trees.
# [ ] Copy, rename, move and remove files.
# [ ] Work with temporary files.
# [ ] Implement atomic file replacement.

# -----------------------------------------------------------------------------
# Data formats
# -----------------------------------------------------------------------------

# [ ] Serialize and deserialize JSON.
# [ ] Validate external JSON data.
# [ ] Detect duplicate JSON keys.
# [ ] Process JSON Lines.
# [ ] Read and write quoted CSV.
# [ ] Handle multiline CSV records.
# [ ] Explain pickle's security implications.
# [ ] Customize object serialization.
# [ ] Explain shared references during serialization.

# -----------------------------------------------------------------------------
# Regular expressions
# -----------------------------------------------------------------------------

# [ ] Distinguish search, match and fullmatch.
# [ ] Use character classes and quantifiers.
# [ ] Explain greedy, lazy and possessive matching.
# [ ] Use capturing and named groups.
# [ ] Use lookahead and lookbehind.
# [ ] Write substitutions and callable replacements.
# [ ] Understand flags and Unicode matching.
# [ ] Recognize problematic backtracking.

# -----------------------------------------------------------------------------
# Mathematics and time
# -----------------------------------------------------------------------------

# [ ] Use mathematical functions appropriately.
# [ ] Explain floating-point approximation.
# [ ] Select between float, Decimal, Fraction and integer units.
# [ ] Implement explicit decimal rounding.
# [ ] Calculate descriptive statistics.
# [ ] Generate reproducible random experiments.
# [ ] Choose security-appropriate randomness.
# [ ] Parse and format timestamps.
# [ ] Perform date and duration arithmetic.
# [ ] Distinguish naive and aware datetimes.
# [ ] Handle daylight-saving transitions.
# [ ] Measure elapsed time using the appropriate clock.

# -----------------------------------------------------------------------------
# External systems
# -----------------------------------------------------------------------------

# [ ] Read and validate environment variables.
# [ ] Build command-line interfaces.
# [ ] Implement subcommands and exit statuses.
# [ ] Run subprocesses with explicit arguments.
# [ ] Capture output and handle timeouts.
# [ ] Construct SQLite schemas.
# [ ] Write parameterized SQL.
# [ ] Use transactions and foreign keys.
# [ ] Design indexes and uniqueness constraints.
# [ ] Persist historical application state.
# [ ] Parse URLs and query parameters.
# [ ] Send and validate HTTP requests.

# -----------------------------------------------------------------------------
# Debugging and testing
# -----------------------------------------------------------------------------

# [ ] Explain compile, eval and exec.
# [ ] Identify risks of dynamic execution.
# [ ] Inspect abstract syntax trees.
# [ ] Use breakpoint and pdb.
# [ ] Configure structured diagnostic logging.
# [ ] Write unit and integration tests.
# [ ] Design boundary and failure tests.
# [ ] Create isolated test fixtures.
# [ ] Use Mock, patch and dependency injection.
# [ ] Verify rollback and resource cleanup.
# [ ] Test an application across separate executions.


# =============================================================================
# BUILT-IN FUNCTIONS — COURSE PROGRESS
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


# PART 4 — 11 built-ins
#
# classmethod   delattr       getattr       hasattr
# issubclass    object        property      setattr
# staticmethod  super         vars


# PART 5 — 5 built-ins
#
# breakpoint    compile       eval          exec
# open


# PART 6 — 2 remaining built-ins
#
# aiter         anext


# TOTAL COVERED     69 / 71
# REMAINING          2 / 71


# =============================================================================
# CLEANUP FOR THE INDEPENDENT FILE EXAMPLES
# =============================================================================

# When finished with the temporary workspace created in Section 12:

# workspace.cleanup()


# =============================================================================
# NEXT — PART 6 OF 6
# ADVANCED PYTHON, PERFORMANCE AND PROFESSIONAL DEVELOPMENT
# =============================================================================
#
# 01. Synchronous and asynchronous execution
# 02. Coroutines, async and await
# 03. The asynchronous data model
# 04. aiter and anext
# 05. Asynchronous generators and context managers
# 06. asyncio, event loops, tasks and futures
# 07. Task groups, cancellation and timeouts
# 08. Threads and synchronization
# 09. Locks, conditions, semaphores and queues
# 10. Race conditions and deadlocks
# 11. Multiprocessing
# 12. concurrent.futures
# 13. The GIL and free-threaded Python
# 14. Memory management and reference counting
# 15. Garbage collection and weak references
# 16. Memory measurement and tracemalloc
# 17. Bytecode and interpreter internals
# 18. Benchmarking, timeit and profiling
# 19. Performance optimization and caching
# 20. Virtual environments and dependency management
# 21. Python packages and pyproject.toml
# 22. Static analysis, formatting and development tools
# 23. Documentation, distribution and deployment
# 24. Professional application architecture
# 25. Final observatory application with concurrent bookings
# 26. Complete built-in functions and data structures review
# 27. Comprehensive Python mastery examination
# 28. Independent final capstone project
#
# =============================================================================
# END OF PART 5 OF 6
# =============================================================================
```