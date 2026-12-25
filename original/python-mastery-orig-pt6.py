# =============================================================================
# PYTHON IN SIX PARTS
# PART 6 OF 6 — ADVANCED PYTHON, CONCURRENCY AND PROFESSIONAL DEVELOPMENT
# =============================================================================
#
# Target version — Python 3.14
#
# Read the examples individually, from top to bottom.
# => indicates a result.
# Error examples are intentional.
# Concurrent execution order can vary.
# Performance measurements depend on the machine and interpreter.
# CPython-specific behavior is identified where relevant.
#
# This final part covers the remaining two built-in functions, advanced
# language protocols, concurrency, performance and professional development.
#
# No six lessons can cover every library or guarantee mastery.
# The final examination and independent project will help you assess it.
#
# =============================================================================
# CONTENTS
# =============================================================================
#
# 01. Concurrency, parallelism and execution models
# 02. Coroutines, async and await
# 03. The awaitable protocol and __await__
# 04. Asynchronous iteration, aiter and anext
# 05. Asynchronous generators
# 06. Asynchronous context managers
# 07. Event loops
# 08. Tasks and futures
# 09. Running multiple asynchronous operations
# 10. Cancellation, timeouts and shielding
# 11. Asynchronous synchronization and queues
# 12. Context variables and blocking operations
#
# 13. Threads
# 14. Race conditions and locks
# 15. Events, conditions, barriers and semaphores
# 16. Thread-safe queues
# 17. Deadlocks and concurrency hazards
# 18. concurrent.futures
# 19. Multiprocessing
# 20. The GIL, free-threaded Python and multiple interpreters
#
# 21. Memory management and reference counting
# 22. Garbage collection
# 23. Weak references
# 24. Python internals and bytecode
# 25. Measuring execution time
# 26. Profiling CPU and memory usage
# 27. Optimization, algorithms and caching
#
# 28. Virtual environments and dependencies
# 29. Packages and pyproject.toml
# 30. Type checking, formatting and linting
# 31. Documentation, automation and deployment
# 32. Professional application architecture
#
# 33. Final observatory project
# 34. Testing concurrent applications
#
# 35. All 71 documented built-in functions
# 36. Built-in primitive and container methods reference
# 37. Python's special methods reference
#
# 38. Comprehensive Python mastery examination
# 39. Examination answer key
# 40. Independent final capstone
# 41. Final mastery checklist
#
# =============================================================================
# 1. CONCURRENCY, PARALLELISM AND EXECUTION MODELS
# =============================================================================

# -----------------------------------------------------------------------------
# 1.1 Synchronous execution
# -----------------------------------------------------------------------------

def first():
    print("First")


def second():
    print("Second")


first()
second()

# First
# Second


# Each call finishes before the next one begins.


# -----------------------------------------------------------------------------
# 1.2 Blocking operations
# -----------------------------------------------------------------------------

import time


def download(name):
    print("Starting", name)

    time.sleep(1)

    print("Finished", name)


# download("A")
# download("B")
# download("C")

# Approximately three seconds of waiting.


# -----------------------------------------------------------------------------
# 1.3 Concurrency
# -----------------------------------------------------------------------------

# Several operations make progress over overlapping periods.

# Time ---->
#
# A:  [start]........waiting........[finish]
# B:         [start]........waiting........[finish]
# C:                [start]........waiting........[finish]


# -----------------------------------------------------------------------------
# 1.4 Parallelism
# -----------------------------------------------------------------------------

# Multiple operations execute simultaneously.

# CPU 1: [---------- task A ----------]
# CPU 2: [---------- task B ----------]
# CPU 3: [---------- task C ----------]


# -----------------------------------------------------------------------------
# 1.5 CPU-bound versus I/O-bound work
# -----------------------------------------------------------------------------

def cpu_work(n):
    return sum(i * i for i in range(n))


def io_work():
    time.sleep(1)


# CPU-bound:
#
# Numerical computation
# Image processing
# Large simulations
# Expensive Python loops
#
# I/O-bound:
#
# HTTP requests
# Database calls
# Filesystem operations
# Waiting for network connections


# -----------------------------------------------------------------------------
# 1.6 Choosing an execution model
# -----------------------------------------------------------------------------

# Model                       Common applications
#
# Ordinary functions          Sequential computation
# asyncio                     Many cooperative I/O operations
# Threads                     Blocking I/O and shared-memory work
# Processes                   Parallel CPU-intensive Python work
# Multiple interpreters       Isolated Python execution within a process
# Free-threaded CPython       Parallel threads when supported and appropriate
#
# Benchmark representative workloads before optimizing.


# =============================================================================
# 2. COROUTINES, ASYNC AND AWAIT
# =============================================================================

import asyncio
import inspect

# -----------------------------------------------------------------------------
# 2.1 Ordinary functions
# -----------------------------------------------------------------------------

def ordinary():
    return 42


ordinary()                          # => 42


# -----------------------------------------------------------------------------
# 2.2 Coroutine functions
# -----------------------------------------------------------------------------

async def asynchronous():
    return 42


inspect.iscoroutinefunction(asynchronous)
# => True


coroutine = asynchronous()

type(coroutine)
# => <class 'coroutine'>

inspect.iscoroutine(coroutine)        # => True

inspect.isawaitable(coroutine)       # => True


# Calling this function creates a coroutine object.
# Its body begins executing when driven by an event loop or another coroutine.

coroutine.close()


# Dropping an unawaited, unclosed coroutine can produce RuntimeWarning.


# -----------------------------------------------------------------------------
# 2.3 asyncio.run()
# -----------------------------------------------------------------------------

async def answer():
    return 42


asyncio.run(answer())               # => 42


# asyncio.run() manages an event loop and associated cleanup.


# -----------------------------------------------------------------------------
# 2.4 await
# -----------------------------------------------------------------------------

async def get_number():
    return 21


async def double_number():
    number = await get_number()

    return number * 2


asyncio.run(double_number())        # => 42


# -----------------------------------------------------------------------------
# 2.5 Returning versus awaiting a coroutine
# -----------------------------------------------------------------------------

async def inner():
    return 42


async def correct():
    return await inner()


async def nested():
    return inner()


asyncio.run(correct())              # => 42


async def demonstrate():
    result = await nested()

    inspect.iscoroutine(result)      # => True

    return await result


asyncio.run(demonstrate())          # => 42


# Returning a coroutine does not automatically await it.


# -----------------------------------------------------------------------------
# 2.6 Awaiting non-awaitable objects
# -----------------------------------------------------------------------------

async def broken():
    return await 42


# asyncio.run(broken())
# TypeError


async def also_broken():
    return await [1, 2, 3]


# asyncio.run(also_broken())
# TypeError


# -----------------------------------------------------------------------------
# 2.7 Where await is legal
# -----------------------------------------------------------------------------

async def valid():
    return await answer()


# def invalid():
#     return await answer()
#
# SyntaxError


# await answer()
#
# SyntaxError at the top level of an ordinary Python module.


# Some interactive environments support top-level await.

# In a notebook with a running event loop:
#
# result = await answer()


# asyncio.run() cannot be called inside an already-running event loop
# in the same thread.


# -----------------------------------------------------------------------------
# 2.8 Sleeping asynchronously
# -----------------------------------------------------------------------------

async def pause():
    print("Before")

    await asyncio.sleep(0.1)

    print("After")


asyncio.run(pause())

# Before
# After


# time.sleep() blocks the current thread.
# asyncio.sleep() suspends the current task.


# -----------------------------------------------------------------------------
# 2.9 Returning a value after sleeping
# -----------------------------------------------------------------------------

async def delayed_answer():
    return await asyncio.sleep(0.1, result=42)


asyncio.run(delayed_answer())       # => 42


# -----------------------------------------------------------------------------
# 2.10 Sequential async operations
# -----------------------------------------------------------------------------

async def work(name):
    print("Starting", name)

    await asyncio.sleep(0.1)

    print("Finished", name)

    return name


async def sequential():
    a = await work("A")

    b = await work("B")

    return a, b


asyncio.run(sequential())

# Starting A
# Finished A
# Starting B
# Finished B
# => ("A", "B")


# async functions remain sequential when awaited one after another.


# -----------------------------------------------------------------------------
# 2.11 Concurrent async operations
# -----------------------------------------------------------------------------

async def concurrent():
    results = await asyncio.gather(
        work("A"),
        work("B"),
    )

    return results


asyncio.run(concurrent())

# One possible output:
#
# Starting A
# Starting B
# Finished A
# Finished B
# => ["A", "B"]


# The waiting periods overlap.


# -----------------------------------------------------------------------------
# 2.12 Coroutine objects are single-use
# -----------------------------------------------------------------------------

async def demonstrate():
    coroutine = answer()

    first = await coroutine

    print(first)

    # second = await coroutine
    # RuntimeError: cannot reuse already awaited coroutine


asyncio.run(demonstrate())


# Create another coroutine for another execution.

async def twice():
    return await answer(), await answer()


asyncio.run(twice())                # => (42, 42)


# -----------------------------------------------------------------------------
# 2.13 await precedence
# -----------------------------------------------------------------------------

async def example():
    a = await answer() + 10

    b = (await answer()) * 2

    c = -await answer()

    return a, b, c


asyncio.run(example())              # => (52, 84, -42)


async def get_values():
    return [10, 20, 30]


async def first_value():
    return (await get_values())[0]


asyncio.run(first_value())          # => 10


# await get_values()[0]
#
# Attempts to index the coroutine object before awaiting it.


# -----------------------------------------------------------------------------
# 2.14 await does not always suspend
# -----------------------------------------------------------------------------

async def immediate():
    return 42


async def example():
    value = await immediate()

    return value


# immediate() can finish without yielding control to another task.


async def explicitly_yield():
    await asyncio.sleep(0)


# sleep(0) suspends the current task, allowing other tasks to run.


# =============================================================================
# 3. THE AWAITABLE PROTOCOL AND __AWAIT__
# =============================================================================

from collections.abc import Awaitable, Coroutine

# -----------------------------------------------------------------------------
# 3.1 Awaitable objects
# -----------------------------------------------------------------------------

async def get_value():
    return 10


coroutine = get_value()

isinstance(coroutine, Awaitable)     # => True

isinstance(coroutine, Coroutine)     # => True

inspect.isawaitable(coroutine)       # => True

coroutine.close()


# Common awaitable objects:
#
# Native coroutine objects
# asyncio.Task
# asyncio.Future
# Objects implementing __await__


# -----------------------------------------------------------------------------
# 3.2 A custom awaitable
# -----------------------------------------------------------------------------

class DelayedValue:
    def __init__(self, value, delay):
        self.value = value
        self.delay = delay

    def __await__(self):
        async def resolve():
            await asyncio.sleep(self.delay)

            return self.value

        return resolve().__await__()


async def main():
    result = await DelayedValue(42, 0.1)

    return result


asyncio.run(main())                 # => 42


# __await__ must return an iterator.


# -----------------------------------------------------------------------------
# 3.3 An immediately completed awaitable
# -----------------------------------------------------------------------------

class Ready:
    def __init__(self, value):
        self.value = value

    def __await__(self):
        if False:
            yield

        return self.value


# The unreachable yield makes __await__ a generator function.


async def main():
    return await Ready(100)


asyncio.run(main())                 # => 100


# Python 3.14+ accepts any awaitable in asyncio.run().

asyncio.run(Ready(42))              # => 42


# -----------------------------------------------------------------------------
# 3.4 Invalid __await__ implementations
# -----------------------------------------------------------------------------

class Broken:
    def __await__(self):
        return 42


# await Broken()
# TypeError because 42 is not an iterator.


class AlsoBroken:
    async def __await__(self):
        return 42


# __await__ should return an iterator directly.


# -----------------------------------------------------------------------------
# 3.5 Delegation using yield from
# -----------------------------------------------------------------------------

class Double:
    def __init__(self, value):
        self.value = value

    def __await__(self):
        result = yield from Ready(self.value).__await__()

        return result * 2


async def main():
    return await Double(21)


asyncio.run(main())                 # => 42


# yield from is legal inside this ordinary generator method.
# yield from is forbidden inside async def.


# -----------------------------------------------------------------------------
# 3.6 Inspecting coroutine state
# -----------------------------------------------------------------------------

async def operation():
    await asyncio.sleep(0)

    return 42


coroutine = operation()

inspect.getcoroutinestate(coroutine)
# => "CORO_CREATED"


coroutine.close()

inspect.getcoroutinestate(coroutine)
# => "CORO_CLOSED"


# Other possible states:
#
# CORO_RUNNING
# CORO_SUSPENDED


# =============================================================================
# 4. ASYNCHRONOUS ITERATION, AITER AND ANEXT
# =============================================================================

# -----------------------------------------------------------------------------
# 4.1 Synchronous iteration review
# -----------------------------------------------------------------------------

class Countdown:
    def __init__(self, number):
        self.number = number

    def __iter__(self):
        return self

    def __next__(self):
        if self.number <= 0:
            raise StopIteration

        current = self.number

        self.number -= 1

        return current


list(Countdown(3))                  # => [3, 2, 1]


# -----------------------------------------------------------------------------
# 4.2 Asynchronous iteration
# -----------------------------------------------------------------------------

class AsyncCountdown:
    def __init__(self, number):
        self.number = number

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.number <= 0:
            raise StopAsyncIteration

        current = self.number

        self.number -= 1

        await asyncio.sleep(0)

        return current


async def main():
    async for number in AsyncCountdown(3):
        print(number)


asyncio.run(main())

# 3
# 2
# 1


# -----------------------------------------------------------------------------
# 4.3 aiter()
# -----------------------------------------------------------------------------

async def main():
    countdown = AsyncCountdown(3)

    iterator = aiter(countdown)

    return iterator is countdown


asyncio.run(main())                 # => True


# aiter(obj) obtains an asynchronous iterator.
# It takes one positional argument.
# It has no callable-and-sentinel form.


# aiter([1, 2, 3])                  # TypeError

# aiter(iter([1, 2, 3]))            # TypeError


# -----------------------------------------------------------------------------
# 4.4 anext()
# -----------------------------------------------------------------------------

async def main():
    iterator = aiter(AsyncCountdown(3))

    print(await anext(iterator))

    print(await anext(iterator))

    print(await anext(iterator))

    print(await anext(iterator, "finished"))


asyncio.run(main())

# 3
# 2
# 1
# finished


# anext(iterator) returns an awaitable.

# Awaiting it produces the next item or raises StopAsyncIteration.


# -----------------------------------------------------------------------------
# 4.5 Explicit exhaustion handling
# -----------------------------------------------------------------------------

async def main():
    iterator = aiter(AsyncCountdown(2))

    while True:
        try:
            value = await anext(iterator)
        except StopAsyncIteration:
            break

        print(value)


asyncio.run(main())

# 2
# 1


# -----------------------------------------------------------------------------
# 4.6 Sentinel values
# -----------------------------------------------------------------------------

MISSING = object()


async def collect(iterable):
    iterator = aiter(iterable)

    values = []

    while True:
        item = await anext(iterator, MISSING)

        if item is MISSING:
            break

        values.append(item)

    return values


asyncio.run(collect(AsyncCountdown(4)))
# => [4, 3, 2, 1]


# A unique sentinel distinguishes exhaustion from a valid None value.


# -----------------------------------------------------------------------------
# 4.7 async for roughly translated
# -----------------------------------------------------------------------------

async def manual_loop(iterable):
    iterator = aiter(iterable)

    while True:
        try:
            item = await anext(iterator)
        except StopAsyncIteration:
            break

        print(item)


# -----------------------------------------------------------------------------
# 4.8 async for with else
# -----------------------------------------------------------------------------

async def search(target):
    async for number in AsyncCountdown(3):
        if number == target:
            print("Found")
            break
    else:
        print("Missing")


asyncio.run(search(2))              # Found

asyncio.run(search(8))              # Missing


# -----------------------------------------------------------------------------
# 4.9 Asynchronous comprehensions
# -----------------------------------------------------------------------------

async def example():
    values = [
        x
        async for x in AsyncCountdown(5)
    ]

    squares = [
        x * x
        async for x in AsyncCountdown(5)
        if x % 2
    ]

    mapping = {
        x: x * x
        async for x in AsyncCountdown(3)
    }

    unique = {
        x % 2
        async for x in AsyncCountdown(5)
    }

    return values, squares, mapping, unique


asyncio.run(example())

# => (
#     [5, 4, 3, 2, 1],
#     [25, 9, 1],
#     {3: 9, 2: 4, 1: 1},
#     {0, 1},
# )


# -----------------------------------------------------------------------------
# 4.10 await inside comprehensions
# -----------------------------------------------------------------------------

async def square(number):
    await asyncio.sleep(0)

    return number * number


async def sequential_squares():
    return [
        await square(number)
        for number in range(5)
    ]


asyncio.run(sequential_squares())
# => [0, 1, 4, 9, 16]


# The comprehension awaits each square sequentially.


async def concurrent_squares():
    return await asyncio.gather(
        *(square(number) for number in range(5))
    )


asyncio.run(concurrent_squares())
# => [0, 1, 4, 9, 16]


# -----------------------------------------------------------------------------
# 4.11 Reusable asynchronous iterables
# -----------------------------------------------------------------------------

class CountdownSequence:
    def __init__(self, start):
        self.start = start

    def __aiter__(self):
        return AsyncCountdown(self.start)


async def main():
    sequence = CountdownSequence(3)

    first = [x async for x in sequence]

    second = [x async for x in sequence]

    return first, second


asyncio.run(main())

# => ([3, 2, 1], [3, 2, 1])


# An iterable can create a fresh iterator for every traversal.


# -----------------------------------------------------------------------------
# 4.12 Asynchronous iteration rules
# -----------------------------------------------------------------------------

# __aiter__ returns an asynchronous iterator directly.
# __anext__ returns an awaitable.
# StopAsyncIteration signals exhaustion.
# StopIteration belongs to the synchronous protocol.

# list(AsyncCountdown(3))           # TypeError

# next(AsyncCountdown(3))           # TypeError

# await anext([1, 2, 3])            # TypeError


# =============================================================================
# 5. ASYNCHRONOUS GENERATORS
# =============================================================================

# -----------------------------------------------------------------------------
# 5.1 Defining an asynchronous generator
# -----------------------------------------------------------------------------

async def countdown(number):
    while number > 0:
        await asyncio.sleep(0)

        yield number

        number -= 1


generator = countdown(3)

inspect.isasyncgenfunction(countdown)   # => True

inspect.isasyncgen(generator)           # => True

inspect.isawaitable(generator)          # => False


# await generator                   # TypeError

# Use async for or await anext(generator).


async def main():
    return [x async for x in countdown(3)]


asyncio.run(main())                 # => [3, 2, 1]


# -----------------------------------------------------------------------------
# 5.2 async def with and without yield
# -----------------------------------------------------------------------------

async def coroutine_function():
    return 42


async def generator_function():
    yield 42


inspect.iscoroutinefunction(coroutine_function)
# => True

inspect.isasyncgenfunction(generator_function)
# => True


# Even an unreachable yield changes the function category.

async def empty_generator():
    if False:
        yield 42


inspect.isasyncgenfunction(empty_generator)
# => True


# -----------------------------------------------------------------------------
# 5.3 Return rules
# -----------------------------------------------------------------------------

async def valid_generator():
    yield 1

    return


# async def invalid_generator():
#     yield 1
#     return 42
#
# SyntaxError. An asynchronous generator cannot return a value.


# async def invalid_delegation():
#     yield from [1, 2, 3]
#
# SyntaxError


# -----------------------------------------------------------------------------
# 5.4 Delegating to another asynchronous generator
# -----------------------------------------------------------------------------

async def first():
    yield 1
    yield 2


async def second():
    async for value in first():
        yield value

    yield 3


asyncio.run(collect(second()))
# => [1, 2, 3]


# -----------------------------------------------------------------------------
# 5.5 asend()
# -----------------------------------------------------------------------------

async def accumulator():
    total = 0

    while True:
        value = yield total

        total += value


async def main():
    generator = accumulator()

    print(await anext(generator))       # Prime the generator

    print(await generator.asend(10))

    print(await generator.asend(5))

    print(await generator.asend(-3))

    await generator.aclose()


asyncio.run(main())

# 0
# 10
# 15
# 12


# Prime with await anext(g) or await g.asend(None).
# Sending a non-None value before priming raises TypeError.


# -----------------------------------------------------------------------------
# 5.6 athrow()
# -----------------------------------------------------------------------------

async def accumulator():
    total = 0

    while True:
        try:
            value = yield total
        except ValueError:
            total = 0
        else:
            total += value


async def main():
    generator = accumulator()

    print(await anext(generator))

    print(await generator.asend(10))

    print(await generator.asend(5))

    print(await generator.athrow(ValueError("Reset")))

    print(await generator.asend(7))

    await generator.aclose()


asyncio.run(main())

# 0
# 10
# 15
# 0
# 7


# athrow() injects an exception at the suspension point.


# -----------------------------------------------------------------------------
# 5.7 aclose()
# -----------------------------------------------------------------------------

async def records():
    try:
        yield "A"
        yield "B"
        yield "C"
    finally:
        print("Cleaning up")


async def main():
    generator = records()

    print(await anext(generator))

    await generator.aclose()


asyncio.run(main())

# A
# Cleaning up


# aclose() initiates generator cleanup using GeneratorExit.


# -----------------------------------------------------------------------------
# 5.8 Deterministic cleanup with aclosing()
# -----------------------------------------------------------------------------

from contextlib import aclosing


async def main():
    async with aclosing(records()) as generator:
        async for record in generator:
            print(record)

            break

    print("Finished")


asyncio.run(main())

# A
# Cleaning up
# Finished


# An early break alone does not guarantee immediate generator cleanup.


# -----------------------------------------------------------------------------
# 5.9 Asynchronous generator expressions
# -----------------------------------------------------------------------------

async def main():
    expression = (
        x * x
        async for x in countdown(4)
    )

    print(await anext(expression))

    print([x async for x in expression])


asyncio.run(main())

# 16
# [9, 4, 1]


# -----------------------------------------------------------------------------
# 5.10 Exceptions escaping a generator
# -----------------------------------------------------------------------------

async def broken():
    yield 1

    raise StopAsyncIteration


# Consuming past the first item raises RuntimeError.
# Use return or reach the end of the generator instead.


# =============================================================================
# 6. ASYNCHRONOUS CONTEXT MANAGERS
# =============================================================================

# -----------------------------------------------------------------------------
# 6.1 __aenter__ and __aexit__
# -----------------------------------------------------------------------------

class AsyncConnection:
    async def __aenter__(self):
        print("Connecting")

        await asyncio.sleep(0)

        self.connected = True

        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        await asyncio.sleep(0)

        self.connected = False

        print("Disconnected")

        return False

    async def fetch(self):
        if not self.connected:
            raise RuntimeError("Connection closed")

        await asyncio.sleep(0)

        return ["A1", "A2"]


async def main():
    async with AsyncConnection() as connection:
        print(await connection.fetch())

    print(connection.connected)


asyncio.run(main())

# Connecting
# ["A1", "A2"]
# Disconnected
# False


# -----------------------------------------------------------------------------
# 6.2 Suppressing exceptions
# -----------------------------------------------------------------------------

class IgnoreValueError:
    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_value, tb):
        return (
            exc_type is not None
            and issubclass(exc_type, ValueError)
        )


async def main():
    async with IgnoreValueError():
        int("invalid")

    print("Continued")


asyncio.run(main())

# Continued


# -----------------------------------------------------------------------------
# 6.3 @asynccontextmanager
# -----------------------------------------------------------------------------

from contextlib import asynccontextmanager


@asynccontextmanager
async def connection(name):
    print("Opening", name)

    await asyncio.sleep(0)

    try:
        yield name
    finally:
        await asyncio.sleep(0)

        print("Closing", name)


async def main():
    async with connection("database") as name:
        print("Using", name)


asyncio.run(main())

# Opening database
# Using database
# Closing database


# The decorated asynchronous generator must yield exactly once.


# -----------------------------------------------------------------------------
# 6.4 Multiple asynchronous managers
# -----------------------------------------------------------------------------

async def main():
    async with (
        connection("A") as a,
        connection("B") as b,
    ):
        print(a, b)


asyncio.run(main())

# Opening A
# Opening B
# A B
# Closing B
# Closing A


# -----------------------------------------------------------------------------
# 6.5 AsyncExitStack
# -----------------------------------------------------------------------------

from contextlib import AsyncExitStack


async def open_connections(names):
    async with AsyncExitStack() as stack:
        connections = []

        for name in names:
            resource = await stack.enter_async_context(
                connection(name)
            )

            connections.append(resource)

        print(connections)


asyncio.run(open_connections(["A", "B", "C"]))

# Opening A
# Opening B
# Opening C
# ["A", "B", "C"]
# Closing C
# Closing B
# Closing A


# AsyncExitStack can manage synchronous and asynchronous resources.


# =============================================================================
# 7. EVENT LOOPS
# =============================================================================

# -----------------------------------------------------------------------------
# 7.1 Getting the running loop
# -----------------------------------------------------------------------------

async def main():
    loop = asyncio.get_running_loop()

    print(loop.is_running())

    print(loop.is_closed())

    return loop


loop = asyncio.run(main())

# True
# False

loop.is_closed()                    # => True


# asyncio.get_running_loop() outside an active loop raises RuntimeError.

# Python 3.14 also raises RuntimeError from get_event_loop()
# when there is no current event loop.


# -----------------------------------------------------------------------------
# 7.2 Scheduling callbacks
# -----------------------------------------------------------------------------

async def main():
    loop = asyncio.get_running_loop()

    loop.call_soon(print, "Callback")

    print("Current task")

    await asyncio.sleep(0)


asyncio.run(main())

# Current task
# Callback


# -----------------------------------------------------------------------------
# 7.3 Delayed callbacks
# -----------------------------------------------------------------------------

async def main():
    loop = asyncio.get_running_loop()

    finished = asyncio.Event()

    loop.call_later(0.1, finished.set)

    await finished.wait()

    print("Timer completed")


asyncio.run(main())


# -----------------------------------------------------------------------------
# 7.4 Absolute event-loop deadlines
# -----------------------------------------------------------------------------

async def main():
    loop = asyncio.get_running_loop()

    deadline = loop.time() + 0.1

    event = asyncio.Event()

    loop.call_at(deadline, event.set)

    await event.wait()


# loop.time() uses the event loop's monotonic clock.


# -----------------------------------------------------------------------------
# 7.5 Cancelling scheduled callbacks
# -----------------------------------------------------------------------------

async def main():
    loop = asyncio.get_running_loop()

    handle = loop.call_later(10, print, "Scheduled")

    handle.cancel()

    return handle.cancelled()


asyncio.run(main())                 # => True


# -----------------------------------------------------------------------------
# 7.6 asyncio.Runner
# -----------------------------------------------------------------------------

async def identify_loop():
    return asyncio.get_running_loop()


with asyncio.Runner() as runner:
    first = runner.run(identify_loop())

    second = runner.run(identify_loop())

    first is second                 # => True

    runner.run(Ready(42))           # => 42 in Python 3.14+


first.is_closed()                   # => True


# -----------------------------------------------------------------------------
# 7.7 Debug mode
# -----------------------------------------------------------------------------

# asyncio.run(main(), debug=True)

# Terminal:
#
# python -X dev app.py
#
# Debug mode can help identify:
#
# Never-awaited coroutines
# Slow callbacks
# Incorrect cross-thread operations
# Never-retrieved task exceptions


# A terminal option for additional allocation tracebacks:
#
# python -X tracemalloc=10 app.py


# =============================================================================
# 8. TASKS AND FUTURES
# =============================================================================

# -----------------------------------------------------------------------------
# 8.1 Creating a task
# -----------------------------------------------------------------------------

async def fetch_customer():
    await asyncio.sleep(0.1)

    return "Ada"


async def main():
    task = asyncio.create_task(
        fetch_customer(),
        name="customer-request",
    )

    print(task.get_name())

    customer = await task

    print(customer)

    print(task.done())


asyncio.run(main())

# customer-request
# Ada
# True


# create_task() schedules a coroutine as an independently managed task.


# -----------------------------------------------------------------------------
# 8.2 Awaiting a task multiple times
# -----------------------------------------------------------------------------

async def main():
    task = asyncio.create_task(answer())

    first = await task

    second = await task

    return first, second


asyncio.run(main())                 # => (42, 42)


# A completed task retains its outcome.


# -----------------------------------------------------------------------------
# 8.3 Task introspection
# -----------------------------------------------------------------------------

async def main():
    task = asyncio.create_task(
        asyncio.sleep(0.1, result=42)
    )

    task.set_name("example")

    task.get_name()                 # => "example"

    task.get_loop()

    task.get_coro()

    task.get_context()

    task.get_stack()

    task.done()

    task.cancelled()

    task.cancelling()

    result = await task

    task.result()                   # => 42

    task.exception()                # => None

    return result


asyncio.run(main())                 # => 42


# task.print_stack() prints suspended frames or exception information.


# -----------------------------------------------------------------------------
# 8.4 Retrieving a result too early
# -----------------------------------------------------------------------------

async def main():
    event = asyncio.Event()

    task = asyncio.create_task(event.wait())

    try:
        task.result()
    except asyncio.InvalidStateError:
        print("Result unavailable")

    event.set()

    return await task


asyncio.run(main())

# Result unavailable
# => True


# -----------------------------------------------------------------------------
# 8.5 Task exceptions
# -----------------------------------------------------------------------------

async def fail():
    raise ValueError("Invalid data")


async def main():
    task = asyncio.create_task(fail())

    try:
        await task
    except ValueError as error:
        print(error)

    print(task.done())

    print(type(task.exception()).__name__)


asyncio.run(main())

# Invalid data
# True
# ValueError


# A failed task is finished.
# Calling task.result() re-raises the stored exception.


# -----------------------------------------------------------------------------
# 8.6 Current and running tasks
# -----------------------------------------------------------------------------

async def main():
    current = asyncio.current_task()

    tasks = asyncio.all_tasks()

    return current in tasks


asyncio.run(main())                 # => True


# all_tasks() returns unfinished tasks associated with the loop.


# -----------------------------------------------------------------------------
# 8.7 Future objects
# -----------------------------------------------------------------------------

async def main():
    loop = asyncio.get_running_loop()

    future = loop.create_future()

    print(future.done())

    future.set_result(42)

    print(future.done())

    print(await future)

    print(future.result())


asyncio.run(main())

# False
# True
# 42
# 42


# A Future represents an eventual outcome.
# A Task drives a coroutine toward that outcome.


# -----------------------------------------------------------------------------
# 8.8 Future exceptions
# -----------------------------------------------------------------------------

async def main():
    loop = asyncio.get_running_loop()

    future = loop.create_future()

    future.set_exception(ValueError("Failed"))

    try:
        await future
    except ValueError:
        print("Handled")


asyncio.run(main())


# A Future can be completed only once.

# future.set_result(1)
# future.set_result(2)
#
# asyncio.InvalidStateError


# Task.set_result() and Task.set_exception() are prohibited.
# The coroutine determines its own result.


# -----------------------------------------------------------------------------
# 8.9 Callback-style operation adapted to a Future
# -----------------------------------------------------------------------------

async def delayed_value(value, delay):
    loop = asyncio.get_running_loop()

    future = loop.create_future()

    def finish():
        if not future.done():
            future.set_result(value)

    handle = loop.call_later(delay, finish)

    try:
        return await future
    finally:
        handle.cancel()


asyncio.run(delayed_value("Hello", 0.1))
# => "Hello"


# -----------------------------------------------------------------------------
# 8.10 Completion callbacks
# -----------------------------------------------------------------------------

async def main():
    task = asyncio.create_task(answer())

    def report(completed):
        if completed.cancelled():
            print("Cancelled")
        elif completed.exception() is not None:
            print("Failed")
        else:
            print("Result", completed.result())

    task.add_done_callback(report)

    await task

    await asyncio.sleep(0)


asyncio.run(main())

# Result 42


# task.remove_done_callback(report) removes matching registrations.


# -----------------------------------------------------------------------------
# 8.11 Keeping background tasks alive
# -----------------------------------------------------------------------------

background_tasks = set()


def start_background(coroutine):
    task = asyncio.create_task(coroutine)

    background_tasks.add(task)

    task.add_done_callback(background_tasks.discard)

    return task


# Keep strong references to independently scheduled tasks.
# Also arrange to retrieve and handle their exceptions.


# -----------------------------------------------------------------------------
# 8.12 Eager task execution, Python 3.14+
# -----------------------------------------------------------------------------

async def immediate():
    return 42


async def main():
    task = asyncio.create_task(
        immediate(),
        eager_start=True,
    )

    print(task.done())

    print(await task)


asyncio.run(main())

# True
# 42


# Eager execution may finish before create_task() returns.
# This can change observable execution order.


# =============================================================================
# 9. RUNNING MULTIPLE ASYNCHRONOUS OPERATIONS
# =============================================================================

# -----------------------------------------------------------------------------
# 9.1 asyncio.gather()
# -----------------------------------------------------------------------------

async def delayed(name, seconds):
    await asyncio.sleep(seconds)

    return name


async def main():
    result = await asyncio.gather(
        delayed("A", 0.3),
        delayed("B", 0.1),
        delayed("C", 0.2),
    )

    return result


asyncio.run(main())
# => ["A", "B", "C"]


# gather() preserves input order in its result list.


# -----------------------------------------------------------------------------
# 9.2 Gathering a collection
# -----------------------------------------------------------------------------

async def main():
    operations = [
        delayed(str(i), 0.01)
        for i in range(5)
    ]

    return await asyncio.gather(*operations)


asyncio.run(main())
# => ["0", "1", "2", "3", "4"]


# Use * to unpack the collection into positional arguments.


# -----------------------------------------------------------------------------
# 9.3 gather() and exceptions
# -----------------------------------------------------------------------------

async def broken():
    raise ValueError("Broken")


async def main():
    gate = asyncio.Event()

    other = asyncio.create_task(gate.wait())

    try:
        await asyncio.gather(
            other,
            broken(),
        )
    except ValueError:
        print(other.done())

    gate.set()

    print(await other)


asyncio.run(main())

# False
# True


# By default, gather propagates the first failure.
# Other submitted operations can continue running.


# -----------------------------------------------------------------------------
# 9.4 return_exceptions=True
# -----------------------------------------------------------------------------

async def main():
    results = await asyncio.gather(
        answer(),
        broken(),
        return_exceptions=True,
    )

    print(results[0])

    print(type(results[1]).__name__)


asyncio.run(main())

# 42
# ValueError


# Inspect returned exceptions deliberately.


# -----------------------------------------------------------------------------
# 9.5 asyncio.TaskGroup
# -----------------------------------------------------------------------------

async def main():
    async with asyncio.TaskGroup() as group:
        first = group.create_task(delayed("A", 0.1))

        second = group.create_task(delayed("B", 0.2))

    return first.result(), second.result()


asyncio.run(main())
# => ("A", "B")


# Exiting the context waits for all child tasks.


# -----------------------------------------------------------------------------
# 9.6 TaskGroup with a dynamic number of tasks
# -----------------------------------------------------------------------------

async def squares(numbers):
    async with asyncio.TaskGroup() as group:
        tasks = [
            group.create_task(square(number))
            for number in numbers
        ]

    return [task.result() for task in tasks]


asyncio.run(squares(range(5)))
# => [0, 1, 4, 9, 16]


# -----------------------------------------------------------------------------
# 9.7 TaskGroup failures
# -----------------------------------------------------------------------------

async def long_operation(ready):
    try:
        ready.set()

        await asyncio.Event().wait()
    finally:
        print("Worker cleaned up")


async def main():
    ready = asyncio.Event()

    try:
        async with asyncio.TaskGroup() as group:
            worker = group.create_task(
                long_operation(ready)
            )

            await ready.wait()

            raise ValueError("Batch failed")

    except* ValueError as errors:
        print(len(errors.exceptions))

    print(worker.cancelled())


asyncio.run(main())

# Worker cleaned up
# 1
# True


# An ordinary child failure causes sibling cancellation.
# TaskGroup waits for cleanup and raises grouped failures.
# KeyboardInterrupt and SystemExit receive special handling.


# -----------------------------------------------------------------------------
# 9.8 asyncio.wait()
# -----------------------------------------------------------------------------

async def main():
    tasks = {
        asyncio.create_task(delayed("A", 0.1)),
        asyncio.create_task(delayed("B", 0.2)),
        asyncio.create_task(delayed("C", 0.3)),
    }

    done, pending = await asyncio.wait(
        tasks,
        return_when=asyncio.FIRST_COMPLETED,
    )

    for task in done:
        print("Completed", task.result())

    await asyncio.gather(*pending)


# Return conditions:

asyncio.FIRST_COMPLETED

asyncio.FIRST_EXCEPTION

asyncio.ALL_COMPLETED


# wait() accepts tasks and futures.
# Passing bare coroutine objects is forbidden in modern Python.
# Passing an empty collection raises ValueError.


# -----------------------------------------------------------------------------
# 9.9 asyncio.wait() with a timeout
# -----------------------------------------------------------------------------

async def main():
    task = asyncio.create_task(
        asyncio.sleep(10)
    )

    done, pending = await asyncio.wait(
        {task},
        timeout=0.01,
    )

    print(len(done))

    print(len(pending))

    for unfinished in pending:
        unfinished.cancel()

    await asyncio.gather(
        *pending,
        return_exceptions=True,
    )


# wait() returns pending operations after timeout.
# It leaves cancellation decisions to the caller.


# -----------------------------------------------------------------------------
# 9.10 asyncio.as_completed()
# -----------------------------------------------------------------------------

async def main():
    tasks = [
        asyncio.create_task(delayed("A", 0.3)),
        asyncio.create_task(delayed("B", 0.1)),
        asyncio.create_task(delayed("C", 0.2)),
    ]

    for completed in asyncio.as_completed(tasks):
        result = await completed

        print(result)


# A likely output:
#
# B
# C
# A


# -----------------------------------------------------------------------------
# 9.11 Async iteration over as_completed(), Python 3.13+
# -----------------------------------------------------------------------------

async def main():
    tasks = [
        asyncio.create_task(
            delayed("A", 0.2),
            name="first",
        ),
        asyncio.create_task(
            delayed("B", 0.1),
            name="second",
        ),
    ]

    async for task in asyncio.as_completed(tasks):
        print(task.get_name(), await task)


# Async iteration yields the original supplied tasks or futures.
# Ordinary iteration yields coroutine objects to await.


# -----------------------------------------------------------------------------
# 9.12 Choosing an API
# -----------------------------------------------------------------------------

# gather()          Ordered result collection
# TaskGroup         Related tasks with coordinated failure handling
# wait()            Explicit done and pending sets
# as_completed()    Process results as operations finish


# =============================================================================
# 10. CANCELLATION, TIMEOUTS AND SHIELDING
# =============================================================================

# -----------------------------------------------------------------------------
# 10.1 Cancelling a task
# -----------------------------------------------------------------------------

async def worker(ready):
    try:
        ready.set()

        await asyncio.sleep(60)
    finally:
        print("Cleanup")


async def main():
    ready = asyncio.Event()

    task = asyncio.create_task(worker(ready))

    await ready.wait()

    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        print("Cancelled")

    print(task.cancelled())


asyncio.run(main())

# Cleanup
# Cancelled
# True


# cancel() requests cancellation.
# The coroutine receives CancelledError when execution permits.


# -----------------------------------------------------------------------------
# 10.2 CancelledError hierarchy
# -----------------------------------------------------------------------------

issubclass(asyncio.CancelledError, BaseException)
# => True

issubclass(asyncio.CancelledError, Exception)
# => False


# -----------------------------------------------------------------------------
# 10.3 Cleanup and propagation
# -----------------------------------------------------------------------------

async def operation():
    try:
        await asyncio.sleep(60)

    except asyncio.CancelledError:
        print("Cancellation received")

        raise

    finally:
        print("Release resources")


# Normally propagate cancellation after cleanup.
# Swallowing CancelledError can interfere with structured concurrency.


# -----------------------------------------------------------------------------
# 10.4 Cancellation requests
# -----------------------------------------------------------------------------

async def main():
    event = asyncio.Event()

    task = asyncio.create_task(event.wait())

    task.cancel()

    print(task.cancelling())

    try:
        await task
    except asyncio.CancelledError:
        pass

    print(task.cancelled())


asyncio.run(main())

# 1
# True


# cancelling() counts cancellation requests minus uncancel() calls.
# cancelled() describes the final cancelled outcome.
# uncancel() is an advanced API rarely needed in application code.


# -----------------------------------------------------------------------------
# 10.5 asyncio.wait_for()
# -----------------------------------------------------------------------------

async def main():
    try:
        await asyncio.wait_for(
            asyncio.sleep(10),
            timeout=0.01,
        )

    except TimeoutError:
        print("Timed out")


asyncio.run(main())

# Timed out


# wait_for() normally cancels the awaited operation on timeout.
# Cancellation cleanup can extend the total elapsed time.


# -----------------------------------------------------------------------------
# 10.6 asyncio.timeout()
# -----------------------------------------------------------------------------

async def main():
    try:
        async with asyncio.timeout(0.01):
            await asyncio.sleep(10)

    except TimeoutError:
        print("Deadline exceeded")


asyncio.run(main())

# Deadline exceeded


# Catch TimeoutError outside the timeout context.


# -----------------------------------------------------------------------------
# 10.7 One deadline for multiple operations
# -----------------------------------------------------------------------------

async def main():
    try:
        async with asyncio.timeout(2):
            await asyncio.sleep(0.1)

            await asyncio.sleep(0.2)

            await asyncio.sleep(0.3)

    except TimeoutError:
        print("Batch timed out")


# -----------------------------------------------------------------------------
# 10.8 Absolute deadlines
# -----------------------------------------------------------------------------

async def main():
    loop = asyncio.get_running_loop()

    deadline = loop.time() + 1

    async with asyncio.timeout_at(deadline):
        await asyncio.sleep(0.1)


# -----------------------------------------------------------------------------
# 10.9 Rescheduling a timeout
# -----------------------------------------------------------------------------

async def main():
    loop = asyncio.get_running_loop()

    async with asyncio.timeout(None) as timeout:
        timeout.reschedule(loop.time() + 1)

        print(timeout.when())

        await asyncio.sleep(0.01)

    print(timeout.expired())        # False


# -----------------------------------------------------------------------------
# 10.10 asyncio.shield()
# -----------------------------------------------------------------------------

async def main():
    task = asyncio.create_task(
        asyncio.sleep(0.1, result=42)
    )

    try:
        result = await asyncio.wait_for(
            asyncio.shield(task),
            timeout=0.01,
        )

    except TimeoutError:
        result = await task

    return result


asyncio.run(main())                 # => 42


# Shielding prevents the outer cancellation from being forwarded
# to the protected inner task.
#
# The waiting caller can still be cancelled.
# Direct cancellation of the inner task still works.


# =============================================================================
# 11. ASYNCHRONOUS SYNCHRONIZATION AND QUEUES
# =============================================================================

# -----------------------------------------------------------------------------
# 11.1 Race conditions in single-threaded asyncio
# -----------------------------------------------------------------------------

async def broken_counter():
    counter = 0

    async def increment():
        nonlocal counter

        previous = counter

        await asyncio.sleep(0)

        counter = previous + 1

    await asyncio.gather(
        increment(),
        increment(),
    )

    return counter


asyncio.run(broken_counter())
# => 1 under the ordinary scheduling used here


# Both operations can read zero before either writes the result.


# -----------------------------------------------------------------------------
# 11.2 asyncio.Lock
# -----------------------------------------------------------------------------

async def correct_counter():
    counter = 0

    lock = asyncio.Lock()

    async def increment():
        nonlocal counter

        async with lock:
            previous = counter

            await asyncio.sleep(0)

            counter = previous + 1

    await asyncio.gather(
        increment(),
        increment(),
    )

    return counter


asyncio.run(correct_counter())      # => 2


# -----------------------------------------------------------------------------
# 11.3 Manual lock handling
# -----------------------------------------------------------------------------

async def example():
    lock = asyncio.Lock()

    await lock.acquire()

    try:
        print(lock.locked())        # True
    finally:
        lock.release()

    print(lock.locked())            # False


# Prefer async with for ordinary lock ownership.


# -----------------------------------------------------------------------------
# 11.4 asyncio.Event
# -----------------------------------------------------------------------------

async def consumer(event):
    print("Waiting")

    await event.wait()

    print("Ready")


async def main():
    event = asyncio.Event()

    task = asyncio.create_task(consumer(event))

    await asyncio.sleep(0)

    event.set()

    await task

    print(event.is_set())

    event.clear()

    print(event.is_set())


asyncio.run(main())

# Waiting
# Ready
# True
# False


# -----------------------------------------------------------------------------
# 11.5 asyncio.Semaphore
# -----------------------------------------------------------------------------

async def limited_requests(items):
    semaphore = asyncio.Semaphore(3)

    async def process(item):
        async with semaphore:
            await asyncio.sleep(0.1)

            return item * 2

    return await asyncio.gather(
        *(process(item) for item in items)
    )


asyncio.run(limited_requests(range(6)))
# => [0, 2, 4, 6, 8, 10]


# Up to three operations enter the protected region concurrently.
# All coroutine objects are still created in this example.


# -----------------------------------------------------------------------------
# 11.6 BoundedSemaphore
# -----------------------------------------------------------------------------

async def example():
    semaphore = asyncio.BoundedSemaphore(2)

    await semaphore.acquire()

    semaphore.release()

    # semaphore.release()
    # ValueError because it would exceed the initial capacity.


# -----------------------------------------------------------------------------
# 11.7 asyncio.Condition
# -----------------------------------------------------------------------------

async def example():
    condition = asyncio.Condition()

    items = []

    async def producer():
        async with condition:
            items.append("A")

            condition.notify()

    async def consumer():
        async with condition:
            await condition.wait_for(lambda: bool(items))

            return items.pop()

    result, _ = await asyncio.gather(
        consumer(),
        producer(),
    )

    return result


asyncio.run(example())              # => "A"


# wait() temporarily releases the underlying lock.
# It reacquires the lock before returning.
# Recheck the condition after waking.


# -----------------------------------------------------------------------------
# 11.8 asyncio.Barrier
# -----------------------------------------------------------------------------

async def main():
    barrier = asyncio.Barrier(3)

    async def participant(name):
        print(name, "ready")

        position = await barrier.wait()

        print(name, "passed", position)

    await asyncio.gather(
        participant("A"),
        participant("B"),
        participant("C"),
    )


# All three must arrive before any passes.
# Successful participants receive distinct positions.


# -----------------------------------------------------------------------------
# 11.9 asyncio.Queue
# -----------------------------------------------------------------------------

async def main():
    queue = asyncio.Queue(maxsize=2)

    await queue.put("A")

    await queue.put("B")

    print(queue.qsize())            # 2

    print(queue.full())             # True

    print(await queue.get())        # A

    queue.task_done()

    print(await queue.get())        # B

    queue.task_done()

    await queue.join()

    print(queue.empty())            # True


asyncio.run(main())


# Each successfully retrieved work item requires one task_done()
# when using Queue.join().


# -----------------------------------------------------------------------------
# 11.10 Nonblocking queue methods
# -----------------------------------------------------------------------------

async def main():
    queue = asyncio.Queue(maxsize=1)

    queue.put_nowait(42)

    # queue.put_nowait(99)
    # asyncio.QueueFull

    value = queue.get_nowait()

    queue.task_done()

    # queue.get_nowait()
    # asyncio.QueueEmpty

    return value


asyncio.run(main())                 # => 42


# -----------------------------------------------------------------------------
# 11.11 Producer-consumer pattern
# -----------------------------------------------------------------------------

STOP = object()


async def producer(queue, numbers, worker_count):
    for number in numbers:
        await queue.put(number)

    for _ in range(worker_count):
        await queue.put(STOP)


async def consumer(queue, results):
    while True:
        item = await queue.get()

        try:
            if item is STOP:
                return

            await asyncio.sleep(0)

            results.append(item * item)

        finally:
            queue.task_done()


async def pipeline():
    queue = asyncio.Queue(maxsize=5)

    results = []

    worker_count = 3

    async with asyncio.TaskGroup() as group:
        for _ in range(worker_count):
            group.create_task(
                consumer(queue, results)
            )

        await producer(queue, range(6), worker_count)

        await queue.join()

    return sorted(results)


asyncio.run(pipeline())
# => [0, 1, 4, 9, 16, 25]


# A bounded queue provides backpressure.
# The producer waits when the queue is full.


# -----------------------------------------------------------------------------
# 11.12 Queue shutdown, Python 3.13+
# -----------------------------------------------------------------------------

async def main():
    queue = asyncio.Queue()

    await queue.put("A")

    queue.shutdown()

    print(await queue.get())

    queue.task_done()

    try:
        await queue.get()
    except asyncio.QueueShutDown:
        print("Finished")


asyncio.run(main())

# A
# Finished


# shutdown() stops new puts and allows draining.
# shutdown(immediate=True) discards queued items.
# Immediate shutdown can weaken the usual join() completion guarantee.


# -----------------------------------------------------------------------------
# 11.13 Other queue types
# -----------------------------------------------------------------------------

async def main():
    stack = asyncio.LifoQueue()

    await stack.put(1)
    await stack.put(2)

    print(await stack.get())        # 2

    priority = asyncio.PriorityQueue()

    await priority.put((5, "Low"))
    await priority.put((1, "High"))

    print(await priority.get())     # (1, "High")


# asyncio synchronization primitives are intended for event-loop tasks.
# Use threading primitives for synchronization between OS threads.


# =============================================================================
# 12. CONTEXT VARIABLES AND BLOCKING OPERATIONS
# =============================================================================

# -----------------------------------------------------------------------------
# 12.1 Blocking the event loop
# -----------------------------------------------------------------------------

async def bad_example():
    time.sleep(1)

    return "Finished"


# time.sleep() prevents other tasks on this event-loop thread from running.


async def good_example():
    await asyncio.sleep(1)

    return "Finished"


# -----------------------------------------------------------------------------
# 12.2 asyncio.to_thread()
# -----------------------------------------------------------------------------

from pathlib import Path


def read_file(path):
    return Path(path).read_text(encoding="utf-8")


async def read_file_async(path):
    return await asyncio.to_thread(read_file, path)


# await read_file_async("customers.txt")


# Move blocking synchronous operations to a worker thread.


# -----------------------------------------------------------------------------
# 12.3 Cancellation of threaded work
# -----------------------------------------------------------------------------

# task = asyncio.create_task(asyncio.to_thread(slow_function))
#
# task.cancel()
#
# Cancelling the awaiting task cannot forcibly stop a running worker thread.
# Design cooperative cancellation for long-running threaded work.


# -----------------------------------------------------------------------------
# 12.4 run_in_executor()
# -----------------------------------------------------------------------------

async def main():
    loop = asyncio.get_running_loop()

    result = await loop.run_in_executor(
        None,
        sum,
        range(100),
    )

    return result


asyncio.run(main())                 # => 4950


# None selects the event loop's default executor.


# -----------------------------------------------------------------------------
# 12.5 Context variables
# -----------------------------------------------------------------------------

from contextvars import ContextVar, copy_context

request_id = ContextVar("request_id", default="unknown")

request_id.get()                    # => "unknown"

token = request_id.set("request-123")

request_id.get()                    # => "request-123"

request_id.reset(token)

request_id.get()                    # => "unknown"


# -----------------------------------------------------------------------------
# 12.6 Context-manager support, Python 3.14+
# -----------------------------------------------------------------------------

with request_id.set("request-456"):
    request_id.get()                # => "request-456"

request_id.get()                    # => "unknown"


# -----------------------------------------------------------------------------
# 12.7 Task-local context
# -----------------------------------------------------------------------------

async def handle(identifier):
    token = request_id.set(identifier)

    try:
        await asyncio.sleep(0)

        return request_id.get()

    finally:
        request_id.reset(token)


async def main():
    return await asyncio.gather(
        handle("A"),
        handle("B"),
        handle("C"),
    )


asyncio.run(main())
# => ["A", "B", "C"]


# Task context is normally copied when the task is created.
# Mutable objects stored inside a context can still be shared.


# -----------------------------------------------------------------------------
# 12.8 Context propagation to threads
# -----------------------------------------------------------------------------

async def main():
    with request_id.set("A"):
        return await asyncio.to_thread(request_id.get)


asyncio.run(main())                 # => "A"


# asyncio.to_thread() propagates the current context.


# =============================================================================
# 13. THREADS
# =============================================================================

import threading
from threading import Thread

# -----------------------------------------------------------------------------
# 13.1 Creating a thread
# -----------------------------------------------------------------------------

def greet():
    print("Hello from a thread")


thread = Thread(target=greet)

thread.start()

thread.join()


# start() launches the target in a separate thread.
# join() waits for termination.


# -----------------------------------------------------------------------------
# 13.2 Passing arguments
# -----------------------------------------------------------------------------

def greet(name, *, punctuation):
    print(f"Hello, {name}{punctuation}")


thread = Thread(
    target=greet,
    args=("Ada",),
    kwargs={"punctuation": "!"},
)

thread.start()

thread.join()

# Hello, Ada!


# target=greet passes the function.
# target=greet(...) would call it immediately.


# -----------------------------------------------------------------------------
# 13.3 start() versus run()
# -----------------------------------------------------------------------------

def identify():
    print(threading.current_thread().name)


thread = Thread(
    target=identify,
    name="Worker",
)

thread.run()                        # MainThread when called from main thread

thread.start()                      # Worker

thread.join()


# Directly calling run() executes in the current thread.
# A Thread object can be started only once.

# thread.start()                    # RuntimeError


# -----------------------------------------------------------------------------
# 13.4 Thread information
# -----------------------------------------------------------------------------

threading.current_thread()

threading.main_thread()

threading.active_count()

threading.enumerate()

threading.get_ident()

threading.get_native_id()


thread = Thread(target=lambda: None, name="Demo")

thread.name                         # => "Demo"

thread.ident                        # => None before start

thread.native_id                    # => None before start

thread.is_alive()                   # => False

thread.start()

thread.join()

thread.is_alive()                   # => False


# Thread identifiers may be reused after termination.


# -----------------------------------------------------------------------------
# 13.5 join() timeouts
# -----------------------------------------------------------------------------

thread = Thread(target=time.sleep, args=(0.2,))

thread.start()

result = thread.join(timeout=0.01)

result                              # => None

if thread.is_alive():
    print("Still running")

thread.join()


# join() returns None even if the timeout expires.
# Check is_alive() to distinguish the outcomes.


# Joining yourself raises RuntimeError.
# Joining an unstarted thread raises RuntimeError.


# -----------------------------------------------------------------------------
# 13.6 Subclassing Thread
# -----------------------------------------------------------------------------

class Worker(Thread):
    def __init__(self, number):
        super().__init__()

        self.number = number
        self.result = None

    def run(self):
        self.result = self.number ** 2


worker = Worker(12)

worker.start()

worker.join()

worker.result                       # => 144


# -----------------------------------------------------------------------------
# 13.7 Thread exceptions
# -----------------------------------------------------------------------------

def fail():
    raise ValueError("Worker failed")


# thread = Thread(target=fail)
# thread.start()
# thread.join()
#
# The exception is reported by threading.excepthook.
# join() does not automatically re-raise it in the caller.


# ThreadPoolExecutor exposes exceptions through its Future objects.


# -----------------------------------------------------------------------------
# 13.8 Daemon threads
# -----------------------------------------------------------------------------

thread = Thread(
    target=time.sleep,
    args=(1,),
    daemon=True,
)

thread.daemon                       # => True


# Set daemon status before starting.
# Python may exit when only daemon threads remain.
# Daemon threads can be stopped abruptly during shutdown.

# Python 3.14 can raise PythonFinalizationError when joining
# a running daemon thread late in interpreter finalization.


# -----------------------------------------------------------------------------
# 13.9 Thread-local storage
# -----------------------------------------------------------------------------

local_data = threading.local()


def worker(name):
    local_data.name = name

    print(local_data.name)


threads = [
    Thread(target=worker, args=("Ada",)),
    Thread(target=worker, args=("Lin",)),
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()


# Each thread has independent attributes on local_data.


# -----------------------------------------------------------------------------
# 13.10 Thread context, Python 3.14+
# -----------------------------------------------------------------------------

from contextvars import Context

request_id = ContextVar("request", default="missing")

request_id.set("ABC")

thread = Thread(
    target=lambda: print(request_id.get()),
    context=copy_context(),
)

thread.start()
thread.join()

# ABC


thread = Thread(
    target=lambda: print(request_id.get()),
    context=Context(),
)

thread.start()
thread.join()

# missing


# With context=None, inheritance depends on sys.flags.thread_inherit_context.


# =============================================================================
# 14. RACE CONDITIONS AND LOCKS
# =============================================================================

# -----------------------------------------------------------------------------
# 14.1 Shared state
# -----------------------------------------------------------------------------

counter = 0


def increment():
    global counter

    counter += 1


# A read-modify-write operation can require multiple steps.
# Do not depend on interpreter scheduling for correctness.


# -----------------------------------------------------------------------------
# 14.2 A reproducible lost update
# -----------------------------------------------------------------------------

counter = 0

barrier = threading.Barrier(2)


def broken_increment():
    global counter

    old_value = counter

    barrier.wait(timeout=5)

    counter = old_value + 1


threads = [
    Thread(target=broken_increment),
    Thread(target=broken_increment),
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

counter                             # => 1 if both reach the barrier normally


# Both threads read zero before either writes.


# -----------------------------------------------------------------------------
# 14.3 threading.Lock
# -----------------------------------------------------------------------------

counter = 0

lock = threading.Lock()


def safe_increment():
    global counter

    for _ in range(1000):
        with lock:
            counter += 1


threads = [
    Thread(target=safe_increment)
    for _ in range(4)
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

counter                             # => 4000


# -----------------------------------------------------------------------------
# 14.4 Manual lock acquisition
# -----------------------------------------------------------------------------

lock = threading.Lock()

lock.acquire()

try:
    lock.locked()                   # => True
finally:
    lock.release()

lock.locked()                       # => False


# lock.release()                    # RuntimeError if unlocked


# -----------------------------------------------------------------------------
# 14.5 Nonblocking acquisition
# -----------------------------------------------------------------------------

lock = threading.Lock()

if lock.acquire(blocking=False):
    try:
        print("Acquired")
    finally:
        lock.release()


if lock.acquire(timeout=0.5):
    try:
        print("Acquired")
    finally:
        lock.release()


# Combining blocking=False with a timeout is invalid.


# -----------------------------------------------------------------------------
# 14.6 Reentrant locks
# -----------------------------------------------------------------------------

lock = threading.RLock()

with lock:
    with lock:
        print("Acquired twice")


# RLock permits repeated acquisition by the owning thread.
# Every acquisition must have a matching release.


class Account:
    def __init__(self, balance):
        self._balance = balance

        self._lock = threading.RLock()

    def balance(self):
        with self._lock:
            return self._balance

    def withdraw(self, amount):
        if type(amount) is not int or amount <= 0:
            raise ValueError("Expected positive integer cents")

        with self._lock:
            if self.balance() < amount:
                raise ValueError("Insufficient funds")

            self._balance -= amount

            return self._balance


account = Account(1000)

account.withdraw(250)               # => 750

account.balance()                   # => 750


# -----------------------------------------------------------------------------
# 14.7 Check-then-act races
# -----------------------------------------------------------------------------

occupied = set()

lock = threading.Lock()


def reserve(seat):
    with lock:
        if seat in occupied:
            return False

        occupied.add(seat)

        return True


# Protect the entire logical operation.


# =============================================================================
# 15. EVENTS, CONDITIONS, BARRIERS AND SEMAPHORES
# =============================================================================

# -----------------------------------------------------------------------------
# 15.1 Event
# -----------------------------------------------------------------------------

ready = threading.Event()


def wait_for_signal():
    ready.wait()

    print("Received signal")


thread = Thread(target=wait_for_signal)

thread.start()

ready.set()

thread.join()


ready.is_set()                      # => True

ready.clear()

ready.is_set()                      # => False

ready.wait(timeout=0.01)            # => False


# -----------------------------------------------------------------------------
# 15.2 Cooperative thread cancellation
# -----------------------------------------------------------------------------

stop = threading.Event()


def background_worker():
    while not stop.wait(timeout=0.1):
        print("Working")


thread = Thread(target=background_worker)

thread.start()

stop.set()

thread.join()


# Python provides no general safe operation for forcibly killing a thread.


# -----------------------------------------------------------------------------
# 15.3 Condition
# -----------------------------------------------------------------------------

condition = threading.Condition()

items = []


def producer():
    with condition:
        items.append(42)

        condition.notify()


def consumer():
    with condition:
        condition.wait_for(lambda: bool(items))

        value = items.pop()

    print(value)


reader = Thread(target=consumer)

writer = Thread(target=producer)

reader.start()
writer.start()

reader.join()
writer.join()

# 42


# condition.notify() wakes a waiter.
# condition.notify_all() wakes all current waiters.
# The associated lock must be held when notifying.


# -----------------------------------------------------------------------------
# 15.4 Semaphore
# -----------------------------------------------------------------------------

slots = threading.Semaphore(3)


def perform_request(name):
    with slots:
        print("Processing", name)

        time.sleep(0.01)


threads = [
    Thread(target=perform_request, args=(i,))
    for i in range(10)
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()


# At most three threads hold permits simultaneously.


# -----------------------------------------------------------------------------
# 15.5 BoundedSemaphore
# -----------------------------------------------------------------------------

slots = threading.BoundedSemaphore(2)

slots.acquire()

slots.release()

# slots.release()                   # ValueError


# -----------------------------------------------------------------------------
# 15.6 Barrier
# -----------------------------------------------------------------------------

barrier = threading.Barrier(3)


def participant(name):
    print(name, "ready")

    position = barrier.wait(timeout=5)

    print(name, "passed", position)


threads = [
    Thread(target=participant, args=(name,))
    for name in ("A", "B", "C")
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()


barrier.parties                     # => 3
barrier.n_waiting                   # => 0 after completion
barrier.broken                      # => False under normal completion


# barrier.abort() breaks the barrier.
# Waiting threads receive BrokenBarrierError.
# barrier.reset() returns it to an empty state.


# -----------------------------------------------------------------------------
# 15.7 Timer
# -----------------------------------------------------------------------------

timer = threading.Timer(
    0.1,
    print,
    args=("Timer completed",),
)

timer.start()

timer.join()


timer = threading.Timer(60, print, args=("Later",))

timer.start()

timer.cancel()

timer.join()


# cancel() prevents execution only while the timer is still waiting.


# =============================================================================
# 16. THREAD-SAFE QUEUES
# =============================================================================

import queue

# -----------------------------------------------------------------------------
# 16.1 FIFO queues
# -----------------------------------------------------------------------------

tasks = queue.Queue()

tasks.put("A")
tasks.put("B")
tasks.put("C")

tasks.get()                         # => "A"
tasks.task_done()

tasks.get()                         # => "B"
tasks.task_done()

tasks.get()                         # => "C"
tasks.task_done()

tasks.join()


# -----------------------------------------------------------------------------
# 16.2 Bounded queues
# -----------------------------------------------------------------------------

tasks = queue.Queue(maxsize=2)

tasks.put_nowait(1)

tasks.put_nowait(2)

# tasks.put_nowait(3)               # queue.Full

tasks.get_nowait()                  # => 1

tasks.get_nowait()                  # => 2

# tasks.get_nowait()                # queue.Empty


# qsize(), empty() and full() can become stale immediately.
# Use the operation itself and catch Empty or Full when necessary.


# -----------------------------------------------------------------------------
# 16.3 Queue variants
# -----------------------------------------------------------------------------

stack = queue.LifoQueue()

stack.put(1)
stack.put(2)

stack.get()                         # => 2


priority = queue.PriorityQueue()

priority.put((5, "Low"))
priority.put((1, "High"))

priority.get()                      # => (1, "High")


simple = queue.SimpleQueue()

simple.put("Hello")

simple.get()                        # => "Hello"


# SimpleQueue is unbounded and does not provide task_done() or join().


# -----------------------------------------------------------------------------
# 16.4 Threaded worker pool
# -----------------------------------------------------------------------------

def run_workers(numbers, worker_count=3):
    if worker_count < 1:
        raise ValueError("Expected at least one worker")

    tasks = queue.Queue()

    results = queue.Queue()

    stop = object()

    def worker():
        while True:
            item = tasks.get()

            try:
                if item is stop:
                    return

                try:
                    result = item * item
                except Exception as error:
                    results.put(("error", error))
                else:
                    results.put(("ok", result))

            finally:
                tasks.task_done()

    threads = [
        Thread(target=worker)
        for _ in range(worker_count)
    ]

    for thread in threads:
        thread.start()

    count = 0

    try:
        for number in numbers:
            tasks.put(number)

            count += 1

    finally:
        for _ in threads:
            tasks.put(stop)

        tasks.join()

        for thread in threads:
            thread.join()

    return [results.get() for _ in range(count)]


sorted(run_workers(range(5)))

# => [
#     ("ok", 0),
#     ("ok", 1),
#     ("ok", 4),
#     ("ok", 9),
#     ("ok", 16),
# ]


# -----------------------------------------------------------------------------
# 16.5 Queue shutdown, Python 3.13+
# -----------------------------------------------------------------------------

tasks = queue.Queue()

tasks.put(42)

tasks.shutdown()

tasks.get()                         # => 42

tasks.task_done()

tasks.join()


# tasks.get()                       # queue.ShutDown

# tasks.put(99)                     # queue.ShutDown


# Thread queue exception             queue.ShutDown
# Async queue exception              asyncio.QueueShutDown


# =============================================================================
# 17. DEADLOCKS AND CONCURRENCY HAZARDS
# =============================================================================

# -----------------------------------------------------------------------------
# 17.1 Self-deadlock
# -----------------------------------------------------------------------------

lock = threading.Lock()

# with lock:
#     with lock:
#         print("Never reached")


# A normal Lock is non-reentrant.


# -----------------------------------------------------------------------------
# 17.2 Circular lock dependencies
# -----------------------------------------------------------------------------

lock_a = threading.Lock()

lock_b = threading.Lock()


# Thread 1:
#
# with lock_a:
#     with lock_b:
#         ...


# Thread 2:
#
# with lock_b:
#     with lock_a:
#         ...


# Each thread may wait for the lock held by the other.


# -----------------------------------------------------------------------------
# 17.3 Consistent lock ordering
# -----------------------------------------------------------------------------

def operation_one():
    with lock_a:
        with lock_b:
            print("First operation")


def operation_two():
    with lock_a:
        with lock_b:
            print("Second operation")


# All participants acquire locks in the same global order.


# -----------------------------------------------------------------------------
# 17.4 Dynamic lock ordering
# -----------------------------------------------------------------------------

from contextlib import ExitStack


def use_resources(resources):
    unique = {
        id(resource.lock): resource.lock
        for resource in resources
    }

    with ExitStack() as stack:
        for identifier in sorted(unique):
            stack.enter_context(unique[identifier])

        # Perform protected operations.


# All relevant operations must follow the same ordering convention.


# -----------------------------------------------------------------------------
# 17.5 Other concurrency hazards
# -----------------------------------------------------------------------------

# Race condition
#     Correctness depends on uncontrolled execution order.
#
# Deadlock
#     Participants wait indefinitely for one another.
#
# Livelock
#     Participants keep reacting without completing work.
#
# Starvation
#     A participant repeatedly fails to obtain resources.
#
# Lost update
#     One writer overwrites another writer's change.
#
# Thread-pool exhaustion
#     Workers wait for jobs that cannot obtain a worker.
#
# Resource leak
#     Failed operations leave locks, connections or tasks alive.


# -----------------------------------------------------------------------------
# 17.6 Async deadlocks
# -----------------------------------------------------------------------------

# async def broken():
#     lock = asyncio.Lock()
#
#     async with lock:
#         async with lock:
#             pass


# asyncio.Lock is also non-reentrant.


# Avoid holding a lock while waiting for another operation
# that needs the same lock.


# =============================================================================
# 18. CONCURRENT.FUTURES
# =============================================================================

from concurrent.futures import (
    ThreadPoolExecutor,
    ProcessPoolExecutor,
    Future,
    wait,
    as_completed,
    FIRST_COMPLETED,
    FIRST_EXCEPTION,
    ALL_COMPLETED,
)

# -----------------------------------------------------------------------------
# 18.1 ThreadPoolExecutor
# -----------------------------------------------------------------------------

def square_number(number):
    return number * number


with ThreadPoolExecutor(max_workers=4) as executor:
    future = executor.submit(square_number, 12)

    result = future.result()

result                              # => 144


# -----------------------------------------------------------------------------
# 18.2 Future methods
# -----------------------------------------------------------------------------

with ThreadPoolExecutor(max_workers=2) as executor:
    future = executor.submit(square_number, 5)

    future.running()

    future.done()

    future.cancelled()

    future.result()                 # => 25

    future.exception()              # => None


# future.result(timeout=1) waits up to one second.
# A timeout leaves running work active.


# -----------------------------------------------------------------------------
# 18.3 map()
# -----------------------------------------------------------------------------

with ThreadPoolExecutor(max_workers=3) as executor:
    results = list(
        executor.map(square_number, range(6))
    )

results                             # => [0, 1, 4, 9, 16, 25]


# map() returns results in input order.


with ThreadPoolExecutor(max_workers=2) as executor:
    results = list(
        executor.map(pow, [2, 3, 4], [3, 2, 1])
    )

results                             # => [8, 9, 4]


# -----------------------------------------------------------------------------
# 18.4 buffersize, Python 3.14+
# -----------------------------------------------------------------------------

with ThreadPoolExecutor(max_workers=4) as executor:
    results = executor.map(
        square_number,
        range(100_000),
        buffersize=16,
    )

    first = next(results)

    second = next(results)


# buffersize limits submitted work whose results have not yet been yielded.
# Without it, map normally collects the input iterables eagerly.


# -----------------------------------------------------------------------------
# 18.5 Processing results as they complete
# -----------------------------------------------------------------------------

with ThreadPoolExecutor(max_workers=3) as executor:
    futures = {
        executor.submit(square_number, n): n
        for n in range(5)
    }

    for future in as_completed(futures):
        number = futures[future]

        print(number, future.result())


# Completion order can vary.


# -----------------------------------------------------------------------------
# 18.6 Propagating worker exceptions
# -----------------------------------------------------------------------------

def divide(a, b):
    return a / b


with ThreadPoolExecutor(max_workers=2) as executor:
    future = executor.submit(divide, 10, 0)

    try:
        future.result()
    except ZeroDivisionError:
        print("Worker failed")


# -----------------------------------------------------------------------------
# 18.7 Waiting for futures
# -----------------------------------------------------------------------------

with ThreadPoolExecutor(max_workers=3) as executor:
    futures = [
        executor.submit(square_number, n)
        for n in range(10)
    ]

    done, pending = wait(
        futures,
        return_when=FIRST_COMPLETED,
    )

    done, pending = wait(
        futures,
        return_when=ALL_COMPLETED,
    )

    len(done)                       # => 10

    len(pending)                    # => 0


# -----------------------------------------------------------------------------
# 18.8 Cancellation
# -----------------------------------------------------------------------------

gate = threading.Event()

with ThreadPoolExecutor(max_workers=1) as executor:
    first = executor.submit(gate.wait)

    second = executor.submit(square_number, 10)

    cancelled = second.cancel()

    gate.set()

    first.result()

    print(cancelled)


# Pending work can be cancelled.
# Running work normally cannot be stopped by Future.cancel().


# -----------------------------------------------------------------------------
# 18.9 Executor shutdown
# -----------------------------------------------------------------------------

executor = ThreadPoolExecutor(max_workers=4)

future = executor.submit(square_number, 9)

executor.shutdown(
    wait=True,
    cancel_futures=False,
)

future.result()                     # => 81


# executor.submit(square_number, 12)
# RuntimeError after shutdown


# shutdown(cancel_futures=True) cancels pending futures when possible.


# -----------------------------------------------------------------------------
# 18.10 Executor deadlock
# -----------------------------------------------------------------------------

# executor = ThreadPoolExecutor(max_workers=1)
#
# def parent():
#     child = executor.submit(square_number, 10)
#     return child.result()
#
# executor.submit(parent).result()


# The sole worker waits for a job that cannot start.


# -----------------------------------------------------------------------------
# 18.11 asyncio.Future versus concurrent.futures.Future
# -----------------------------------------------------------------------------

# asyncio.Future:
#
#     result = await future
#
# concurrent.futures.Future:
#
#     result = future.result()
#
# The second call can block the calling thread.


async def bridge():
    with ThreadPoolExecutor() as executor:
        future = executor.submit(square_number, 12)

        wrapped = asyncio.wrap_future(future)

        return await wrapped


asyncio.run(bridge())               # => 144


# =============================================================================
# 19. MULTIPROCESSING
# =============================================================================

import multiprocessing as mp

# Run multiprocessing examples from an importable Python file.
# Put process creation inside the __main__ guard.

# -----------------------------------------------------------------------------
# 19.1 Starting a process
# -----------------------------------------------------------------------------

def child_task(name):
    print("Hello", name)


def run_process():
    context = mp.get_context("spawn")

    process = context.Process(
        target=child_task,
        args=("Ada",),
    )

    process.start()

    process.join()

    print(process.exitcode)

    process.close()


# if __name__ == "__main__":
#     run_process()


# -----------------------------------------------------------------------------
# 19.2 Process isolation
# -----------------------------------------------------------------------------

shared_number = 0


def change_number():
    global shared_number

    shared_number = 100


def demonstrate_isolation():
    context = mp.get_context("spawn")

    process = context.Process(target=change_number)

    process.start()

    process.join()

    print(shared_number)            # 0 in the parent


# Ordinary Python objects live in separate process address spaces.


# -----------------------------------------------------------------------------
# 19.3 Process start methods
# -----------------------------------------------------------------------------

mp.get_all_start_methods()

mp.get_start_method()


# spawn
#     Starts a fresh interpreter.
#
# forkserver
#     Requests a process from a dedicated server process.
#
# fork
#     Creates a child from the existing process state.
#
# Python 3.14 no longer defaults to fork on any platform.
# forkserver is the default on supported POSIX platforms such as Linux.
# Windows and macOS normally use spawn.
#
# Availability varies by platform.


# -----------------------------------------------------------------------------
# 19.4 Multiprocessing queues
# -----------------------------------------------------------------------------

def produce_square(number, output):
    output.put(number * number)


def run_queue_example():
    context = mp.get_context("spawn")

    output = context.Queue()

    process = context.Process(
        target=produce_square,
        args=(12, output),
    )

    process.start()

    result = output.get(timeout=10)

    process.join()

    output.close()

    output.join_thread()

    return result


# run_queue_example()               # => 144


# Multiprocessing queues serialize transferred objects.
# Drain large queued results before joining the producing process.


# -----------------------------------------------------------------------------
# 19.5 Pipes
# -----------------------------------------------------------------------------

def send_value(connection):
    try:
        connection.send({"answer": 42})
    finally:
        connection.close()


def run_pipe_example():
    context = mp.get_context("spawn")

    receiver, sender = context.Pipe(duplex=False)

    process = context.Process(
        target=send_value,
        args=(sender,),
    )

    process.start()

    sender.close()

    try:
        result = receiver.recv()
    finally:
        receiver.close()

        process.join()

    return result


# run_pipe_example()
# => {"answer": 42}


# -----------------------------------------------------------------------------
# 19.6 Shared numeric values
# -----------------------------------------------------------------------------

def increment_shared(counter):
    with counter.get_lock():
        counter.value += 1


def run_shared_counter():
    context = mp.get_context("spawn")

    counter = context.Value("i", 0)

    processes = [
        context.Process(
            target=increment_shared,
            args=(counter,),
        )
        for _ in range(3)
    ]

    for process in processes:
        process.start()

    for process in processes:
        process.join()

        if process.exitcode != 0:
            raise RuntimeError("Worker failed")

        process.close()

    return counter.value


# run_shared_counter()              # => 3


# Separate synchronized reads and writes do not make += atomic.
# Acquire the lock around the complete update.


# -----------------------------------------------------------------------------
# 19.7 Shared arrays
# -----------------------------------------------------------------------------

context = mp.get_context("spawn")

numbers = context.Array("i", [1, 2, 3])

numbers[0] = 10

list(numbers)                       # => [10, 2, 3]


# -----------------------------------------------------------------------------
# 19.8 Manager objects
# -----------------------------------------------------------------------------

def run_manager_example():
    context = mp.get_context("spawn")

    with context.Manager() as manager:
        shared = manager.dict()

        shared["customer"] = "Ada"

        return dict(shared)


# A manager coordinates proxy objects through a separate process.
# Proxy operations involve communication overhead.


# -----------------------------------------------------------------------------
# 19.9 Shared memory
# -----------------------------------------------------------------------------

from multiprocessing import shared_memory


def shared_memory_example():
    block = shared_memory.SharedMemory(
        create=True,
        size=10,
    )

    try:
        block.buf[:5] = b"Hello"

        other = shared_memory.SharedMemory(
            name=block.name
        )

        try:
            return bytes(other.buf[:5])

        finally:
            other.close()

    finally:
        block.close()

        block.unlink()


# shared_memory_example()           # => b"Hello"


# Shared memory provides bytes accessible to multiple processes.
# Coordinate concurrent reads and writes explicitly.


# -----------------------------------------------------------------------------
# 19.10 ProcessPoolExecutor
# -----------------------------------------------------------------------------

def expensive_calculation(n):
    return sum(i * i for i in range(n))


def run_pool():
    context = mp.get_context("spawn")

    with ProcessPoolExecutor(
        max_workers=2,
        mp_context=context,
    ) as executor:
        return list(
            executor.map(
                expensive_calculation,
                [1000, 2000, 3000],
                chunksize=1,
            )
        )


# if __name__ == "__main__":
#     print(run_pool())


# Functions and arguments must be serializable.
# Prefer module-level functions.
# Avoid lambdas, nested functions and unpicklable resources.


# -----------------------------------------------------------------------------
# 19.11 chunksize and buffersize
# -----------------------------------------------------------------------------

def process_squares():
    context = mp.get_context("spawn")

    with ProcessPoolExecutor(
        max_workers=2,
        mp_context=context,
    ) as executor:
        return list(
            executor.map(
                square_number,
                range(6),
                chunksize=2,
                buffersize=2,
            )
        )


# => [0, 1, 4, 9, 16, 25]


# chunksize groups input items for process-pool submission.
# It has no effect in ThreadPoolExecutor.


# Python 3.14 adds:
#
# executor.terminate_workers()
# executor.kill_workers()
#
# These abruptly stop worker processes.
# Abrupt termination can interrupt cleanup or corrupt shared resources.


# =============================================================================
# 20. THE GIL, FREE-THREADED PYTHON AND MULTIPLE INTERPRETERS
# =============================================================================

import sys
import sysconfig

# -----------------------------------------------------------------------------
# 20.1 The Global Interpreter Lock
# -----------------------------------------------------------------------------

# In conventional GIL-enabled CPython, one thread normally executes
# Python bytecode at a time within an interpreter.
#
# Threads can overlap blocking operations.
# Native libraries may release the GIL during expensive operations.
#
# The GIL does not make compound application operations thread-safe.


# -----------------------------------------------------------------------------
# 20.2 Inspecting the interpreter
# -----------------------------------------------------------------------------

sys.implementation.name             # Typically "cpython"

sys.version

sys.version_info

sys.executable

sys.platform


# CPython-specific inspection:

if hasattr(sys, "_is_gil_enabled"):
    print(sys._is_gil_enabled())


sysconfig.get_config_var("Py_GIL_DISABLED")


# Build capability and current runtime state are distinct.
# Some extension modules can cause the GIL to become enabled.


# -----------------------------------------------------------------------------
# 20.3 Free-threaded CPython
# -----------------------------------------------------------------------------

# Optional free-threaded builds were introduced experimentally in 3.13.
# Python 3.14 provides officially supported free-threaded builds.
# The conventional GIL-enabled build remains the default.
#
# A suitable installed interpreter may be named python3.14t.
#
# Supported builds can use:
#
# python3.14t -X gil=0 app.py
# python3.14t -X gil=1 app.py


# -----------------------------------------------------------------------------
# 20.4 Thread-safe design remains necessary
# -----------------------------------------------------------------------------

class Inventory:
    def __init__(self, capacity):
        self.remaining = capacity
        self.lock = threading.Lock()

    def reserve(self):
        with self.lock:
            if self.remaining <= 0:
                return False

            self.remaining -= 1

            return True


inventory = Inventory(1)

with ThreadPoolExecutor(max_workers=2) as pool:
    results = list(
        pool.map(
            lambda _: inventory.reserve(),
            range(2),
        )
    )


sorted(results)                     # => [False, True]


# -----------------------------------------------------------------------------
# 20.5 InterpreterPoolExecutor, Python 3.14+
# -----------------------------------------------------------------------------

from concurrent.futures import InterpreterPoolExecutor


def run_interpreter_pool():
    with InterpreterPoolExecutor(max_workers=2) as executor:
        return list(
            executor.map(square_number, range(6))
        )


# From an importable module:
#
# run_interpreter_pool()
# => [0, 1, 4, 9, 16, 25]


# Each worker runs in its own interpreter.
# Interpreter state, imports and ordinary mutable objects are isolated.
# CPython interpreters used here have separate GILs.
# Arguments and results are serialized.


# -----------------------------------------------------------------------------
# 20.6 concurrent.interpreters, Python 3.14+
# -----------------------------------------------------------------------------

from concurrent import interpreters
from contextlib import closing


interpreters.get_current()

interpreters.get_main()

interpreters.list_all()


with closing(interpreters.create()) as other:
    other.exec("x = 40")

    other.exec("print(x + 2)")

# 42


# The x binding belongs to the other interpreter.


# -----------------------------------------------------------------------------
# 20.7 Execution model trade-offs
# -----------------------------------------------------------------------------

# asyncio:
#     Cooperative scheduling
#     Lightweight tasks
#     Blocking calls require care
#
# Threads:
#     Shared objects
#     Relatively inexpensive communication
#     Synchronization required
#
# Processes:
#     Stronger memory isolation
#     Serialization and startup costs
#     CPU parallelism
#
# Interpreter pools:
#     Isolated interpreter state
#     CPU parallelism within one process
#     Extension compatibility requirements


# =============================================================================
# 21. MEMORY MANAGEMENT AND REFERENCE COUNTING
# =============================================================================

# -----------------------------------------------------------------------------
# 21.1 Names refer to objects
# -----------------------------------------------------------------------------

a = [1, 2, 3]

b = a

c = b

a is b                              # => True

b is c                              # => True

del a

b                                   # => [1, 2, 3]

c                                   # => [1, 2, 3]


# del removes a binding or container entry.
# An object remains alive while reachable through strong references.


# -----------------------------------------------------------------------------
# 21.2 Reference counting in CPython
# -----------------------------------------------------------------------------

import sys

values = []

before = sys.getrefcount(values)

alias = values

after = sys.getrefcount(values)

after > before                      # Typically True in ordinary CPython

del alias


# getrefcount() itself normally introduces a temporary reference.
# Exact counts are implementation details.
# Free-threaded builds can use different reference-counting strategies.


# -----------------------------------------------------------------------------
# 21.3 Immortal objects
# -----------------------------------------------------------------------------

# CPython can mark certain objects as immortal.
# Their reference counts may be unusually large.
# Never infer program logic from exact reference counts.


# -----------------------------------------------------------------------------
# 21.4 Object identity and address reuse
# -----------------------------------------------------------------------------

first = object()

identifier = id(first)

del first

second = object()

id(second) == identifier            # Could be True or False


# Identity is unique among simultaneously live objects.
# Identifiers may be reused after an object dies.


# -----------------------------------------------------------------------------
# 21.5 References hidden inside containers
# -----------------------------------------------------------------------------

value = [1, 2, 3]

container = [value]

del value

container[0]                        # => [1, 2, 3]


# -----------------------------------------------------------------------------
# 21.6 Closures retain captured objects
# -----------------------------------------------------------------------------

def make_reader():
    data = bytearray(1_000_000)

    def read_first():
        return data[0]

    return read_first


reader = make_reader()

reader()                            # => 0

reader.__closure__[0].cell_contents
# The bytearray remains reachable.


# -----------------------------------------------------------------------------
# 21.7 Default arguments retain objects
# -----------------------------------------------------------------------------

def remember(value, history=[]):
    history.append(value)

    return history


remember(1)                         # => [1]

remember(2)                         # => [1, 2]

remember.__defaults__               # => ([1, 2],)


# -----------------------------------------------------------------------------
# 21.8 Exceptions and retained frames
# -----------------------------------------------------------------------------

# An exception can reference its traceback.
# A traceback can reference frames.
# Frames can reference large local variables.


import traceback

try:
    1 / 0
except ZeroDivisionError as error:
    summary = traceback.TracebackException.from_exception(error)


# Store a diagnostic summary when live frames are unnecessary.


# -----------------------------------------------------------------------------
# 21.9 Shallow object size
# -----------------------------------------------------------------------------

small = []

large = list(range(1000))

sys.getsizeof(small)

sys.getsizeof(large)


data = [bytearray(1_000_000)]

sys.getsizeof(data)

sys.getsizeof(data[0])


# getsizeof(data) reports the list's shallow size.
# Its referenced objects require separate accounting.


# -----------------------------------------------------------------------------
# 21.10 __sizeof__
# -----------------------------------------------------------------------------

class Packet:
    def __init__(self, data):
        self.data = data


packet = Packet(b"Hello")

packet.__sizeof__()

sys.getsizeof(packet)


# sys.getsizeof() calls __sizeof__ and may add GC-related overhead.
# It does not automatically traverse instance attributes.


# -----------------------------------------------------------------------------
# 21.11 Approximate deep size for selected containers
# -----------------------------------------------------------------------------

def deep_size(obj, seen=None):
    if seen is None:
        seen = set()

    identifier = id(obj)

    if identifier in seen:
        return 0

    seen.add(identifier)

    total = sys.getsizeof(obj)

    if isinstance(obj, dict):
        total += sum(
            deep_size(key, seen) + deep_size(value, seen)
            for key, value in obj.items()
        )

    elif isinstance(obj, (list, tuple, set, frozenset)):
        total += sum(
            deep_size(item, seen)
            for item in obj
        )

    return total


shared = [1, 2, 3]

deep_size([shared, shared])


# This handles cycles and shared references among the listed containers.
# It is an approximation, not a universal memory profiler.


# =============================================================================
# 22. GARBAGE COLLECTION
# =============================================================================

import gc

# -----------------------------------------------------------------------------
# 22.1 Reference cycles
# -----------------------------------------------------------------------------

a = []

a.append(a)

a[0] is a                           # => True

del a


# A reference cycle can remain after external references disappear.
# CPython's cyclic garbage collector can reclaim unreachable cycles.


# -----------------------------------------------------------------------------
# 22.2 Cycles between objects
# -----------------------------------------------------------------------------

class Node:
    def __init__(self, name):
        self.name = name
        self.other = None


first = Node("A")

second = Node("B")

first.other = second

second.other = first

del first
del second

collected = gc.collect()


# gc.collect() returns a count.
# Other unreachable objects may be collected in the same call.


# -----------------------------------------------------------------------------
# 22.3 Garbage collector controls
# -----------------------------------------------------------------------------

gc.isenabled()

gc.get_count()

gc.get_threshold()

gc.get_stats()


gc.is_tracked([])

gc.is_tracked(42)                   # Typically False in CPython


# Inspect actual interpreter behavior.
# Collection thresholds and generation details can change between releases.


# -----------------------------------------------------------------------------
# 22.4 Temporarily disabling automatic cyclic collection
# -----------------------------------------------------------------------------

was_enabled = gc.isenabled()

gc.disable()

try:
    values = [list(range(10)) for _ in range(100)]
finally:
    if was_enabled:
        gc.enable()


# Disabling cyclic GC does not disable CPython reference counting.
# Avoid changing collector settings without measurements.


# -----------------------------------------------------------------------------
# 22.5 Inspecting relationships
# -----------------------------------------------------------------------------

obj = {"numbers": [1, 2, 3]}

gc.get_referents(obj)

# gc.get_referrers(obj)


# Debugging and introspection can create additional references.


# -----------------------------------------------------------------------------
# 22.6 __del__ and resource cleanup
# -----------------------------------------------------------------------------

class Example:
    def __del__(self):
        print("Finalized")


# Finalization timing depends on object reachability and implementation.
# Exceptions from __del__ cannot propagate normally to the caller.
# Interpreter shutdown complicates finalization.


# Prefer explicit context management for critical resources.

# with open("data.txt", encoding="utf-8") as file:
#     ...


# -----------------------------------------------------------------------------
# 22.7 gc.freeze()
# -----------------------------------------------------------------------------

# gc.freeze()
# gc.get_freeze_count()
# gc.unfreeze()


# Advanced CPython facilities for specialized memory-management scenarios.
# Usually unnecessary in ordinary applications.


# =============================================================================
# 23. WEAK REFERENCES
# =============================================================================

import weakref

# -----------------------------------------------------------------------------
# 23.1 Strong references
# -----------------------------------------------------------------------------

class Customer:
    def __init__(self, name):
        self.name = name


customer = Customer("Ada")

alias = customer

del customer

alias.name                          # => "Ada"


# -----------------------------------------------------------------------------
# 23.2 weakref.ref
# -----------------------------------------------------------------------------

customer = Customer("Ada")

reference = weakref.ref(customer)

reference() is customer             # => True

reference().name                    # => "Ada"

del customer

gc.collect()

reference()                         # => None once reclaimed


# A weak reference does not keep the referenced object alive.


# -----------------------------------------------------------------------------
# 23.3 Safe weak-reference access
# -----------------------------------------------------------------------------

customer = Customer("Ada")

reference = weakref.ref(customer)

obj = reference()

if obj is not None:
    print(obj.name)


# Retrieve a strong reference once, then use it.


# -----------------------------------------------------------------------------
# 23.4 Weak-reference callbacks
# -----------------------------------------------------------------------------

def removed(reference):
    print("Object reclaimed")


customer = Customer("Ada")

reference = weakref.ref(customer, removed)

del customer

gc.collect()


# Keep the weak reference itself alive if its callback matters.


# -----------------------------------------------------------------------------
# 23.5 weakref.proxy
# -----------------------------------------------------------------------------

customer = Customer("Lin")

proxy = weakref.proxy(customer)

proxy.name                          # => "Lin"

del customer

gc.collect()

# proxy.name                        # ReferenceError after reclamation


# -----------------------------------------------------------------------------
# 23.6 WeakValueDictionary
# -----------------------------------------------------------------------------

cache = weakref.WeakValueDictionary()

customer = Customer("Ada")

cache["Ada"] = customer

"Ada" in cache                      # => True

del customer

gc.collect()

"Ada" in cache                      # => False once reclaimed


# -----------------------------------------------------------------------------
# 23.7 WeakKeyDictionary
# -----------------------------------------------------------------------------

metadata = weakref.WeakKeyDictionary()

customer = Customer("Ada")

metadata[customer] = {"visits": 3}

metadata[customer]                  # => {"visits": 3}

del customer

gc.collect()

len(metadata)                       # => 0 once reclaimed


# Ensure the stored value does not itself strongly retain the key.


# -----------------------------------------------------------------------------
# 23.8 WeakSet
# -----------------------------------------------------------------------------

active = weakref.WeakSet()

customer = Customer("Ada")

active.add(customer)

len(active)                         # => 1

del customer

gc.collect()

len(active)                         # => 0 once reclaimed


# -----------------------------------------------------------------------------
# 23.9 WeakMethod
# -----------------------------------------------------------------------------

class Listener:
    def receive(self):
        return "Received"


listener = Listener()

method = weakref.WeakMethod(listener.receive)

bound = method()

if bound is not None:
    bound()                         # => "Received"


# A bound method object can be temporary.
# WeakMethod tracks the instance and underlying function appropriately.


# -----------------------------------------------------------------------------
# 23.10 weakref.finalize
# -----------------------------------------------------------------------------

customer = Customer("Ada")

finalizer = weakref.finalize(
    customer,
    print,
    "Customer released",
)

finalizer.alive                     # => True

finalizer()                         # Customer released

finalizer.alive                     # => False

finalizer()                         # No second callback


# Avoid passing callbacks that retain the target object.


# -----------------------------------------------------------------------------
# 23.11 Which objects support weak references?
# -----------------------------------------------------------------------------

# weakref.ref(42)                   # TypeError
# weakref.ref("hello")              # TypeError
# weakref.ref([])                   # TypeError
# weakref.ref({})                   # TypeError


class SupportedList(list):
    pass


values = SupportedList([1, 2])

weakref.ref(values)


# -----------------------------------------------------------------------------
# 23.12 __slots__ and weak references
# -----------------------------------------------------------------------------

class Slotted:
    __slots__ = ("name",)


class WeakSlotted:
    __slots__ = ("name", "__weakref__")


plain = Slotted()

supported = WeakSlotted()

# weakref.ref(plain)                # TypeError

weakref.ref(supported)


from dataclasses import dataclass


@dataclass(slots=True, weakref_slot=True)
class Product:
    name: str


product = Product("Book")

weakref.ref(product)


# =============================================================================
# 24. PYTHON INTERNALS AND BYTECODE
# =============================================================================

# -----------------------------------------------------------------------------
# 24.1 Source code, syntax trees and bytecode
# -----------------------------------------------------------------------------

import ast
import dis

source = "x = 2 + 3"

tree = ast.parse(source)

code = compile(tree, "<example>", "exec")

namespace = {}

exec(code, namespace)

namespace["x"]                      # => 5


# Typical CPython execution:
#
# Source text
#     -> Tokens
#     -> Abstract syntax tree
#     -> Compiled code object
#     -> Interpreter execution


# -----------------------------------------------------------------------------
# 24.2 Tokenization
# -----------------------------------------------------------------------------

import tokenize
import io

source = "total = price * 3\n"

tokens = tokenize.generate_tokens(
    io.StringIO(source).readline
)

for token in tokens:
    print(
        tokenize.tok_name[token.type],
        repr(token.string),
    )

# NAME 'total'
# OP '='
# NAME 'price'
# OP '*'
# NUMBER '3'
# NEWLINE '\n'
# ENDMARKER ''


# -----------------------------------------------------------------------------
# 24.3 Examining a function's code object
# -----------------------------------------------------------------------------

def add(a, b):
    return a + b


code = add.__code__

code.co_name                        # => "add"

code.co_argcount                    # => 2

code.co_posonlyargcount             # => 0

code.co_kwonlyargcount              # => 0

code.co_varnames                    # => ("a", "b")

code.co_consts

code.co_names

code.co_freevars

code.co_cellvars

code.co_filename

code.co_firstlineno

code.co_flags

code.co_stacksize

code.co_code                        # Raw implementation-specific bytecode


# -----------------------------------------------------------------------------
# 24.4 disassembly
# -----------------------------------------------------------------------------

dis.dis(add)


# Example instruction names observed on CPython 3.14:
#
# RESUME
# LOAD_FAST_BORROW_LOAD_FAST_BORROW
# BINARY_OP
# RETURN_VALUE
#
# Exact instructions can change between CPython releases and builds.


# -----------------------------------------------------------------------------
# 24.5 Inspecting instructions programmatically
# -----------------------------------------------------------------------------

for instruction in dis.get_instructions(add):
    print(
        instruction.opname,
        instruction.argrepr,
    )


bytecode = dis.Bytecode(add)

print(bytecode.dis())


# -----------------------------------------------------------------------------
# 24.6 Constant folding
# -----------------------------------------------------------------------------

def constant():
    return 2 + 3 * 4


constant()                          # => 14

dis.dis(constant)


# CPython may replace constant expressions with their computed values.


def dynamic(x):
    return x + 3 * 4


dis.dis(dynamic)


# -----------------------------------------------------------------------------
# 24.7 Local, global and closure variables
# -----------------------------------------------------------------------------

GLOBAL_VALUE = 100


def outer(x):
    local_value = 10

    def inner(y):
        return GLOBAL_VALUE + local_value + x + y

    return inner


function = outer(5)

function(2)                         # => 117

function.__code__.co_freevars

outer.__code__.co_cellvars

function.__globals__["GLOBAL_VALUE"]
# => 100

function.__closure__


dis.dis(function)


# -----------------------------------------------------------------------------
# 24.8 Frames
# -----------------------------------------------------------------------------

import inspect


def show_frame(value):
    frame = inspect.currentframe()

    try:
        if frame is not None:
            print(frame.f_code.co_name)

            print(frame.f_locals["value"])

    finally:
        del frame


show_frame(42)

# show_frame
# 42


# Avoid retaining frame objects unnecessarily.


# -----------------------------------------------------------------------------
# 24.9 Adaptive specialization
# -----------------------------------------------------------------------------

def multiply(a, b):
    return a * b


for _ in range(10_000):
    multiply(2, 3)


dis.dis(
    multiply,
    adaptive=True,
    show_caches=True,
)


# CPython can specialize frequently executed operations.
# Exact specialization choices are implementation details.


# -----------------------------------------------------------------------------
# 24.10 Compiled module caches
# -----------------------------------------------------------------------------

import importlib.util

importlib.util.cache_from_source("example.py")

# Example:
#
# "__pycache__/example.cpython-314.pyc"


# Imported source modules may have compiled bytecode cached in .pyc files.
# The cache primarily avoids recompilation on later imports.


# python -B app.py
#
# Prevents writing new bytecode cache files.


# -----------------------------------------------------------------------------
# 24.11 Python 3.14 deferred annotations
# -----------------------------------------------------------------------------

import annotationlib


def convert(value: Later) -> Later:
    return value


class Later:
    pass


annotationlib.get_annotations(convert)

# => {"value": Later, "return": Later}


annotationlib.get_annotations(
    convert,
    format=annotationlib.Format.STRING,
)


# Python 3.14 normally evaluates annotations lazily.
# Accessing annotation values can execute annotation expressions.
# Take care when introspecting untrusted definitions.


# =============================================================================
# 25. MEASURING EXECUTION TIME
# =============================================================================

import timeit

# -----------------------------------------------------------------------------
# 25.1 perf_counter()
# -----------------------------------------------------------------------------

start = time.perf_counter()

result = sum(range(1_000_000))

elapsed = time.perf_counter() - start

print(f"{elapsed:.6f} seconds")


# -----------------------------------------------------------------------------
# 25.2 Nanosecond measurements
# -----------------------------------------------------------------------------

start = time.perf_counter_ns()

result = sum(range(1000))

elapsed = time.perf_counter_ns() - start

print(elapsed)


# A nanosecond integer representation does not guarantee nanosecond accuracy.


# -----------------------------------------------------------------------------
# 25.3 Wall time versus CPU time
# -----------------------------------------------------------------------------

wall_start = time.perf_counter()

cpu_start = time.process_time()

time.sleep(0.1)

wall_elapsed = time.perf_counter() - wall_start

cpu_elapsed = time.process_time() - cpu_start


# The sleep contributes to elapsed wall time.
# The sleeping thread consumes little CPU during the wait.


# -----------------------------------------------------------------------------
# 25.4 timeit
# -----------------------------------------------------------------------------

timeit.timeit(
    "sum(range(100))",
    number=10_000,
)


timeit.timeit(
    lambda: sum(range(100)),
    number=10_000,
)


# Returns total elapsed seconds for the requested repetitions.


# -----------------------------------------------------------------------------
# 25.5 Avoid measuring setup unnecessarily
# -----------------------------------------------------------------------------

numbers = list(range(1000))

timeit.timeit(
    "sum(numbers)",
    globals={"numbers": numbers},
    number=10_000,
)


timeit.timeit(
    "sum(numbers)",
    setup="numbers = list(range(1000))",
    number=10_000,
)


# -----------------------------------------------------------------------------
# 25.6 Repeated measurements
# -----------------------------------------------------------------------------

measurements = timeit.repeat(
    "sum(range(1000))",
    repeat=5,
    number=1000,
)

best = min(measurements)

per_call = best / 1000


# Inspect the full distribution.
# A minimum can approximate an uncontended lower bound.


# -----------------------------------------------------------------------------
# 25.7 Automatic repetition counts
# -----------------------------------------------------------------------------

timer = timeit.Timer(
    "sum(range(1000))"
)

loops, elapsed = timer.autorange()

seconds_per_loop = elapsed / loops


# -----------------------------------------------------------------------------
# 25.8 A meaningful comparison
# -----------------------------------------------------------------------------

numbers = list(range(100_000))

number_set = set(numbers)

target = 99_999


list_times = timeit.repeat(
    lambda: target in numbers,
    number=100,
    repeat=5,
)


set_times = timeit.repeat(
    lambda: target in number_set,
    number=100,
    repeat=5,
)


print(min(list_times))

print(min(set_times))


# This compares membership after construction.
# Include construction costs when your application rebuilds the set.


# -----------------------------------------------------------------------------
# 25.9 Garbage collection during timeit
# -----------------------------------------------------------------------------

# timeit temporarily disables cyclic garbage collection by default.

timeit.timeit(
    "items = [list(range(5)) for _ in range(100)]",
    setup="import gc\ngc.enable()",
    number=100,
)


# =============================================================================
# 26. PROFILING CPU AND MEMORY USAGE
# =============================================================================

# -----------------------------------------------------------------------------
# 26.1 cProfile
# -----------------------------------------------------------------------------

import cProfile
import pstats


def calculate(n):
    return sum(i * i for i in range(n))


def workload():
    return [
        calculate(1000)
        for _ in range(100)
    ]


profiler = cProfile.Profile()

profiler.enable()

workload()

profiler.disable()


stats = pstats.Stats(profiler)

stats.strip_dirs()

stats.sort_stats("cumulative")

stats.print_stats(10)


# Typical columns:
#
# ncalls       Call count
# tottime      Time spent directly in the function
# cumtime      Time including called functions
# percall      Average time per call


# -----------------------------------------------------------------------------
# 26.2 Profiling from the terminal
# -----------------------------------------------------------------------------

# python -m cProfile app.py
#
# python -m cProfile -s cumulative app.py
#
# python -m cProfile -o profile.stats app.py
#
# python -m pstats profile.stats


# -----------------------------------------------------------------------------
# 26.3 tracemalloc
# -----------------------------------------------------------------------------

import tracemalloc

tracemalloc.start()

data = [bytearray(1000) for _ in range(1000)]

current, peak = tracemalloc.get_traced_memory()

print("Current", current)

print("Peak", peak)

tracemalloc.stop()


# tracemalloc tracks Python-managed allocations.
# It does not necessarily capture every native allocation or total process RSS.


# -----------------------------------------------------------------------------
# 26.4 Comparing memory snapshots
# -----------------------------------------------------------------------------

tracemalloc.start(10)

before = tracemalloc.take_snapshot()

data = [
    bytearray(1024)
    for _ in range(1000)
]

after = tracemalloc.take_snapshot()

differences = after.compare_to(before, "lineno")

for difference in differences[:5]:
    print(difference)

tracemalloc.stop()


# -----------------------------------------------------------------------------
# 26.5 Resetting peak measurements
# -----------------------------------------------------------------------------

tracemalloc.start()

first = [0] * 100_000

first_current, first_peak = tracemalloc.get_traced_memory()

del first

tracemalloc.reset_peak()

second = [0] * 100

second_current, second_peak = tracemalloc.get_traced_memory()

tracemalloc.stop()


# -----------------------------------------------------------------------------
# 26.6 A common memory retention bug
# -----------------------------------------------------------------------------

history = []


def record(data):
    history.append(data)


# Calling record() indefinitely keeps every previous object alive.


from collections import deque

bounded_history = deque(maxlen=100)


def record_limited(data):
    bounded_history.append(data)


# The oldest entry is discarded when the deque exceeds its capacity.


# =============================================================================
# 27. OPTIMIZATION, ALGORITHMS AND CACHING
# =============================================================================

# -----------------------------------------------------------------------------
# 27.1 Time complexity
# -----------------------------------------------------------------------------

# O(1)             Constant
# O(log n)         Logarithmic
# O(n)             Linear
# O(n log n)       Efficient comparison sorting
# O(n²)            Quadratic
# O(2^n)           Exponential
# O(n!)            Factorial


# -----------------------------------------------------------------------------
# 27.2 Quadratic duplicate detection
# -----------------------------------------------------------------------------

def duplicates_slow(values):
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if values[i] == values[j]:
                return True

    return False


# Worst-case O(n²).


# -----------------------------------------------------------------------------
# 27.3 Linear expected-time duplicate detection
# -----------------------------------------------------------------------------

def duplicates_fast(values):
    seen = set()

    for value in values:
        if value in seen:
            return True

        seen.add(value)

    return False


# Expected O(n) time for ordinary hashable values.
# O(n) additional space.


# -----------------------------------------------------------------------------
# 27.4 Avoid repeated list-front removals
# -----------------------------------------------------------------------------

items = list(range(1000))

# while items:
#     items.pop(0)


items = deque(range(1000))

while items:
    items.popleft()


# list.pop(0) shifts remaining elements.
# deque.popleft() supports efficient removal from the front.


# -----------------------------------------------------------------------------
# 27.5 Membership lookup
# -----------------------------------------------------------------------------

allowed = {"A1", "A2", "A3"}

"A2" in allowed                     # Expected O(1)


# -----------------------------------------------------------------------------
# 27.6 Sorting versus selecting
# -----------------------------------------------------------------------------

import heapq

numbers = [10, 3, 8, 1, 12, 4]

min(numbers)                        # => 1

max(numbers)                        # => 12

heapq.nsmallest(3, numbers)         # => [1, 3, 4]

heapq.nlargest(2, numbers)          # => [12, 10]


# Python 3.14 adds public max-heap operations.

heap = [3, 1, 7, 2]

heapq.heapify_max(heap)

heapq.heappop_max(heap)             # => 7

heapq.heappush_max(heap, 10)

heap[0]                             # => 10


# -----------------------------------------------------------------------------
# 27.7 Avoid unnecessary intermediate collections
# -----------------------------------------------------------------------------

total = sum(
    [number * number for number in range(100_000)]
)

total = sum(
    number * number for number in range(100_000)
)


# Generator expressions can reduce peak memory.
# Speed differences depend on the workload.


# -----------------------------------------------------------------------------
# 27.8 String construction
# -----------------------------------------------------------------------------

words = ["Python", "is", "powerful"]

" ".join(words)
# => "Python is powerful"


# -----------------------------------------------------------------------------
# 27.9 Pure-function caching
# -----------------------------------------------------------------------------

from functools import cache, lru_cache, cached_property


@cache
def fibonacci(n):
    if n < 0:
        raise ValueError("Expected a nonnegative integer")

    if n < 2:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


fibonacci(10)                       # => 55

fibonacci(30)                       # => 832040


fibonacci.cache_info()

fibonacci.cache_parameters()

fibonacci.cache_clear()


# @cache is an unbounded memoization cache.
# Arguments must be hashable.


# -----------------------------------------------------------------------------
# 27.10 Bounded caches
# -----------------------------------------------------------------------------

@lru_cache(maxsize=128)
def normalize_name(name):
    return name.strip().casefold()


normalize_name(" Ada ")             # => "ada"

normalize_name(" Ada ")             # Cache hit


normalize_name.cache_info()

normalize_name.cache_clear()


# Least recently used entries are evicted when the cache fills.


# -----------------------------------------------------------------------------
# 27.11 typed=True
# -----------------------------------------------------------------------------

@lru_cache(maxsize=32, typed=True)
def describe(value):
    return type(value).__name__


describe(1)                         # => "int"

describe(1.0)                       # => "float"

describe(True)                      # => "bool"


# typed=True distinguishes immediate argument types.


# -----------------------------------------------------------------------------
# 27.12 Cache hazards
# -----------------------------------------------------------------------------

@cache
def get_list():
    return []


first = get_list()

first.append(42)

second = get_list()

second                              # => [42]

first is second                     # => True


# Cached mutable return values are shared.


# Avoid directly caching coroutine objects with @cache.

# @cache
# async def fetch():
#     return 42
#
# A later call can receive an already-awaited coroutine.


# lru_cache protects its internal data structure across threads.
# Concurrent misses can still execute the wrapped function multiple times.


# -----------------------------------------------------------------------------
# 27.13 cached_property
# -----------------------------------------------------------------------------

class Report:
    def __init__(self, values):
        self.values = tuple(values)

    @cached_property
    def total(self):
        print("Calculating")

        return sum(self.values)


report = Report([10, 20, 30])

report.total                        # Calculates, then returns 60

report.total                        # => 60

del report.total

report.total                        # Calculates again


# cached_property normally requires a writable instance __dict__.
# Concurrent first access can run the calculation more than once.


# -----------------------------------------------------------------------------
# 27.14 Lazy initialization
# -----------------------------------------------------------------------------

class SearchEngine:
    def __init__(self, words):
        self.words = tuple(words)

    @cached_property
    def index(self):
        return {
            word: position
            for position, word in enumerate(self.words)
        }


engine = SearchEngine(["Python", "SQL", "Linux"])

engine.index["SQL"]                 # => 1


# -----------------------------------------------------------------------------
# 27.15 Algorithmic improvement beats micro-optimization
# -----------------------------------------------------------------------------

def sum_to_n(n):
    return sum(range(1, n + 1))


def sum_to_n_formula(n):
    if n < 0:
        raise ValueError("Expected a nonnegative integer")

    return n * (n + 1) // 2


sum_to_n(100)                       # => 5050

sum_to_n_formula(100)               # => 5050


# The formula uses a fixed number of arithmetic operations.
# Huge integer arithmetic still depends on operand size.


# =============================================================================
# 28. VIRTUAL ENVIRONMENTS AND DEPENDENCIES
# =============================================================================

# Terminal commands in this section are written as comments.

# -----------------------------------------------------------------------------
# 28.1 Inspect the interpreter
# -----------------------------------------------------------------------------

# python --version
#
# python -c "import sys; print(sys.executable)"
#
# python -m pip --version


import sys

sys.executable

sys.prefix

sys.base_prefix

sys.prefix != sys.base_prefix
# Usually True inside a standard virtual environment.


# -----------------------------------------------------------------------------
# 28.2 Create a virtual environment
# -----------------------------------------------------------------------------

# Linux and macOS:
#
# python3.14 -m venv .venv


# Windows:
#
# py -3.14 -m venv .venv


# -----------------------------------------------------------------------------
# 28.3 Activate it
# -----------------------------------------------------------------------------

# Linux and macOS:
#
# source .venv/bin/activate


# Windows PowerShell:
#
# .venv\Scripts\Activate.ps1


# Windows Command Prompt:
#
# .venv\Scripts\activate.bat


# Deactivate:
#
# deactivate


# -----------------------------------------------------------------------------
# 28.4 Activation is optional
# -----------------------------------------------------------------------------

# Linux and macOS:
#
# .venv/bin/python -m pip list
# .venv/bin/python app.py


# Windows:
#
# .venv\Scripts\python.exe -m pip list
# .venv\Scripts\python.exe app.py


# -----------------------------------------------------------------------------
# 28.5 Installing packages
# -----------------------------------------------------------------------------

# python -m pip install requests
#
# python -m pip install "requests>=2,<3"
#
# python -m pip install --upgrade requests
#
# python -m pip uninstall requests


# Using python -m pip selects pip associated with that interpreter.


# -----------------------------------------------------------------------------
# 28.6 Inspecting dependencies
# -----------------------------------------------------------------------------

# python -m pip list
#
# python -m pip show requests
#
# python -m pip check
#
# python -m pip list --outdated


# -----------------------------------------------------------------------------
# 28.7 Requirement specifiers
# -----------------------------------------------------------------------------

# example==1.2.3          Exactly version 1.2.3
# example!=1.2.3          Exclude version 1.2.3
# example>=1.2            At least 1.2
# example<2               Earlier than 2
# example>=1.2,<2         Within the specified interval
# example~=1.4.5          Compatible release, >=1.4.5 and ==1.4.*
# example~=1.4            Compatible release, >=1.4 and ==1.*


# -----------------------------------------------------------------------------
# 28.8 requirements.txt
# -----------------------------------------------------------------------------

# Example file contents:
#
# requests>=2,<3
# httpx>=0.28,<1


# Install:
#
# python -m pip install -r requirements.txt


# Snapshot installed versions:
#
# python -m pip freeze > requirements.txt


# pip freeze records installed distributions.
# It is not a complete cross-platform dependency-locking strategy.


# -----------------------------------------------------------------------------
# 28.9 Inspecting package metadata
# -----------------------------------------------------------------------------

from importlib import metadata

# metadata.version("requests")
#
# metadata.requires("requests")
#
# metadata.metadata("requests")["Summary"]


for distribution in metadata.distributions():
    name = distribution.metadata["Name"]

    version = distribution.version


# -----------------------------------------------------------------------------
# 28.10 Optional imports
# -----------------------------------------------------------------------------

import importlib.util

available = importlib.util.find_spec("requests") is not None


# A discoverable module may still fail when imported.

try:
    import requests
except ModuleNotFoundError as error:
    if error.name != "requests":
        raise

    requests = None


# Avoid suppressing unrelated missing dependencies.


# =============================================================================
# 29. PACKAGES AND PYPROJECT.TOML
# =============================================================================

# -----------------------------------------------------------------------------
# 29.1 Project layout
# -----------------------------------------------------------------------------

# observatory-project/
# |
# +-- pyproject.toml
# +-- README.md
# +-- src/
# |   +-- observatory/
# |       +-- __init__.py
# |       +-- __main__.py
# |       +-- cli.py
# |       +-- models.py
# |       +-- pricing.py
# |       +-- database.py
# |
# +-- tests/
#     +-- test_pricing.py
#     +-- test_database.py
#     +-- test_cli.py


# -----------------------------------------------------------------------------
# 29.2 pyproject.toml
# -----------------------------------------------------------------------------

# TOML file contents:
#
# [build-system]
# requires = ["setuptools>=77"]
# build-backend = "setuptools.build_meta"
#
# [project]
# name = "example-observatory"
# version = "0.1.0"
# description = "An observatory booking application"
# readme = "README.md"
# requires-python = ">=3.14"
# dependencies = []
#
# [project.optional-dependencies]
# dev = ["pytest", "ruff", "mypy", "build"]
#
# [project.scripts]
# observatory = "observatory.cli:main"
#
# [tool.setuptools.packages.find]
# where = ["src"]


# -----------------------------------------------------------------------------
# 29.3 pyproject.toml sections
# -----------------------------------------------------------------------------

# [build-system]
#     Packages needed to build the project.
#
# [project]
#     Distribution metadata and runtime dependencies.
#
# [project.optional-dependencies]
#     Optional dependency groups exposed as extras.
#
# [project.scripts]
#     Installed command-line entry points.
#
# [tool.*]
#     Configuration for individual development tools.


# -----------------------------------------------------------------------------
# 29.4 Package entry points
# -----------------------------------------------------------------------------

# src/observatory/cli.py

def main(argv=None):
    print("Observatory booking system")

    return 0


# src/observatory/__main__.py
#
# from .cli import main
#
# raise SystemExit(main())


# Terminal after installation:
#
# python -m observatory
#
# observatory


# -----------------------------------------------------------------------------
# 29.5 Editable installation
# -----------------------------------------------------------------------------

# python -m pip install -e .
#
# python -m pip install -e ".[dev]"


# Editable installations facilitate local development.
# Some metadata or compiled-extension changes can require reinstallation.


# -----------------------------------------------------------------------------
# 29.6 Building distributions
# -----------------------------------------------------------------------------

# python -m pip install build
#
# python -m build


# Typical output:
#
# dist/
#     example_observatory-0.1.0-py3-none-any.whl
#     example_observatory-0.1.0.tar.gz


# Wheel                 Installable built distribution
# Source distribution   Source archive used to build the project


# -----------------------------------------------------------------------------
# 29.7 Testing a built wheel
# -----------------------------------------------------------------------------

# python -m venv .wheel-test
#
# .wheel-test/bin/python -m pip install dist/example_observatory-0.1.0-py3-none-any.whl


# Run the installed application's tests outside the source directory.
# This can reveal missing package files and accidental local imports.


# -----------------------------------------------------------------------------
# 29.8 Package resources
# -----------------------------------------------------------------------------

from importlib.resources import files, as_file


# resource = files("observatory").joinpath("data", "layout.json")
#
# text = resource.read_text(encoding="utf-8")
#
# with as_file(resource) as path:
#     print(path)


# Package resources may live inside nonstandard import locations.
# Include required data files in the distribution configuration.


# -----------------------------------------------------------------------------
# 29.9 Reading TOML
# -----------------------------------------------------------------------------

import tomllib

text = """
[application]
name = "Observatory"
port = 8000
debug = false
"""

settings = tomllib.loads(text)

settings["application"]["name"]     # => "Observatory"

settings["application"]["port"]     # => 8000


# with open("pyproject.toml", "rb") as file:
#     settings = tomllib.load(file)


# tomllib reads TOML.
# Writing TOML requires another approach.


# =============================================================================
# 30. TYPE CHECKING, FORMATTING AND LINTING
# =============================================================================

# -----------------------------------------------------------------------------
# 30.1 Runtime versus static type checking
# -----------------------------------------------------------------------------

def double(value: int) -> int:
    return value * 2


double(3)                           # => 6

double("A")                         # => "AA" at runtime

# A static type checker should report the invalid argument.


# -----------------------------------------------------------------------------
# 30.2 Explicit optional values
# -----------------------------------------------------------------------------

def find_customer(
    customers: dict[int, str],
    number: int,
) -> str | None:
    return customers.get(number)


customer = find_customer({1: "Ada"}, 2)


if customer is not None:
    print(customer.upper())


# -----------------------------------------------------------------------------
# 30.3 Any versus object
# -----------------------------------------------------------------------------

from typing import Any


def unsafe(value: Any):
    return value.upper()


def safe(value: object) -> str:
    if isinstance(value, str):
        return value.upper()

    raise TypeError("Expected a string")


# Any suppresses many static checks.
# object generally requires narrowing before type-specific operations.


# -----------------------------------------------------------------------------
# 30.4 Generic functions
# -----------------------------------------------------------------------------

from collections.abc import Iterable, Sequence


def first[T](values: Sequence[T]) -> T:
    if not values:
        raise ValueError("Empty sequence")

    return values[0]


first([1, 2, 3])                    # => 1

first(["A", "B"])                   # => "A"


# -----------------------------------------------------------------------------
# 30.5 Protocols
# -----------------------------------------------------------------------------

from typing import Protocol


class PriceProvider(Protocol):
    def price_for(self, kind: str) -> int:
        ...


class FixedPrices:
    def price_for(self, kind: str) -> int:
        return {"adult": 1250, "child": 750}[kind]


def calculate_total(
    provider: PriceProvider,
    kind: str,
    quantity: int,
) -> int:
    return provider.price_for(kind) * quantity


calculate_total(FixedPrices(), "adult", 3)
# => 3750


# -----------------------------------------------------------------------------
# 30.6 TypedDict
# -----------------------------------------------------------------------------

from typing import TypedDict, NotRequired


class CustomerRecord(TypedDict):
    name: str
    age: int
    email: NotRequired[str]


record: CustomerRecord = {
    "name": "Ada",
    "age": 30,
}


type(record)                        # => dict


# TypedDict does not validate external data automatically.


# -----------------------------------------------------------------------------
# 30.7 Literal and exhaustive matching
# -----------------------------------------------------------------------------

from typing import Literal, assert_never

type TicketKind = Literal["adult", "child"]


def price(kind: TicketKind) -> int:
    match kind:
        case "adult":
            return 1250

        case "child":
            return 750

        case _:
            assert_never(kind)


# Static checkers can report an unhandled added Literal alternative.


# -----------------------------------------------------------------------------
# 30.8 Type narrowing with TypeGuard and TypeIs
# -----------------------------------------------------------------------------

from typing import TypeGuard, TypeIs


def is_string_list(values: list[object]) -> TypeGuard[list[str]]:
    return all(isinstance(value, str) for value in values)


def is_string(value: object) -> TypeIs[str]:
    return isinstance(value, str)


def process(value: str | int):
    if is_string(value):
        return value.upper()

    return value + 1


# TypeIs can narrow both positive and negative branches.
# TypeGuard permits some narrowing relationships TypeIs disallows.


# -----------------------------------------------------------------------------
# 30.9 Overloads
# -----------------------------------------------------------------------------

from typing import overload


@overload
def normalize(value: str) -> str:
    ...


@overload
def normalize(value: bytes) -> bytes:
    ...


def normalize(value: str | bytes) -> str | bytes:
    return value.strip().lower()


normalize(" ADA ")                  # => "ada"

normalize(b" ADA ")                 # => b"ada"


# The final implementation executes at runtime.
# The overload declarations guide static checking.


# -----------------------------------------------------------------------------
# 30.10 Static type checking tools
# -----------------------------------------------------------------------------

# Third-party development tools:
#
# python -m pip install mypy
#
# python -m mypy src
#
# python -m mypy --strict src


# A different commonly used type checker:
#
# pyright


# -----------------------------------------------------------------------------
# 30.11 Formatting and linting
# -----------------------------------------------------------------------------

# python -m pip install ruff
#
# ruff check .
#
# ruff check --fix .
#
# ruff format .
#
# ruff format --check .


# Linting identifies suspicious or inconsistent code.
# Formatting applies consistent source layout.


# -----------------------------------------------------------------------------
# 30.12 Example tool configuration
# -----------------------------------------------------------------------------

# pyproject.toml
#
# [tool.ruff]
# target-version = "py314"
# line-length = 88
#
# [tool.ruff.lint]
# select = ["E4", "E7", "E9", "F", "I", "B", "UP"]
#
# [tool.mypy]
# python_version = "3.14"
# strict = true


# =============================================================================
# 31. DOCUMENTATION, AUTOMATION AND DEPLOYMENT
# =============================================================================

# -----------------------------------------------------------------------------
# 31.1 Docstrings
# -----------------------------------------------------------------------------

def ticket_price(kind: str, quantity: int) -> int:
    """Calculate the total ticket price in cents.

    A group of four or more receives a single 200-cent discount.

    >>> ticket_price("adult", 1)
    1250

    >>> ticket_price("child", 4)
    2800
    """
    prices = {"adult": 1250, "child": 750}

    if kind not in prices:
        raise ValueError("Unknown ticket type")

    if type(quantity) is not int or not 1 <= quantity <= 8:
        raise ValueError("Invalid quantity")

    subtotal = prices[kind] * quantity

    return subtotal - (200 if quantity >= 4 else 0)


ticket_price.__doc__

inspect.getdoc(ticket_price)


# help(ticket_price)


# -----------------------------------------------------------------------------
# 31.2 A useful README
# -----------------------------------------------------------------------------

# Project purpose
# Supported Python versions
# Installation instructions
# Quick-start example
# Configuration
# Commands and exit statuses
# Testing instructions
# Known limitations
# License and contribution information where applicable


# -----------------------------------------------------------------------------
# 31.3 A local quality-check sequence
# -----------------------------------------------------------------------------

# python -m compileall -q src
#
# python -m unittest discover -s tests -v
#
# ruff check .
#
# ruff format --check .
#
# python -m mypy src
#
# python -m build


# -----------------------------------------------------------------------------
# 31.4 Continuous integration
# -----------------------------------------------------------------------------

# Example GitHub Actions configuration.
#
# File — .github/workflows/tests.yml
#
# name: tests
#
# on: [push, pull_request]
#
# jobs:
#   test:
#     runs-on: ubuntu-latest
#
#     steps:
#       - uses: actions/checkout@v4
#
#       - uses: actions/setup-python@v5
#         with:
#           python-version: "3.14"
#
#       - run: python -m pip install -e ".[dev]"
#
#       - run: python -m unittest discover -s tests -v
#
#       - run: ruff check .
#
#       - run: ruff format --check .
#
#       - run: python -m mypy src
#
#       - run: python -m build


# Check current supported action versions when creating a workflow.
# Pin third-party actions appropriately for your deployment environment.


# -----------------------------------------------------------------------------
# 31.5 Configuration separation
# -----------------------------------------------------------------------------

import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    database: Path
    debug: bool
    workers: int


def load_settings(environ):
    database = Path(
        environ.get("OFFICE_DB", "office.sqlite3")
    )

    raw_debug = environ.get("OFFICE_DEBUG", "false").casefold()

    if raw_debug not in {"true", "false"}:
        raise ValueError("OFFICE_DEBUG must be true or false")

    workers = int(environ.get("OFFICE_WORKERS", "4"))

    if not 1 <= workers <= 32:
        raise ValueError("Invalid worker count")

    return Settings(
        database=database,
        debug=raw_debug == "true",
        workers=workers,
    )


load_settings({})

# => Settings(
#     database=Path("office.sqlite3"),
#     debug=False,
#     workers=4,
# )


# -----------------------------------------------------------------------------
# 31.6 Deployment considerations
# -----------------------------------------------------------------------------

# Build a versioned artifact.
# Install the artifact in a clean environment.
# Verify runtime dependencies.
# Keep credentials outside the source repository.
# Validate configuration before accepting work.
# Apply database migrations deliberately.
# Configure logs and backups.
# Handle shutdown without losing committed work.
# Test restoration and rollback procedures.


# =============================================================================
# 32. PROFESSIONAL APPLICATION ARCHITECTURE
# =============================================================================

# -----------------------------------------------------------------------------
# 32.1 Separate responsibilities
# -----------------------------------------------------------------------------

# User interface
#     Parse commands and display results.
#
# Application service
#     Coordinate a business operation.
#
# Domain model
#     Represent valid application concepts and rules.
#
# Persistence
#     Store and retrieve durable data.
#
# Infrastructure
#     Files, network, database connections and external integrations.


# -----------------------------------------------------------------------------
# 32.2 Domain model
# -----------------------------------------------------------------------------

@dataclass(frozen=True, slots=True)
class Ticket:
    seat: str
    cents: int

    def __post_init__(self):
        if not self.seat:
            raise ValueError("Missing seat")

        if type(self.cents) is not int or self.cents < 0:
            raise ValueError("Invalid ticket price")


# -----------------------------------------------------------------------------
# 32.3 Repository interface
# -----------------------------------------------------------------------------

class TicketRepository(Protocol):
    def reserve(self, ticket: Ticket) -> bool:
        ...


# -----------------------------------------------------------------------------
# 32.4 In-memory implementation
# -----------------------------------------------------------------------------

class MemoryRepository:
    def __init__(self):
        self._tickets = {}

    def reserve(self, ticket: Ticket) -> bool:
        if ticket.seat in self._tickets:
            return False

        self._tickets[ticket.seat] = ticket

        return True


# This simple implementation is intended for sequential tests.


# -----------------------------------------------------------------------------
# 32.5 Application service
# -----------------------------------------------------------------------------

class BookingService:
    def __init__(self, repository: TicketRepository):
        self.repository = repository

    def book(self, seat: str, kind: str) -> Ticket:
        prices = {"adult": 1250, "child": 750}

        if kind not in prices:
            raise ValueError("Unknown ticket type")

        ticket = Ticket(
            seat=seat,
            cents=prices[kind],
        )

        if not self.repository.reserve(ticket):
            raise ValueError("Seat occupied")

        return ticket


repository = MemoryRepository()

service = BookingService(repository)

service.book("A1", "adult")
# => Ticket(seat="A1", cents=1250)

# service.book("A1", "child")
# ValueError


# Other repository implementations can provide durable storage.


# -----------------------------------------------------------------------------
# 32.6 Pure functions and side effects
# -----------------------------------------------------------------------------

def calculate_discount(quantity):
    return 200 if quantity >= 4 else 0


def calculate_price(prices):
    return sum(prices) - calculate_discount(len(prices))


calculate_price([750, 750, 750, 750])
# => 2800


# Keep calculations independent of printing, disk access and network calls
# when the separation makes testing easier.


# =============================================================================
# 33. FINAL OBSERVATORY PROJECT
# =============================================================================
#
# PART 1    Ticket pricing
# PART 2    Seat reservations and waiting lists
# PART 3    Functions, generators and event processing
# PART 4    Domain objects and pricing policies
# PART 5    Persistent SQLite database and command-line application
# PART 6    Concurrent buyers, asynchronous batches and packaging
#
# The complete tested source is also available in:
#
# /workspace/observatory_part6/
# /workspace/observatory_part6.zip
#
# Files:
#
# office.py
# buyers.py
# test_office.py
# test_buyers.py
# pyproject.toml
# README.md
#
# The inline project extends office.py from Part 5.
#
# =============================================================================
# 33.1 THE CONCURRENCY PROBLEM
# =============================================================================

# Suppose A8 is the last available seat.

# Buyer Ada                         Buyer Bo
#
# Checks A8                          Checks A8
# Sees available                     Sees available
# Attempts purchase                  Attempts purchase
#
# The final database must have exactly one active ticket for A8.


# The Part 5 database already contains the essential constraint.

# CREATE UNIQUE INDEX IF NOT EXISTS occupied
# ON tickets(seat)
# WHERE released = 0;


# This constraint covers every database connection using the same database.


# -----------------------------------------------------------------------------
# 33.2 Modify office.py from Part 5
# -----------------------------------------------------------------------------

# Keep the existing BookingError class.

class BookingError(ValueError):
    pass


# Add this subclass immediately afterward.

class Occupied(BookingError):
    pass


# Inside the existing sell() function, replace this line:
#
# raise BookingError(f"{seat} is occupied")
#
# With:
#
# raise Occupied(f"{seat} is occupied")


# The relevant portion of sell() now looks like this:
#
# with db:
#     cursor = db.execute(
#         "INSERT INTO sales(customer, cents) VALUES (?, ?)",
#         (customer, cents),
#     )
#
#     number = cursor.lastrowid
#
#     for seat, kind in tickets:
#         cursor = db.execute(
#             """
#             INSERT INTO tickets(sale_id, seat, kind)
#             VALUES (?, ?, ?)
#
#             ON CONFLICT(seat)
#             WHERE released = 0
#             DO NOTHING
#             """,
#             (number, seat, kind),
#         )
#
#         if cursor.rowcount == 0:
#             raise Occupied(f"{seat} is occupied")
#
# return number, cents


# The exception escapes the transaction before it is handled.
# SQLite rolls back the partially created sale.


# =============================================================================
# FILE — buyers.py
# =============================================================================

import asyncio

from concurrent.futures import ThreadPoolExecutor

from dataclasses import dataclass

from pathlib import Path

from tempfile import TemporaryDirectory

from threading import Barrier

import office


# -----------------------------------------------------------------------------
# 33.3 Immutable order and result objects
# -----------------------------------------------------------------------------

@dataclass(frozen=True, slots=True)
class Order:
    customer: str
    tickets: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Booked:
    customer: str
    number: int
    cents: int


@dataclass(frozen=True, slots=True)
class Taken:
    customer: str
    reason: str


type Outcome = Booked | Taken


# -----------------------------------------------------------------------------
# 33.4 One database connection per worker
# -----------------------------------------------------------------------------

def place(
    path: Path,
    order: Order,
    *,
    gate: Barrier | None = None,
) -> Outcome:

    with office.database(path) as db:
        if gate is not None:
            gate.wait(timeout=10)

        try:
            number, cents = office.sell(
                db,
                order.customer,
                order.tickets,
            )

        except office.Occupied as error:
            return Taken(
                order.customer,
                str(error),
            )

        return Booked(
            order.customer,
            number,
            cents,
        )


# Each worker opens and closes its own SQLite connection.
# The barrier is reached before the first booking transaction statement.
# Occupied seats become ordinary application outcomes.
# Unexpected database errors remain visible.


# -----------------------------------------------------------------------------
# 33.5 Two buyers competing for the final seat
# -----------------------------------------------------------------------------

def race(path: Path) -> list[Outcome]:
    gate = Barrier(2)

    first = Order(
        "Ada",
        ("A8:adult",),
    )

    second = Order(
        "Bo",
        ("a08:child",),
    )

    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs = [
            pool.submit(
                place,
                path,
                first,
                gate=gate,
            ),

            pool.submit(
                place,
                path,
                second,
                gate=gate,
            ),
        ]

        return [
            job.result()
            for job in jobs
        ]


# Both inputs normalize to A8.
# The barrier increases contention.
# The unique database index enforces exclusive ownership.


# -----------------------------------------------------------------------------
# 33.6 Asynchronous order processing
# -----------------------------------------------------------------------------

async def sell_batch(
    path: Path,
    orders: list[Order],
    *,
    limit: int = 4,
) -> list[Outcome]:

    if type(limit) is not int or limit < 1:
        raise ValueError("limit must be a positive integer")

    slots = asyncio.Semaphore(limit)

    async def one(order: Order) -> Outcome:
        async with slots:
            return await asyncio.to_thread(
                place,
                path,
                order,
            )

    async with asyncio.TaskGroup() as group:
        jobs = [
            group.create_task(one(order))
            for order in orders
        ]

    return [
        job.result()
        for job in jobs
    ]


# TaskGroup manages the asynchronous tasks.
# Semaphore limits simultaneous submissions in the running batch.
# to_thread moves blocking SQLite work off the event-loop thread.
# Results retain the original order.


# Important transaction boundary:
#
# Each order commits independently.
# A failure in one order does not undo already committed orders.
# Cancellation cannot forcibly stop an already-running SQLite worker.
# The entire batch is not one atomic transaction.


# -----------------------------------------------------------------------------
# 33.7 Preparing the last available seat
# -----------------------------------------------------------------------------

def fill_seven(path: Path) -> None:
    with office.database(path) as db:
        specs = [
            f"{seat}:adult"
            for seat in office.LAYOUT[:7]
        ]

        office.sell(db, "School", specs)


# -----------------------------------------------------------------------------
# 33.8 Demonstration
# -----------------------------------------------------------------------------

def demo() -> None:
    with TemporaryDirectory() as folder:
        path = Path(folder) / "show.db"

        fill_seven(path)

        for result in race(path):
            print(result)

        with office.database(path) as db:
            print("Free", office.available(db))


if __name__ == "__main__":
    demo()


# =============================================================================
# END OF buyers.py
# =============================================================================

# Terminal:
#
# python buyers.py


# Possible result A:
#
# Booked(customer='Ada', number=2, cents=1250)
# Taken(customer='Bo', reason='A8 is occupied')
# Free []


# Possible result B:
#
# Taken(customer='Ada', reason='A8 is occupied')
# Booked(customer='Bo', number=2, cents=750)
# Free []


# Either buyer may win.
# Exactly one buyer must own A8 following a successful race.


# -----------------------------------------------------------------------------
# 33.9 Understanding the database guarantee
# -----------------------------------------------------------------------------

# Initial state:
#
# sales
# +----+----------+-------+
# | id | customer | cents |
# +----+----------+-------+
# | 1  | School   | 8550  |
# +----+----------+-------+
#
# Seven adult tickets:
#
# 7 * 1250 - 200 = 8550
#
# Active seats:
#
# A1 A2 A3 A4 A5 A6 A7
#
#
# If Ada wins:
#
# sales
# +----+----------+-------+
# | id | customer | cents |
# +----+----------+-------+
# | 1  | School   | 8550  |
# | 2  | Ada      | 1250  |
# +----+----------+-------+
#
# Active seats:
#
# A1 A2 A3 A4 A5 A6 A7 A8
#
# The unsuccessful sale has been rolled back.


# -----------------------------------------------------------------------------
# 33.10 Transaction design rules
# -----------------------------------------------------------------------------

# Use separate connections for separate worker threads.
# Initialize the schema before accepting concurrent requests.
# Keep write transactions short.
# Avoid performing an availability query as the final guarantee.
# Enforce seat exclusivity in the database.
# Distinguish lock timeouts from occupied-seat conflicts.
# Retry whole transactions only when repetition is safe.
# Use a file-backed database for independent connections in these tests.


# =============================================================================
# 34. TESTING CONCURRENT APPLICATIONS
# =============================================================================

# The five Part 5 tests remain applicable.
# Add the following four tests.

# =============================================================================
# FILE — test_buyers.py
# =============================================================================

import unittest

from pathlib import Path

from tempfile import TemporaryDirectory

import office

from buyers import (
    Booked,
    Order,
    Taken,
    fill_seven,
    race,
    sell_batch,
)


class BuyerTests(unittest.IsolatedAsyncioTestCase):

    # -------------------------------------------------------------------------
    # 34.1 Isolated test database
    # -------------------------------------------------------------------------

    def setUp(self):
        folder = self.enterContext(
            TemporaryDirectory()
        )

        self.path = Path(folder) / "show.db"

        fill_seven(self.path)

    # -------------------------------------------------------------------------
    # 34.2 Exactly one buyer wins
    # -------------------------------------------------------------------------

    def test_last_seat(self):
        results = race(self.path)

        won = [
            result
            for result in results
            if isinstance(result, Booked)
        ]

        lost = [
            result
            for result in results
            if isinstance(result, Taken)
        ]

        self.assertEqual(
            (len(won), len(lost)),
            (1, 1),
        )

        winner = won[0]

        self.assertEqual(
            lost[0].reason,
            "A8 is occupied",
        )

        expected_prices = {
            "Ada": 1250,
            "Bo": 750,
        }

        self.assertEqual(
            winner.cents,
            expected_prices[winner.customer],
        )

        # Inspect durable state using a fresh connection.

        with office.database(self.path) as db:
            self.assertEqual(
                office.available(db),
                [],
            )

            row = db.execute(
                "SELECT COUNT(*) FROM sales"
            ).fetchone()

            self.assertEqual(row, (2,))

            row = db.execute("""
                SELECT COUNT(*), COUNT(DISTINCT seat)
                FROM tickets
                WHERE released = 0
            """).fetchone()

            self.assertEqual(row, (8, 8))

            owners = db.execute("""
                SELECT s.customer, s.id, s.cents
                FROM sales AS s
                JOIN tickets AS t ON s.id = t.sale_id
                WHERE t.seat = 'A8'
                  AND t.released = 0
            """).fetchall()

            self.assertEqual(
                owners,
                [
                    (
                        winner.customer,
                        winner.number,
                        winner.cents,
                    )
                ],
            )

    # -------------------------------------------------------------------------
    # 34.3 Twelve buyers, refund and resale
    # -------------------------------------------------------------------------

    async def test_rebook(self):
        orders = [
            Order(f"Guest {i}", ("A8:adult",))
            for i in range(12)
        ]

        results = await sell_batch(
            self.path,
            orders,
            limit=3,
        )

        self.assertEqual(
            [result.customer for result in results],
            [order.customer for order in orders],
        )

        self.assertEqual(
            sum(
                isinstance(result, Taken)
                for result in results
            ),
            11,
        )

        winner, = [
            result
            for result in results
            if isinstance(result, Booked)
        ]

        with office.database(self.path) as db:
            self.assertEqual(
                office.cancel(db, winner.number),
                1250,
            )

        result, = await sell_batch(
            self.path,
            [Order("New", ("A8:child",))],
        )

        self.assertIsInstance(result, Booked)

        with office.database(self.path) as db:
            with self.assertRaises(office.BookingError):
                office.cancel(db, winner.number)

            self.assertEqual(
                office.available(db),
                [],
            )

    # -------------------------------------------------------------------------
    # 34.4 Invalid concurrency limit
    # -------------------------------------------------------------------------

    async def test_limit(self):
        with self.assertRaises(ValueError):
            await sell_batch(
                self.path,
                [],
                limit=0,
            )

    # -------------------------------------------------------------------------
    # 34.5 Invalid seats remain validation errors
    # -------------------------------------------------------------------------

    async def test_invalid_is_not_occupied(self):
        bad = Order("Ada", ("A9:adult",))

        with self.assertRaises(ExceptionGroup) as caught:
            await sell_batch(
                self.path,
                [bad],
            )

        error, = caught.exception.exceptions

        self.assertIs(
            type(error),
            office.BookingError,
        )


# =============================================================================
# END OF test_buyers.py
# =============================================================================

# -----------------------------------------------------------------------------
# 34.6 Package configuration for this specific project
# -----------------------------------------------------------------------------

# File — pyproject.toml
#
# [build-system]
# requires = ["setuptools>=77"]
# build-backend = "setuptools.build_meta"
#
# [project]
# name = "observatory-lesson"
# version = "0.1.0"
# requires-python = ">=3.14"
# dependencies = []
#
# [project.scripts]
# observatory = "office:main"
# last-seat = "buyers:demo"
#
# [tool.setuptools]
# py-modules = ["office", "buyers"]


# -----------------------------------------------------------------------------
# 34.7 Run and install
# -----------------------------------------------------------------------------

# python -m unittest -v
#
# python buyers.py
#
# python office.py free
#
# python office.py sell Ada A1:adult A2:child
#
# python office.py cancel 1


# Optional installation:
#
# python -m pip install .
#
# observatory free
#
# last-seat


# -----------------------------------------------------------------------------
# 34.8 Verified results
# -----------------------------------------------------------------------------

# Tested using CPython 3.14.10.
#
# Original Part 5 tests                    5 passed
# Additional Part 6 tests                  4 passed
# Combined test suite                       9 passed
#
# Repeated two-buyer races                100
# Correct persisted outcomes              100
#
# The packaged wheel was also installed into a separate environment.
# All nine tests passed against that installed wheel.
#
# The race test checks the invariant, not a particular winning customer.
# Repeated testing alone cannot prove the absence of every concurrency bug.
#
# The database constraint is the primary correctness mechanism.


# =============================================================================
# 35. ALL 71 DOCUMENTED BUILT-IN FUNCTIONS
# =============================================================================
#
# Python 3.14 built-in functions and constructors listed in the official
# Built-in Functions reference.
#
# Some entries are technically classes or type constructors.
# All are available without importing a module.
#
# =============================================================================

# -----------------------------------------------------------------------------
# 01. abs()
# -----------------------------------------------------------------------------

abs(-42)                            # => 42

abs(-3.5)                           # => 3.5

abs(3 + 4j)                         # => 5.0


# -----------------------------------------------------------------------------
# 02. aiter()
# -----------------------------------------------------------------------------

async def example():
    return aiter(AsyncCountdown(3))


# -----------------------------------------------------------------------------
# 03. all()
# -----------------------------------------------------------------------------

all([True, 1, "A"])                 # => True

all([True, 0, "A"])                 # => False

all([])                             # => True


# -----------------------------------------------------------------------------
# 04. anext()
# -----------------------------------------------------------------------------

async def example():
    iterator = aiter(AsyncCountdown(1))

    return await anext(iterator), await anext(iterator, None)


asyncio.run(example())              # => (1, None)


# -----------------------------------------------------------------------------
# 05. any()
# -----------------------------------------------------------------------------

any([0, "", None, 1])               # => True

any([])                             # => False


# -----------------------------------------------------------------------------
# 06. ascii()
# -----------------------------------------------------------------------------

ascii("café")                       # => "'caf\\xe9'"


# -----------------------------------------------------------------------------
# 07. bin()
# -----------------------------------------------------------------------------

bin(10)                             # => "0b1010"

bin(-10)                            # => "-0b1010"


# -----------------------------------------------------------------------------
# 08. bool()
# -----------------------------------------------------------------------------

bool()                              # => False

bool("False")                       # => True

bool([])                            # => False


# -----------------------------------------------------------------------------
# 09. breakpoint()
# -----------------------------------------------------------------------------

# breakpoint()                      # Invoke configured debugger


# -----------------------------------------------------------------------------
# 10. bytearray()
# -----------------------------------------------------------------------------

bytearray(3)                        # => bytearray(b"\x00\x00\x00")

bytearray([65, 66])                 # => bytearray(b"AB")


# -----------------------------------------------------------------------------
# 11. bytes()
# -----------------------------------------------------------------------------

bytes([65, 66])                     # => b"AB"

bytes("café", "utf-8")              # => b"caf\xc3\xa9"


# -----------------------------------------------------------------------------
# 12. callable()
# -----------------------------------------------------------------------------

callable(print)                     # => True

callable(42)                        # => False


# -----------------------------------------------------------------------------
# 13. chr()
# -----------------------------------------------------------------------------

chr(65)                             # => "A"

chr(0x1F600)                        # => "😀"


# -----------------------------------------------------------------------------
# 14. classmethod()
# -----------------------------------------------------------------------------

class Example:
    @classmethod
    def create(cls):
        return cls()


Example.create()


# -----------------------------------------------------------------------------
# 15. compile()
# -----------------------------------------------------------------------------

code = compile("21 * 2", "<example>", "eval")

eval(code)                          # => 42


# -----------------------------------------------------------------------------
# 16. complex()
# -----------------------------------------------------------------------------

complex(3, 4)                       # => (3+4j)

complex("3+4j")                     # => (3+4j)


# -----------------------------------------------------------------------------
# 17. delattr()
# -----------------------------------------------------------------------------

class Container:
    pass


obj = Container()

obj.value = 10

delattr(obj, "value")


# -----------------------------------------------------------------------------
# 18. dict()
# -----------------------------------------------------------------------------

dict(a=1, b=2)                      # => {"a": 1, "b": 2}

dict([("a", 1), ("b", 2)])          # => {"a": 1, "b": 2}


# -----------------------------------------------------------------------------
# 19. dir()
# -----------------------------------------------------------------------------

dir("Hello")

# dir() is a convenience for inspection.
# Custom __dir__ methods can affect its output.


# -----------------------------------------------------------------------------
# 20. divmod()
# -----------------------------------------------------------------------------

divmod(17, 5)                       # => (3, 2)

divmod(-17, 5)                      # => (-4, 3)


# -----------------------------------------------------------------------------
# 21. enumerate()
# -----------------------------------------------------------------------------

list(enumerate("ABC", start=1))
# => [(1, "A"), (2, "B"), (3, "C")]


# -----------------------------------------------------------------------------
# 22. eval()
# -----------------------------------------------------------------------------

eval("x * 2", {"x": 21})            # => 42


# -----------------------------------------------------------------------------
# 23. exec()
# -----------------------------------------------------------------------------

namespace = {}

exec("answer = 42", namespace)

namespace["answer"]                 # => 42


# -----------------------------------------------------------------------------
# 24. filter()
# -----------------------------------------------------------------------------

list(filter(None, [0, 1, "", "A", False]))
# => [1, "A"]


# -----------------------------------------------------------------------------
# 25. float()
# -----------------------------------------------------------------------------

float("3.14")                       # => 3.14

float("inf")                        # => inf

float("nan")                        # => nan


# -----------------------------------------------------------------------------
# 26. format()
# -----------------------------------------------------------------------------

format(42, "08b")                   # => "00101010"

format(1234.5, ",.2f")              # => "1,234.50"


# -----------------------------------------------------------------------------
# 27. frozenset()
# -----------------------------------------------------------------------------

frozenset([1, 2, 2])                # => frozenset({1, 2})


# -----------------------------------------------------------------------------
# 28. getattr()
# -----------------------------------------------------------------------------

getattr("Hello", "upper")()         # => "HELLO"

getattr(obj, "missing", None)       # => None


# -----------------------------------------------------------------------------
# 29. globals()
# -----------------------------------------------------------------------------

globals()                           # Current module's global namespace


# -----------------------------------------------------------------------------
# 30. hasattr()
# -----------------------------------------------------------------------------

hasattr("Hello", "upper")           # => True

hasattr("Hello", "append")          # => False

# hasattr() suppresses AttributeError from attribute lookup.


# -----------------------------------------------------------------------------
# 31. hash()
# -----------------------------------------------------------------------------

hash(42)                            # => 42

hash((1, 2, 3))

# hash([1, 2, 3])                   # TypeError


# -----------------------------------------------------------------------------
# 32. help()
# -----------------------------------------------------------------------------

# help(str)
# help(list.append)
# help("keywords")


# -----------------------------------------------------------------------------
# 33. hex()
# -----------------------------------------------------------------------------

hex(255)                            # => "0xff"


# -----------------------------------------------------------------------------
# 34. id()
# -----------------------------------------------------------------------------

value = []

id(value) == id(value)              # => True


# -----------------------------------------------------------------------------
# 35. input()
# -----------------------------------------------------------------------------

# name = input("Name? ")
#
# Always returns str on successful input.
# Raises EOFError when no input remains.


# -----------------------------------------------------------------------------
# 36. int()
# -----------------------------------------------------------------------------

int("101", 2)                       # => 5

int("0xff", 0)                      # => 255

int(-3.9)                           # => -3


# -----------------------------------------------------------------------------
# 37. isinstance()
# -----------------------------------------------------------------------------

isinstance(True, int)               # => True

isinstance(42, (int, float))        # => True

isinstance(42, int | float)         # => True


# -----------------------------------------------------------------------------
# 38. issubclass()
# -----------------------------------------------------------------------------

issubclass(bool, int)               # => True

issubclass(ValueError, Exception)   # => True


# -----------------------------------------------------------------------------
# 39. iter()
# -----------------------------------------------------------------------------

iterator = iter([1, 2])

next(iterator)                      # => 1


stream = io.StringIO("ABCDEF")

from functools import partial

list(iter(partial(stream.read, 2), ""))
# => ["AB", "CD", "EF"]


# -----------------------------------------------------------------------------
# 40. len()
# -----------------------------------------------------------------------------

len("Python")                       # => 6

len(range(10))                      # => 10


# -----------------------------------------------------------------------------
# 41. list()
# -----------------------------------------------------------------------------

list("ABC")                         # => ["A", "B", "C"]

list(range(3))                      # => [0, 1, 2]


# -----------------------------------------------------------------------------
# 42. locals()
# -----------------------------------------------------------------------------

def example():
    value = 42

    return locals()


example()                           # => {"value": 42}

# In optimized function scopes, modern Python returns a fresh snapshot.
# Mutating it does not reliably change actual local bindings.


# -----------------------------------------------------------------------------
# 43. map()
# -----------------------------------------------------------------------------

list(map(str, [1, 2, 3]))
# => ["1", "2", "3"]


list(map(pow, [2, 3], [3, 2]))
# => [8, 9]


# Python 3.14+

list(map(pow, [2, 3], [3, 2], strict=True))
# => [8, 9]


# list(map(pow, [2, 3], [3], strict=True))
# ValueError during consumption


# -----------------------------------------------------------------------------
# 44. max()
# -----------------------------------------------------------------------------

max(1, 2, 3)                        # => 3

max(["a", "bbb", "cc"], key=len)    # => "bbb"

max([], default=None)               # => None


# -----------------------------------------------------------------------------
# 45. memoryview()
# -----------------------------------------------------------------------------

view = memoryview(b"ABC")

view[0]                             # => 65

view.release()


# -----------------------------------------------------------------------------
# 46. min()
# -----------------------------------------------------------------------------

min(1, 2, 3)                        # => 1

min([], default=0)                  # => 0


# -----------------------------------------------------------------------------
# 47. next()
# -----------------------------------------------------------------------------

iterator = iter([10])

next(iterator)                      # => 10

next(iterator, "end")               # => "end"


# -----------------------------------------------------------------------------
# 48. object()
# -----------------------------------------------------------------------------

sentinel = object()

sentinel is object()                # => False


# -----------------------------------------------------------------------------
# 49. oct()
# -----------------------------------------------------------------------------

oct(64)                             # => "0o100"


# -----------------------------------------------------------------------------
# 50. open()
# -----------------------------------------------------------------------------

# with open("example.txt", encoding="utf-8") as file:
#     content = file.read()


# -----------------------------------------------------------------------------
# 51. ord()
# -----------------------------------------------------------------------------

ord("A")                            # => 65

ord("😀")                           # => 128512

ord(b"A")                           # => 65


# -----------------------------------------------------------------------------
# 52. pow()
# -----------------------------------------------------------------------------

pow(2, 10)                          # => 1024

pow(2, 3, 5)                        # => 3


# -----------------------------------------------------------------------------
# 53. print()
# -----------------------------------------------------------------------------

print("A", "B", sep="-", end="!\n")

# A-B!


# -----------------------------------------------------------------------------
# 54. property()
# -----------------------------------------------------------------------------

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height


Rectangle(3, 4).area                # => 12


# -----------------------------------------------------------------------------
# 55. range()
# -----------------------------------------------------------------------------

list(range(5))                      # => [0, 1, 2, 3, 4]

list(range(5, 0, -2))               # => [5, 3, 1]


# -----------------------------------------------------------------------------
# 56. repr()
# -----------------------------------------------------------------------------

repr("A\nB")                        # => "'A\\nB'"


# -----------------------------------------------------------------------------
# 57. reversed()
# -----------------------------------------------------------------------------

list(reversed([1, 2, 3]))           # => [3, 2, 1]


# -----------------------------------------------------------------------------
# 58. round()
# -----------------------------------------------------------------------------

round(2.5)                          # => 2

round(3.5)                          # => 4

round(3.14159, 2)                   # => 3.14


# -----------------------------------------------------------------------------
# 59. set()
# -----------------------------------------------------------------------------

set([1, 1, 2, 3])                   # => {1, 2, 3}


# -----------------------------------------------------------------------------
# 60. setattr()
# -----------------------------------------------------------------------------

obj = Container()

setattr(obj, "answer", 42)

obj.answer                          # => 42


# -----------------------------------------------------------------------------
# 61. slice()
# -----------------------------------------------------------------------------

section = slice(1, 5, 2)

"ABCDEFG"[section]                  # => "BD"


# -----------------------------------------------------------------------------
# 62. sorted()
# -----------------------------------------------------------------------------

sorted([3, 1, 2])                   # => [1, 2, 3]

sorted(["bb", "a", "ccc"], key=len)
# => ["a", "bb", "ccc"]


# -----------------------------------------------------------------------------
# 63. staticmethod()
# -----------------------------------------------------------------------------

class Math:
    @staticmethod
    def add(a, b):
        return a + b


Math.add(2, 3)                      # => 5


# -----------------------------------------------------------------------------
# 64. str()
# -----------------------------------------------------------------------------

str(42)                             # => "42"

str(b"ABC", "ascii")                # => "ABC"


# -----------------------------------------------------------------------------
# 65. sum()
# -----------------------------------------------------------------------------

sum([1, 2, 3])                      # => 6

sum([1, 2, 3], start=10)            # => 16


# -----------------------------------------------------------------------------
# 66. super()
# -----------------------------------------------------------------------------

class Parent:
    def greet(self):
        return "Hello"


class Child(Parent):
    def greet(self):
        return super().greet() + "!"


Child().greet()                     # => "Hello!"


# -----------------------------------------------------------------------------
# 67. tuple()
# -----------------------------------------------------------------------------

tuple("ABC")                        # => ("A", "B", "C")


# -----------------------------------------------------------------------------
# 68. type()
# -----------------------------------------------------------------------------

type(42)                            # => int

Dynamic = type("Dynamic", (), {"value": 42})

Dynamic.value                       # => 42


# -----------------------------------------------------------------------------
# 69. vars()
# -----------------------------------------------------------------------------

obj = Container()

obj.value = 42

vars(obj)                           # => {"value": 42}


# Objects without __dict__ may raise TypeError.


# -----------------------------------------------------------------------------
# 70. zip()
# -----------------------------------------------------------------------------

list(zip([1, 2], ["A", "B"]))

# => [(1, "A"), (2, "B")]


list(zip([1, 2], ["A"], strict=False))
# => [(1, "A")]


# list(zip([1, 2], ["A"], strict=True))
# ValueError during iteration


# -----------------------------------------------------------------------------
# 71. __import__()
# -----------------------------------------------------------------------------

math_module = __import__("math")

math_module.sqrt(16)                # => 4.0


import importlib

math_module = importlib.import_module("math")

# importlib.import_module() is generally clearer for dynamic imports.


# =============================================================================
# 36. BUILT-IN PRIMITIVE AND CONTAINER METHODS REFERENCE
# =============================================================================
#
# Public methods and attributes for the core built-in data types.
# Special methods are summarized separately in Section 37.
#
# =============================================================================
# 36.1 None, Ellipsis and NotImplemented
# =============================================================================

type(None)                          # => NoneType

type(...)                           # => ellipsis

... is Ellipsis                     # => True

type(NotImplemented)                # => NotImplementedType

bool(None)                          # => False

bool(Ellipsis)                      # => True

# bool(NotImplemented)              # TypeError in Python 3.14


# These singleton types have no additional ordinary public methods.


# =============================================================================
# 36.2 int and bool
# =============================================================================

n = 42

n.bit_length()                      # => 6

n.bit_count()                       # => 3

n.as_integer_ratio()                # => (42, 1)

n.is_integer()                      # => True

n.conjugate()                       # => 42

n.numerator                         # => 42

n.denominator                       # => 1

n.real                              # => 42

n.imag                              # => 0


n.to_bytes(2, "big")                # => b"\x00*"

n.to_bytes(2, "little")             # => b"*\x00"

int.from_bytes(b"\x00*", "big")     # => 42

int.from_bytes(b"\xff", signed=True)
# => -1


(-1).to_bytes(1, signed=True)
# => b"\xff"


True.bit_count()                    # => 1

False.bit_length()                  # => 0

True.as_integer_ratio()             # => (1, 1)

True.real                           # => 1

True.imag                           # => 0


# bool inherits int's public numeric interface.


# =============================================================================
# 36.3 float
# =============================================================================

x = 3.5

x.as_integer_ratio()                # => (7, 2)

x.is_integer()                      # => False

x.hex()                             # => "0x1.c000000000000p+1"

float.fromhex("0x1.cp+1")           # => 3.5

float.from_number(42)               # => 42.0, Python 3.14+

x.conjugate()                       # => 3.5

x.real                              # => 3.5

x.imag                              # => 0.0


# float.from_number("42")           # TypeError

float("42")                         # => 42.0


# =============================================================================
# 36.4 complex
# =============================================================================

z = 3 + 4j

z.real                              # => 3.0

z.imag                              # => 4.0

z.conjugate()                       # => (3-4j)

complex.from_number(3)              # => (3+0j), Python 3.14+


# =============================================================================
# 36.5 str — all 47 public methods
# =============================================================================

# Case conversion

"hello WORLD".capitalize()          # => "Hello world"

"Straße".casefold()                 # => "strasse"

"HELLO".lower()                     # => "hello"

"hello".upper()                     # => "HELLO"

"Hello World".swapcase()            # => "hELLO wORLD"

"hello world".title()               # => "Hello World"


# Alignment and padding

"Py".center(6, ".")                 # => "..Py.."

"Py".ljust(5, ".")                  # => "Py..."

"Py".rjust(5, ".")                  # => "...Py"

"-42".zfill(5)                      # => "-0042"

"A\tB".expandtabs(4)                # => "A   B"


# Searching

"banana".count("an")                # => 2

"banana".find("na")                 # => 2

"banana".rfind("na")                # => 4

"banana".index("na")                # => 2

"banana".rindex("na")               # => 4

"banana".startswith("ban")          # => True

"banana".endswith("ana")            # => True


# Character classifications

"abc123".isalnum()                  # => True

"Python".isalpha()                  # => True

"ABC".isascii()                     # => True

"123".isdecimal()                   # => True

"²".isdigit()                       # => True

"⅓".isnumeric()                     # => True

"my_variable".isidentifier()        # => True

"abc".islower()                     # => True

"ABC".isupper()                     # => True

"Hello World".istitle()             # => True

" \t".isspace()                     # => True

"Hello".isprintable()               # => True


# Splitting and joining

"a,b,c".split(",")                  # => ["a", "b", "c"]

"a,b,c".rsplit(",", 1)              # => ["a,b", "c"]

"A\nB\n".splitlines()               # => ["A", "B"]

"-".join(["A", "B"])                # => "A-B"

"a:b:c".partition(":")              # => ("a", ":", "b:c")

"a:b:c".rpartition(":")             # => ("a:b", ":", "c")


# Trimming

"  hello  ".strip()                 # => "hello"

"  hello  ".lstrip()                # => "hello  "

"  hello  ".rstrip()                # => "  hello"

"unhappy".removeprefix("un")        # => "happy"

"report.csv".removesuffix(".csv")   # => "report"


# Replacement and translation

"banana".replace("a", "o")          # => "bonono"

table = str.maketrans("ab", "xy", "!")

"abc!".translate(table)             # => "xyc"


# Formatting and encoding

"{} {}".format("Ada", 42)           # => "Ada 42"

"{name}".format_map({"name": "Ada"})
# => "Ada"

"café".encode("utf-8")
# => b"caf\xc3\xa9"


# =============================================================================
# 36.6 list — all 11 public methods
# =============================================================================

values = [3, 1, 2]

values.append(4)                    # [3, 1, 2, 4]

values.extend([5, 6])               # [3, 1, 2, 4, 5, 6]

values.insert(0, 9)                 # [9, 3, 1, 2, 4, 5, 6]

values.remove(9)                    # [3, 1, 2, 4, 5, 6]

values.pop()                        # => 6

values.index(2)                     # => 2

values.count(3)                     # => 1

values.copy()                       # => [3, 1, 2, 4, 5]

values.reverse()                    # [5, 4, 2, 1, 3]

values.sort()                       # [1, 2, 3, 4, 5]

values.clear()                      # []


# =============================================================================
# 36.7 tuple
# =============================================================================

values = (1, 2, 2, 3)

values.count(2)                     # => 2

values.index(3)                     # => 3


# =============================================================================
# 36.8 range
# =============================================================================

values = range(2, 12, 2)

values.start                        # => 2

values.stop                         # => 12

values.step                         # => 2

values.count(4)                     # => 1

values.index(8)                     # => 3


# =============================================================================
# 36.9 slice
# =============================================================================

section = slice(1, 10, 2)

section.start                       # => 1

section.stop                        # => 10

section.step                        # => 2

section.indices(6)                  # => (1, 6, 2)

slice(None, None, -1).indices(5)    # => (4, -1, -1)


# =============================================================================
# 36.10 dict — all 11 public methods
# =============================================================================

data = {"a": 1, "b": 2}

data.get("a")                       # => 1

data.get("c", 0)                    # => 0

data.keys()

data.values()

data.items()

data.copy()                         # => {"a": 1, "b": 2}

data.setdefault("c", 3)             # => 3

data.update({"d": 4})

data.pop("b")                       # => 2

data.popitem()                      # => ("d", 4)

dict.fromkeys(["x", "y"], 0)         # => {"x": 0, "y": 0}

data.clear()                        # {}


# -----------------------------------------------------------------------------
# Dictionary views
# -----------------------------------------------------------------------------

data = {"a": 1, "b": 2}

keys = data.keys()

values = data.values()

items = data.items()


keys.isdisjoint({"x", "y"})         # => True

items.isdisjoint({("a", 1)})        # => False


keys.mapping                        # Read-only mapping proxy

values.mapping

items.mapping


data["c"] = 3

list(keys)                          # => ["a", "b", "c"]


# =============================================================================
# 36.11 set — all 17 public methods
# =============================================================================

a = {1, 2, 3}

b = {3, 4, 5}


a.union(b)                          # => {1, 2, 3, 4, 5}

a.intersection(b)                   # => {3}

a.difference(b)                     # => {1, 2}

a.symmetric_difference(b)           # => {1, 2, 4, 5}


a.isdisjoint(b)                     # => False

a.issubset(b)                       # => False

a.issuperset({1, 2})                # => True


a.copy()                            # => {1, 2, 3}

a.add(4)

a.update([5, 6])

a.remove(6)

a.discard(100)

a.intersection_update({1, 2, 3, 4})

a.difference_update({1})

a.symmetric_difference_update({3, 5})

a.pop()                             # Removes an arbitrary element

a.clear()


# =============================================================================
# 36.12 frozenset — all eight public methods
# =============================================================================

a = frozenset({1, 2, 3})

b = frozenset({3, 4, 5})

a.copy()

a.union(b)

a.intersection(b)

a.difference(b)

a.symmetric_difference(b)

a.issubset(b)

a.issuperset(b)

a.isdisjoint(b)


# No in-place mutation methods.


# =============================================================================
# 36.13 bytes and bytearray — shared public methods
# =============================================================================

data = b"Hello World"


# ASCII case operations

data.capitalize()

data.lower()

data.upper()

data.swapcase()

data.title()


# Alignment

data.center(20, b".")

data.ljust(20, b".")

data.rjust(20, b".")

b"42".zfill(5)                      # => b"00042"

b"A\tB".expandtabs(4)               # => b"A   B"


# Searching

data.count(b"l")                    # => 3

data.find(b"World")                 # => 6

data.rfind(b"l")                    # => 9

data.index(b"W")                    # => 6

data.rindex(b"l")                   # => 9

data.startswith(b"Hello")           # => True

data.endswith(b"World")             # => True


# ASCII-oriented classifications

b"abc123".isalnum()                 # => True

b"abc".isalpha()                    # => True

b"abc".isascii()                    # => True

b"123".isdigit()                    # => True

b"abc".islower()                    # => True

b"ABC".isupper()                    # => True

b"Hello World".istitle()            # => True

b" \t".isspace()                    # => True


# Splitting and joining

b"a,b,c".split(b",")

b"a,b,c".rsplit(b",", 1)

b"A\nB".splitlines()

b"-".join([b"A", b"B"])             # => b"A-B"

b"a:b".partition(b":")

b"a:b".rpartition(b":")


# Trimming

b" abc ".strip()

b" abc ".lstrip()

b" abc ".rstrip()

b"prefix-data".removeprefix(b"prefix-")

b"file.bin".removesuffix(b".bin")


# Replacement and translation

b"abc".replace(b"a", b"x")          # => b"xbc"

table = bytes.maketrans(b"ab", b"xy")

b"abc".translate(table)             # => b"xyc"


# Conversion

b"ABC".decode("ascii")              # => "ABC"

b"ABC".hex()                        # => "414243"

bytes.fromhex("41 42 43")           # => b"ABC"

bytes.fromhex(b"41 42 43")          # => b"ABC", Python 3.14+

bytearray.fromhex("41 42")          # => bytearray(b"AB")


# =============================================================================
# 36.14 Additional bytearray methods
# =============================================================================

data = bytearray(b"ABC")

data.append(68)                     # bytearray(b"ABCD")

data.extend(b"EF")                  # bytearray(b"ABCDEF")

data.insert(0, 90)                  # bytearray(b"ZABCDEF")

data.remove(90)                     # bytearray(b"ABCDEF")

data.pop()                          # => 70

data.reverse()                      # bytearray(b"EDCBA")

data.copy()                         # => bytearray(b"EDCBA")

data.clear()                        # bytearray(b"")


# resize(), Python 3.14+

data = bytearray(b"AB")

data.resize(5)

data                                # => bytearray(b"AB\x00\x00\x00")

data.resize(1)

data                                # => bytearray(b"A")


# Resizing is prohibited while exported buffers prevent it.


# =============================================================================
# 36.15 memoryview — all public methods and attributes
# =============================================================================

data = bytearray(b"banana")

view = memoryview(data)

view.obj is data                    # => True

view.format                         # => "B"

view.itemsize                       # => 1

view.ndim                           # => 1

view.shape                          # => (6,)

view.strides                        # => (1,)

view.suboffsets                     # => ()

view.nbytes                         # => 6

view.readonly                       # => False

view.contiguous                     # => True

view.c_contiguous                   # => True

view.f_contiguous                   # => True


view.tobytes()                      # => b"banana"

view.tolist()                       # => [98, 97, 110, 97, 110, 97]

view.hex()                          # => "62616e616e61"

view.count(97)                      # => 3, Python 3.14+

view.index(110)                     # => 2, Python 3.14+


readonly = view.toreadonly()

readonly.readonly                   # => True


view[0] = ord("B")

data                                # => bytearray(b"Banana")

readonly.tobytes()                  # => b"Banana"


# A read-only view can reflect mutations made through another reference.


readonly.release()

view.release()


# -----------------------------------------------------------------------------
# memoryview.cast()
# -----------------------------------------------------------------------------

data = bytearray(8)

with memoryview(data) as view:
    words = view.cast("B", shape=[2, 4])

    words.shape                     # => (2, 4)

    words[0, 0] = 65

    words[1, 3] = 90

    words.tolist()
    # => [[65, 0, 0, 0], [0, 0, 0, 90]]

    words.release()


# Python 3.14 supports memoryview as a generic type.

def inspect_bytes(view: memoryview[int]) -> int:
    return view.nbytes


# =============================================================================
# 36.16 Template strings, Python 3.14+
# =============================================================================

from string.templatelib import (
    Template,
    Interpolation,
    convert,
)

name = "Ada"

template = t"Hello {name!r:>8}!"

template.strings
# => ("Hello ", "!")

template.values
# => ("Ada",)

template.interpolations


field = template.interpolations[0]

field.value                         # => "Ada"

field.expression                    # => "name"

field.conversion                    # => "r"

field.format_spec                   # => ">8"


# A t-string produces a Template object.
# An f-string directly constructs a formatted string.


def render(template):
    parts = []

    for part in template:
        if isinstance(part, str):
            parts.append(part)

        elif isinstance(part, Interpolation):
            value = convert(
                part.value,
                part.conversion,
            )

            parts.append(
                format(value, part.format_spec)
            )

    return "".join(parts)


render(template)
# => "Hello    'Ada'!"


# Custom renderers can choose different interpretation rules.
# Template strings do not automatically make arbitrary output safe.


# =============================================================================
# 36.17 Inspect any built-in type's public interface
# =============================================================================

def public_names(cls):
    return [
        name
        for name in dir(cls)
        if not name.startswith("_")
    ]


public_names(int)

public_names(float)

public_names(complex)

public_names(str)

public_names(list)

public_names(dict)

public_names(set)

public_names(bytes)

public_names(bytearray)

public_names(memoryview)


len(public_names(str))              # => 47 on Python 3.14

len(public_names(list))             # => 11

len(public_names(dict))             # => 11

len(public_names(set))              # => 17


# Inspect documentation for an individual method.

# help(str.translate)
# help(int.to_bytes)
# help(memoryview.cast)
# help(dict.setdefault)


# =============================================================================
# 37. PYTHON'S SPECIAL METHODS REFERENCE
# =============================================================================
#
# The major public data-model protocols.
# Some specialized interpreter and extension hooks are implementation-specific.
#
# =============================================================================

# -----------------------------------------------------------------------------
# 37.1 Object construction and lifetime
# -----------------------------------------------------------------------------

# __new__                 Create an instance
# __init__                Initialize an instance
# __del__                 Finalization hook


# -----------------------------------------------------------------------------
# 37.2 Representation and conversion
# -----------------------------------------------------------------------------

# __repr__                repr(obj)
# __str__                 str(obj)
# __bytes__               bytes(obj)
# __format__              format(obj, spec)
# __bool__                bool(obj)
# __hash__                hash(obj)
# __sizeof__              Direct object size
# __int__                 int(obj)
# __float__               float(obj)
# __complex__             complex(obj)
# __index__               Exact integer protocol
# __round__               round(obj)
# __trunc__               math.trunc(obj)
# __floor__               math.floor(obj)
# __ceil__                math.ceil(obj)
# __fspath__              os.fspath(obj)


# -----------------------------------------------------------------------------
# 37.3 Comparisons
# -----------------------------------------------------------------------------

# __eq__                  a == b
# __ne__                  a != b
# __lt__                  a < b
# __le__                  a <= b
# __gt__                  a > b
# __ge__                  a >= b


# -----------------------------------------------------------------------------
# 37.4 Attribute access
# -----------------------------------------------------------------------------

# __getattribute__        Attribute access
# __getattr__             Missing attribute fallback
# __setattr__             Attribute assignment
# __delattr__             Attribute deletion
# __dir__                 dir(obj)


# -----------------------------------------------------------------------------
# 37.5 Descriptors
# -----------------------------------------------------------------------------

# __get__                 Read managed attribute
# __set__                 Write managed attribute
# __delete__              Delete managed attribute
# __set_name__            Learn assigned class attribute name


# -----------------------------------------------------------------------------
# 37.6 Containers
# -----------------------------------------------------------------------------

# __len__                 len(obj)
# __length_hint__         Optional estimated length
# __getitem__             obj[key]
# __setitem__             obj[key] = value
# __delitem__             del obj[key]
# __missing__             Missing dictionary key fallback
# __contains__            value in obj
# __iter__                iter(obj)
# __next__                next(obj)
# __reversed__            reversed(obj)


# -----------------------------------------------------------------------------
# 37.7 Calling
# -----------------------------------------------------------------------------

# __call__                obj(...)


# -----------------------------------------------------------------------------
# 37.8 Arithmetic operators
# -----------------------------------------------------------------------------

# Operation       Ordinary          Reflected          In-place
#
# +               __add__           __radd__           __iadd__
# -               __sub__           __rsub__           __isub__
# *               __mul__           __rmul__           __imul__
# @               __matmul__        __rmatmul__        __imatmul__
# /               __truediv__       __rtruediv__       __itruediv__
# //              __floordiv__      __rfloordiv__      __ifloordiv__
# %               __mod__           __rmod__           __imod__
# **              __pow__           __rpow__           __ipow__
# <<              __lshift__        __rlshift__        __ilshift__
# >>              __rshift__        __rrshift__        __irshift__
# &               __and__           __rand__           __iand__
# ^               __xor__           __rxor__           __ixor__
# |               __or__            __ror__            __ior__
#
# divmod          __divmod__        __rdivmod__


# -----------------------------------------------------------------------------
# 37.9 Unary operations
# -----------------------------------------------------------------------------

# __neg__                 -obj
# __pos__                 +obj
# __abs__                 abs(obj)
# __invert__              ~obj


# -----------------------------------------------------------------------------
# 37.10 Context managers
# -----------------------------------------------------------------------------

# __enter__               Enter synchronous context
# __exit__                Exit synchronous context
# __aenter__              Enter asynchronous context
# __aexit__               Exit asynchronous context


# -----------------------------------------------------------------------------
# 37.11 Asynchronous protocols
# -----------------------------------------------------------------------------

# __await__               await obj
# __aiter__               aiter(obj)
# __anext__               anext(obj)


# -----------------------------------------------------------------------------
# 37.12 Classes and metaclasses
# -----------------------------------------------------------------------------

# __init_subclass__       Subclass initialization
# __class_getitem__       Class subscription
# __mro_entries__         Dynamic base replacement
# __prepare__             Prepare class namespace
# __instancecheck__       isinstance behavior
# __subclasscheck__       issubclass behavior
# __subclasshook__        ABC structural subclass hook


# -----------------------------------------------------------------------------
# 37.13 Copying and serialization
# -----------------------------------------------------------------------------

# __copy__                copy.copy()
# __deepcopy__            copy.deepcopy()
# __getstate__            Export object state
# __setstate__            Restore object state
# __getnewargs__          Positional reconstruction arguments
# __getnewargs_ex__       Positional and keyword reconstruction arguments
# __reduce__              Reconstruction instructions
# __reduce_ex__           Protocol-aware reconstruction instructions


# -----------------------------------------------------------------------------
# 37.14 Buffer protocol
# -----------------------------------------------------------------------------

# __buffer__              Export a buffer, Python 3.12+
# __release_buffer__      Release an exported buffer


class BufferHolder:
    def __init__(self, data):
        self.data = bytearray(data)

    def __buffer__(self, flags):
        return memoryview(self.data)

    def __release_buffer__(self, view):
        pass


holder = BufferHolder(b"ABC")

with memoryview(holder) as view:
    view.tobytes()                  # => b"ABC"


# -----------------------------------------------------------------------------
# 37.15 Important special attributes
# -----------------------------------------------------------------------------

# __class__               Instance's class
# __dict__                Attribute namespace where available
# __slots__               Declared instance storage
# __weakref__             Weak-reference support where available
# __doc__                 Documentation
# __name__                Name
# __qualname__            Qualified name
# __module__              Defining module
# __bases__               Direct base classes
# __mro__                 Method resolution order
# __annotations__         Annotations
# __annotate__            Deferred annotation machinery in modern Python
# __type_params__         Generic type parameters
# __match_args__          Positional class-pattern attributes
# __defaults__            Function positional defaults
# __kwdefaults__          Function keyword-only defaults
# __closure__             Captured cells
# __code__                Function code object
# __globals__             Function global namespace
# __wrapped__             Conventional wrapped function reference


# =============================================================================
# 38. COMPREHENSIVE PYTHON MASTERY EXAMINATION
# =============================================================================
#
# Cover the answers in Section 39.
# Predict each result before running the example.
# Explain the underlying rule.
#
# =============================================================================
# SECTION A — FOUNDATIONS
# =============================================================================

# Question 1

print(-2 ** 2)

print((-2) ** 2)


# Question 2

print(-7 // 3)

print(-7 % 3)


# Question 3

print(1 < 2 < 3)

print(1 < 2 > 3)


# Question 4

print([] or "fallback")

print("Python" and 42)

print(0 and 100)


# Question 5

print(bool("False"))

print(bool(""))

print(bool([False]))


# Question 6

print(0.1 + 0.2 == 0.3)

print(round(2.5))

print(round(3.5))


# Question 7

print("Python"[::-1])

print("Python"[1:5:2])

print("Python"[100:200])


# Question 8

print("²".isdigit())

print("²".isdecimal())

print("⅓".isnumeric())


# Question 9

print("test".strip("te"))

print("test".removeprefix("te"))


# Question 10

print(f"{42:08b}")

print(f"{1234.5:,.2f}")


# =============================================================================
# SECTION B — DATA STRUCTURES
# =============================================================================

# Question 11

matrix = [[0] * 3] * 3

matrix[0][1] = 9

print(matrix)


# Question 12

a = [[1], [2]]

b = a.copy()

b[0].append(3)

print(a)


# Question 13

a = [1, 2]

b = a

a += [3]

print(b)


# Question 14

a = [1, 2]

b = a

a = a + [3]

print(b)


# Question 15

data = {
    1: "integer",
    True: "boolean",
    1.0: "float",
}

print(len(data))

print(data[1])


# Question 16

data = dict.fromkeys(["a", "b"], [])

data["a"].append(1)

print(data)


# Question 17

iterator = iter([1, 2, 3, 4])

print(next(zip(iterator, iterator)))

print(list(iterator))


# Question 18

print(all([]))

print(any([]))


# Question 19

print(range(0, 3, 2) == range(0, 4, 2))


# Question 20

a = ([],)

try:
    a[0] += [1]
except TypeError:
    pass

print(a)


# =============================================================================
# SECTION C — FUNCTIONS, SCOPE AND ITERATORS
# =============================================================================

# Question 21

def add_item(value, items=[]):
    items.append(value)

    return items


print(add_item(1))

print(add_item(2))


# Question 22

functions = [
    lambda: i
    for i in range(3)
]

print([function() for function in functions])


# Question 23

functions = [
    lambda i=i: i
    for i in range(3)
]

print([function() for function in functions])


# Question 24

x = 10


def example():
    x = 20

    return x


print(example())

print(x)


# Question 25

def outer():
    count = 0

    def increment():
        nonlocal count

        count += 1

        return count

    return increment


counter = outer()

print(counter())

print(counter())


# Question 26

def example(a, /, b, *, c):
    return a, b, c


print(example(1, 2, c=3))

# What happens here?
#
# example(a=1, b=2, c=3)


# Question 27

def generator():
    yield 1

    return 99


iterator = generator()

print(next(iterator))

try:
    next(iterator)
except StopIteration as error:
    print(error.value)


# Question 28

values = iter([1, 2, 3])

print(sum(values))

print(sum(values))


# Question 29

values = map(
    pow,
    [2, 3],
    [3],
    strict=True,
)

print(next(values))

# What happens on the next call?
#
# next(values)


# Question 30

def decorator(function):
    def wrapper():
        return function() + 1

    return wrapper


@decorator
@decorator
def value():
    return 10


print(value())


# =============================================================================
# SECTION D — OBJECT-ORIENTED PYTHON
# =============================================================================

# Question 31

class Group:
    members = []


first = Group()

second = Group()

first.members.append("Ada")

print(second.members)


# Question 32

class Example:
    value = 10


first = Example()

second = Example()

first.value = 20

print(first.value)
print(second.value)
print(Example.value)


# Question 33

class A:
    def greet(self):
        return "A"


class B(A):
    def greet(self):
        return "B" + super().greet()


class C(A):
    def greet(self):
        return "C" + super().greet()


class D(B, C):
    pass


print(D().greet())


# Question 34

class Example:
    def __len__(self):
        return 0


print(bool(Example()))


# Question 35

class Example:
    def __bool__(self):
        return True

    def __len__(self):
        return 0


print(bool(Example()))


# Question 36

class Example:
    def __eq__(self, other):
        return isinstance(other, Example)


# What happens?

# hash(Example())


# Question 37

class Example:
    def __getattr__(self, name):
        return "missing"


example = Example()

print(example.unknown)

print(hasattr(example, "unknown"))


# Question 38

class Example:
    @property
    def value(self):
        return 42


# What happens?

# Example().value = 10


# Question 39

class Callable:
    def __call__(self, x):
        return x * 2


print(Callable()(21))


# Question 40

@dataclass(frozen=True)
class Example:
    values: list[int]


obj = Example([1, 2])

obj.values.append(3)

print(obj.values)


# =============================================================================
# SECTION E — ERRORS, FILES AND DATA
# =============================================================================

# Question 41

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


# Question 42

def example():
    values = []

    try:
        return values
    finally:
        values.append(42)


print(example())


# Question 43

try:
    1 / 0
except ArithmeticError:
    print("Arithmetic")
except ZeroDivisionError:
    print("Zero")


# Question 44

import json

data = {1: "one", "1": "text"}

print(len(data))

print(json.loads(json.dumps(data)))


# Question 45

stream = io.BytesIO(b"ABCDE")

stream.seek(2)

stream.write(b"XY")

print(stream.getvalue())


# Question 46

stream = io.StringIO("A\n\nB")

print(repr(stream.readline()))
print(repr(stream.readline()))
print(repr(stream.readline()))
print(repr(stream.readline()))


# Question 47

import re

print(re.findall(r"ana", "banana"))

print(re.findall(r"(?=(ana))", "banana"))


# Question 48

from decimal import Decimal

print(Decimal("0.1") + Decimal("0.2"))

print(Decimal(0.1) == Decimal("0.1"))


# Question 49

from datetime import timedelta

duration = timedelta(seconds=-1)

print(duration.days)

print(duration.seconds)

print(duration.total_seconds())


# Question 50

try:
    raise ExceptionGroup(
        "Batch",
        [
            ValueError(),
            TypeError(),
            ValueError(),
        ],
    )
except* ValueError as group:
    print(len(group.exceptions))
except* TypeError as group:
    print(len(group.exceptions))


# =============================================================================
# SECTION F — ADVANCED PYTHON
# =============================================================================

# Question 51

async def answer():
    return 42


async def example():
    task = asyncio.create_task(answer())

    return await task, await task


print(asyncio.run(example()))


# Question 52

async def example():
    coroutine = answer()

    await coroutine

    return await coroutine


# What happens?

# asyncio.run(example())


# Question 53

async def values():
    yield 1

    yield 2


async def example():
    iterator = values()

    return (
        await anext(iterator),
        await anext(iterator),
        await anext(iterator, "done"),
    )


print(asyncio.run(example()))


# Question 54

async def example():
    task = asyncio.create_task(
        asyncio.sleep(10)
    )

    task.cancel()

    try:
        await task
    except Exception:
        return "ordinary"
    except asyncio.CancelledError:
        return "cancelled"


print(asyncio.run(example()))


# Question 55

@cache
def data():
    return []


a = data()

a.append(1)

print(data())


# Question 56

class Example:
    pass


obj = Example()

reference = weakref.ref(obj)

alias = obj

del obj

gc.collect()

print(reference() is alias)


# Question 57

a = []

a.append(a)

print(a[0] is a)


# Question 58

with ThreadPoolExecutor(max_workers=2) as pool:
    future = pool.submit(pow, 2, 3)

    print(future.result())

    print(future.result())


# Question 59

async def example():
    return [
        await square(value)
        for value in range(3)
    ]


# Are these operations automatically concurrent?


# Question 60

# A database operation has started inside asyncio.to_thread().
#
# The task awaiting it is cancelled.
#
# Does cancellation guarantee that the database operation stops?
# Can the operation still commit?


# =============================================================================
# 39. EXAMINATION ANSWER KEY
# =============================================================================

# -----------------------------------------------------------------------------
# Answers 1–10
# -----------------------------------------------------------------------------

# 01. -4, 4
#     Exponentiation binds more tightly than unary minus on its left.

# 02. -3, 2
#     Floor division rounds downward.

# 03. True, False

# 04. "fallback", 42, 0
#     Boolean operators return selected operands.

# 05. True, False, True

# 06. False, 2, 4
#     Binary floating-point representation and ties-to-even rounding.

# 07. "nohtyP", "yh", ""

# 08. True, False, True

# 09. "s", "st"
#     strip removes matching characters from both ends.

# 10. "00101010", "1,234.50"


# -----------------------------------------------------------------------------
# Answers 11–20
# -----------------------------------------------------------------------------

# 11. [[0, 9, 0], [0, 9, 0], [0, 9, 0]]
#     The rows share one inner list.

# 12. [[1, 3], [2]]
#     Shallow copying preserves nested references.

# 13. [1, 2, 3]
#     List += mutates the list.

# 14. [1, 2]
#     List + constructs a new list.

# 15. 1, "float"
#     Equal numeric keys share the dictionary entry.

# 16. {"a": [1], "b": [1]}
#     Both keys reference the same default list.

# 17. (1, 2), [3, 4]
#     Both zip inputs consume the same iterator.

# 18. True, False

# 19. True
#     Both ranges represent the sequence 0, 2.

# 20. ([1],)
#     The nested list mutates before tuple assignment fails.


# -----------------------------------------------------------------------------
# Answers 21–30
# -----------------------------------------------------------------------------

# 21. [1], [1, 2]
#     The default list was created once.

# 22. [2, 2, 2]
#     The closures share a binding.

# 23. [0, 1, 2]
#     Each default argument captures its current value.

# 24. 20, 10

# 25. 1, 2

# 26. (1, 2, 3), then TypeError
#     a is positional-only.

# 27. 1, 99

# 28. 6, 0
#     The iterator was consumed.

# 29. 8, then ValueError
#     Strict length checking occurs during iteration.

# 30. 12
#     Both decorators add one.


# -----------------------------------------------------------------------------
# Answers 31–40
# -----------------------------------------------------------------------------

# 31. ["Ada"]
#     members is a shared class attribute.

# 32. 20, 10, 10

# 33. "BCA"
#     D's MRO proceeds through B, C, A and object.

# 34. False

# 35. True
#     __bool__ takes precedence over __len__.

# 36. TypeError
#     Defining __eq__ normally disables inherited hashing.

# 37. "missing", True
#     __getattr__ successfully returns a value.

# 38. AttributeError
#     The property has no setter.

# 39. 42

# 40. [1, 2, 3]
#     frozen=True prevents field rebinding.
#     It does not recursively freeze referenced objects.


# -----------------------------------------------------------------------------
# Answers 41–50
# -----------------------------------------------------------------------------

# 41. A, C, E

# 42. [42]

# 43. Arithmetic
#     The first matching exception handler wins.

# 44. 2, {"1": "text"}
#     JSON stringifies the integer key, producing duplicate JSON keys.

# 45. b"ABXYE"

# 46. "A\n", "\n", "B", ""

# 47. ["ana"], ["ana", "ana"]

# 48. Decimal("0.3"), False

# 49. -1, 86399, -1.0

# 50. 2, 1


# -----------------------------------------------------------------------------
# Answers 51–60
# -----------------------------------------------------------------------------

# 51. (42, 42)
#     A task retains its completed result.

# 52. RuntimeError
#     A completed native coroutine object cannot be awaited again.

# 53. (1, 2, "done")

# 54. "cancelled"
#     asyncio.CancelledError derives directly from BaseException.

# 55. [1]
#     The cached list is shared.

# 56. True
#     alias still strongly references the object.

# 57. True
#     The list contains itself.

# 58. 8, 8
#     A completed Future retains its result.

# 59. No. The comprehension awaits the operations sequentially.

# 60. Cancellation does not guarantee the running thread stops.
#     The database operation can still commit.


# =============================================================================
# 40. INDEPENDENT FINAL CAPSTONE
# =============================================================================
#
# BUILD A MULTI-PERFORMANCE OBSERVATORY MANAGEMENT SYSTEM
#
# Complete this independently before reviewing previous implementations.
# Combine concepts from all six parts.
#
# =============================================================================

# -----------------------------------------------------------------------------
# 40.1 Suggested architecture
# -----------------------------------------------------------------------------

# observatory/
# |
# +-- pyproject.toml
# +-- README.md
# +-- src/
# |   +-- observatory/
# |       +-- __init__.py
# |       +-- __main__.py
# |       +-- cli.py
# |       +-- configuration.py
# |       +-- models.py
# |       +-- errors.py
# |       +-- pricing.py
# |       +-- repository.py
# |       +-- sqlite_repository.py
# |       +-- services.py
# |       +-- waitlist.py
# |       +-- reports.py
# |       +-- importers.py
# |       +-- exporters.py
# |       +-- workers.py
# |
# +-- tests/
#     +-- test_models.py
#     +-- test_pricing.py
#     +-- test_booking.py
#     +-- test_waitlist.py
#     +-- test_database.py
#     +-- test_concurrency.py
#     +-- test_cli.py


# -----------------------------------------------------------------------------
# 40.2 Domain objects
# -----------------------------------------------------------------------------

from datetime import datetime
from enum import StrEnum


class TicketKind(StrEnum):
    ADULT = "adult"
    CHILD = "child"
    STUDENT = "student"


@dataclass(frozen=True, slots=True, order=True)
class Seat:
    row: str
    number: int

    def __post_init__(self):
        ...

    @classmethod
    def parse(cls, text: str):
        ...

    def __str__(self):
        ...


@dataclass(frozen=True, slots=True)
class Performance:
    number: int
    title: str
    starts_at: datetime
    layout: frozenset[Seat]


@dataclass(frozen=True, slots=True)
class Customer:
    number: int
    name: str
    email: str


@dataclass(frozen=True, slots=True)
class Ticket:
    seat: Seat
    kind: TicketKind


@dataclass(frozen=True, slots=True)
class Booking:
    number: int
    performance: int
    customer: int
    tickets: tuple[Ticket, ...]
    total_cents: int
    booked_at: datetime


# -----------------------------------------------------------------------------
# 40.3 Required validation
# -----------------------------------------------------------------------------

# Seat.parse("a01")                  => Seat("A", 1)

# Seat.parse(" B12 ")                => Seat("B", 12)

# Seat.parse("A0")                   => ValueError

# Seat.parse("AA1")                  => ValueError

# Seat.parse("A１２")                => ValueError


# Customer names must contain non-whitespace characters.
# Performance datetimes must be timezone-aware.
# Ticket collections must contain one through eight unique seats.
# Every seat must belong to the selected performance.
# Currency must use integer cents.
# Boolean values must be rejected where exact integers are required.


# -----------------------------------------------------------------------------
# 40.4 Pricing policies
# -----------------------------------------------------------------------------

class PricingPolicy(Protocol):
    def __call__(
        self,
        tickets: tuple[Ticket, ...],
    ) -> int:
        ...


# Adult                         1250 cents
# Child                          750 cents
# Student                       1000 cents
# Group discount                 200 cents once for four or more tickets
#
# Implement at least two replaceable pricing policies.
# Store the historical charged amount.
# Refund the historical charged amount.


# -----------------------------------------------------------------------------
# 40.5 Required exception hierarchy
# -----------------------------------------------------------------------------

class ObservatoryError(Exception):
    pass


class ValidationError(ObservatoryError):
    pass


class UnknownPerformance(ObservatoryError):
    pass


class UnknownCustomer(ObservatoryError):
    pass


class SeatOccupied(ObservatoryError):
    pass


class InvalidBooking(ObservatoryError):
    pass


class BookingAlreadyCancelled(ObservatoryError):
    pass


# -----------------------------------------------------------------------------
# 40.6 Required repository interface
# -----------------------------------------------------------------------------

class Repository(Protocol):
    def add_customer(self, customer: Customer) -> None:
        ...

    def add_performance(self, performance: Performance) -> None:
        ...

    def get_booking(self, number: int) -> Booking:
        ...

    def available_seats(self, performance: int) -> frozenset[Seat]:
        ...

    def save_booking(self, booking: Booking) -> None:
        ...

    def cancel_booking(self, number: int) -> int:
        ...


# Implement both:
#
# MemoryRepository
# SQLiteRepository


# -----------------------------------------------------------------------------
# 40.7 Database requirements
# -----------------------------------------------------------------------------

# customers
#     id
#     name
#     email
#
# performances
#     id
#     title
#     starts_at
#
# seats
#     performance_id
#     seat
#
# bookings
#     id
#     performance_id
#     customer_id
#     total_cents
#     booked_at
#     cancelled_at
#
# tickets
#     booking_id
#     performance_id
#     seat
#     kind
#     released
#
# waiting_list
#     id
#     performance_id
#     customer_id
#     joined_at
#
# events
#     id
#     event_type
#     created_at
#     payload


# Ensure the performance on a ticket agrees with its booking.
# Enforce this with suitable foreign keys or an equivalent schema.


# Required uniqueness rule:
#
# CREATE UNIQUE INDEX active_ticket
# ON tickets(performance_id, seat)
# WHERE released = 0;


# -----------------------------------------------------------------------------
# 40.8 Waiting-list behavior
# -----------------------------------------------------------------------------

# Preserve FIFO order for eligible requests.
# Prevent duplicate active waiting-list entries.
# Promote an eligible customer when seats are released.
# Keep promotion and seat assignment transactionally consistent.
# Record the promotion event.
# Define handling for requests needing multiple seats.


# -----------------------------------------------------------------------------
# 40.9 Event processing
# -----------------------------------------------------------------------------

# Store and process:
#
# CUSTOMER_CREATED
# PERFORMANCE_CREATED
# BOOKING_CREATED
# BOOKING_CANCELLED
# CUSTOMER_WAITLISTED
# CUSTOMER_PROMOTED
#
# Build a lazy event iterator.
# Calculate historical occupancy without loading every event into memory.
# Detect inconsistent event sequences.


# -----------------------------------------------------------------------------
# 40.10 Data import and export
# -----------------------------------------------------------------------------

# Import customers from CSV.
# Import performances from JSON.
# Reject duplicate JSON keys.
# Collect row validation failures into an ExceptionGroup.
# Report source filenames and line numbers.
# Roll back failed imports.
# Export sales reports to CSV.
# Export event history as JSON Lines.
# Support safe replacement of existing export files.


# -----------------------------------------------------------------------------
# 40.11 Concurrency requirements
# -----------------------------------------------------------------------------

# Run twenty simultaneous buyers for one final seat.
# Exactly one buyer may obtain the seat.
# Remaining buyers receive an appropriate conflict outcome.
# No failed sale leaves a partially committed booking.
#
# Run purchases for independent performances.
# The same seat name may be sold once per performance.
#
# Use bounded asynchronous processing.
# Ensure workers close their own database connections.
# Distinguish validation errors from operational failures.
# Handle caller cancellation deliberately.


# -----------------------------------------------------------------------------
# 40.12 Idempotent requests
# -----------------------------------------------------------------------------

# Give each purchase request a unique application request ID.
#
# Repeating the same successful request must not create a second sale.
# Reusing the ID with different order details must be rejected.
# Store the request ID and purchase result transactionally.
# Test a client disconnect after the transaction commits.


# -----------------------------------------------------------------------------
# 40.13 Reporting
# -----------------------------------------------------------------------------

@dataclass(frozen=True, slots=True)
class Report:
    performance: int
    capacity: int
    occupied: int
    available: int
    waiting: int
    charged_cents: int
    refunded_cents: int
    net_cents: int


# Required relationships:
#
# occupied + available == capacity
#
# charged_cents - refunded_cents == net_cents
#
# No active seat has more than one owner.
#
# Cancelled bookings remain historically visible.


# -----------------------------------------------------------------------------
# 40.14 Command-line interface
# -----------------------------------------------------------------------------

# python -m observatory add-customer ...
#
# python -m observatory add-performance ...
#
# python -m observatory performances
#
# python -m observatory free --performance 1
#
# python -m observatory book --performance 1 ...
#
# python -m observatory cancel 12
#
# python -m observatory waitlist --performance 1
#
# python -m observatory report --performance 1
#
# python -m observatory import-customers customers.csv
#
# python -m observatory export-sales sales.csv
#
# python -m observatory backup backup.sqlite3
#
# python -m observatory history


# -----------------------------------------------------------------------------
# 40.15 Required automated tests
# -----------------------------------------------------------------------------

# 01. Valid seat parsing
# 02. Invalid seat parsing
# 03. Normalized duplicate seats
# 04. Empty customer names
# 05. Invalid performance dates
# 06. Naive datetime rejection
# 07. Single adult price
# 08. Single child price
# 09. Single student price
# 10. Three-ticket discount boundary
# 11. Four-ticket discount boundary
# 12. Eight-ticket maximum
# 13. Nine-ticket rejection
# 14. Mixed-ticket pricing
# 15. Unknown performance
# 16. Unknown customer
# 17. Successful reservation
# 18. Occupied seat rejection
# 19. Partial-order rollback
# 20. Cancellation
# 21. Duplicate cancellation
# 22. Historical refund after price changes
# 23. Seat resale
# 24. Stale cancellation after resale
# 25. Same seat on independent performances
# 26. FIFO waiting-list behavior
# 27. Duplicate waiting-list rejection
# 28. Automatic promotion
# 29. Database persistence after reopening
# 30. Valid CSV import
# 31. Malformed CSV import
# 32. Atomic import rollback
# 33. Duplicate JSON keys
# 34. JSON Lines round trip
# 35. Historical revenue reports
# 36. Concurrent final-seat buyers
# 37. Concurrent cancellation attempts
# 38. Database lock handling
# 39. Asynchronous batch limits
# 40. Cancellation during worker execution
# 41. Repeated application request IDs
# 42. Conflicting application request IDs
# 43. CLI success statuses
# 44. CLI failure statuses
# 45. Database backup and restoration
# 46. Time-zone transition behavior
# 47. Invalid configuration
# 48. Resource cleanup after errors
# 49. Installed wheel execution
# 50. Event replay consistency


# -----------------------------------------------------------------------------
# 40.16 Performance requirements
# -----------------------------------------------------------------------------

# Generate a reproducible dataset.
# Measure booking and cancellation throughput.
# Profile the reporting functions.
# Inspect SQLite query plans.
# Compare indexed and unindexed queries.
# Measure peak memory during a large import.
# Compare sequential and concurrent processing.
# Explain measurement limitations.
# Verify correctness after every optimization.


# -----------------------------------------------------------------------------
# 40.17 Professional requirements
# -----------------------------------------------------------------------------

# Include a README.
# Include a pyproject.toml.
# Expose an installed command-line entry point.
# Use clear type annotations on public interfaces.
# Run static analysis.
# Run an automated test suite.
# Build a wheel.
# Install the wheel into a clean environment.
# Document the application's transaction boundaries.
# Document recovery procedures.
# Demonstrate both successful and unsuccessful workflows.


# =============================================================================
# 41. FINAL MASTERY CHECKLIST
# =============================================================================

# -----------------------------------------------------------------------------
# PART 1 — LANGUAGE FOUNDATIONS
# -----------------------------------------------------------------------------

# [ ] Explain objects, names, identity, equality and mutability.
# [ ] Understand Python's lexical syntax and indentation rules.
# [ ] Use arithmetic, comparison, logical and bitwise operators.
# [ ] Predict operator precedence and associativity.
# [ ] Explain truthiness and short-circuit evaluation.
# [ ] Use int, float, complex, bool and None.
# [ ] Understand floating-point limitations.
# [ ] Use Unicode strings and all 47 public string methods.
# [ ] Use indexing, slicing and formatting.
# [ ] Handle numeric conversions and invalid input.
# [ ] Write conditional logic without unnecessary complexity.


# -----------------------------------------------------------------------------
# PART 2 — DATA STRUCTURES AND CONTROL FLOW
# -----------------------------------------------------------------------------

# [ ] Use lists, tuples, ranges and slices.
# [ ] Use dictionaries and dynamic dictionary views.
# [ ] Use sets and frozensets.
# [ ] Use bytes, bytearray and memoryview.
# [ ] Explain aliasing and shallow versus deep copying.
# [ ] Explain hashability and dictionary key equality.
# [ ] Use for, while, break, continue and loop else.
# [ ] Write comprehensions and generator expressions.
# [ ] Use iterable unpacking and structural pattern matching.
# [ ] Choose stacks, queues, heaps and appropriate mappings.
# [ ] Analyze ordinary time and space complexity.
# [ ] Traverse trees and graphs.


# -----------------------------------------------------------------------------
# PART 3 — FUNCTIONS AND PROGRAM ORGANIZATION
# -----------------------------------------------------------------------------

# [ ] Use every parameter category.
# [ ] Explain argument binding and unpacking.
# [ ] Understand default argument evaluation.
# [ ] Explain local, enclosing, global and built-in scopes.
# [ ] Work with closures and nonlocal.
# [ ] Implement decorators with preserved metadata.
# [ ] Use recursion appropriately.
# [ ] Implement iterators and generators.
# [ ] Explain yield, send, throw, close and yield from.
# [ ] Use itertools, functools and operator.
# [ ] Organize modules and packages.
# [ ] Understand the import system and __main__.


# -----------------------------------------------------------------------------
# PART 4 — OBJECT-ORIENTED PYTHON
# -----------------------------------------------------------------------------

# [ ] Design classes with clear invariants.
# [ ] Explain __new__ and __init__.
# [ ] Distinguish instance, class and static methods.
# [ ] Explain inheritance and the method resolution order.
# [ ] Use cooperative super().
# [ ] Implement properties and descriptors.
# [ ] Implement Python's operator protocols.
# [ ] Understand reflected and in-place operations.
# [ ] Design hashable value objects.
# [ ] Implement iteration and container protocols.
# [ ] Use dataclasses, enums and slots appropriately.
# [ ] Understand abstract classes and structural protocols.
# [ ] Use generics and type annotations.
# [ ] Explain class creation hooks and metaclasses.
# [ ] Understand template strings and interpolation objects.


# -----------------------------------------------------------------------------
# PART 5 — RELIABLE REAL-WORLD PROGRAMS
# -----------------------------------------------------------------------------

# [ ] Explain the built-in exception hierarchy.
# [ ] Write precise exception handlers.
# [ ] Preserve exception causes and tracebacks.
# [ ] Handle multiple simultaneous failures.
# [ ] Create and use context managers.
# [ ] Use text, binary and buffered file operations.
# [ ] Explain encoding and newline behavior.
# [ ] Use pathlib, shutil and temporary files.
# [ ] Read, write and validate JSON and CSV.
# [ ] Understand safe and unsafe serialization.
# [ ] Write and debug regular expressions.
# [ ] Use Decimal, Fraction and mathematical functions.
# [ ] Work with aware datetimes and time zones.
# [ ] Build command-line applications.
# [ ] Use external processes safely.
# [ ] Implement SQLite transactions.
# [ ] Handle HTTP responses and external data.
# [ ] Use logging and debugging tools.
# [ ] Write isolated unit and integration tests.
# [ ] Mock dependencies appropriately.


# -----------------------------------------------------------------------------
# PART 6 — ADVANCED AND PROFESSIONAL PYTHON
# -----------------------------------------------------------------------------

# [ ] Explain concurrency and parallelism.
# [ ] Understand coroutine creation and execution.
# [ ] Implement the awaitable protocol.
# [ ] Implement asynchronous iterators and generators.
# [ ] Use aiter and anext.
# [ ] Create asynchronous context managers.
# [ ] Manage tasks and futures.
# [ ] Use TaskGroup, gather, wait and as_completed.
# [ ] Handle cancellation and timeouts correctly.
# [ ] Build bounded producer-consumer pipelines.
# [ ] Move blocking work off the event loop.
# [ ] Use context variables.
# [ ] Create and coordinate threads.
# [ ] Protect shared state using locks.
# [ ] Recognize race conditions and deadlocks.
# [ ] Use multiprocessing and executors.
# [ ] Explain the GIL and free-threaded CPython.
# [ ] Understand multiple interpreters.
# [ ] Explain object lifetime and cyclic garbage collection.
# [ ] Use weak references correctly.
# [ ] Inspect Python syntax trees and CPython bytecode.
# [ ] Benchmark and profile representative workloads.
# [ ] Optimize algorithms before micro-optimizing expressions.
# [ ] Use caching without introducing shared-state bugs.
# [ ] Manage virtual environments.
# [ ] Package and install applications.
# [ ] Use formatting, linting and static type checking.
# [ ] Configure automated testing.
# [ ] Build and verify an installable wheel.
# [ ] Design a persistent application with concurrent users.
# [ ] Explain all 71 documented built-in functions.


# =============================================================================
# FINAL BUILT-IN FUNCTION ACCOUNTING
# =============================================================================

# PART 1 — 25
#
# abs           ascii         bin           bool
# chr           complex       dir           divmod
# float         format        help          hex
# id            input         int           isinstance
# len           oct           ord           pow
# print         repr          round         str
# type


# PART 2 — 20
#
# all           any           bytearray     bytes
# dict          enumerate     frozenset     hash
# list          max           memoryview    min
# range         reversed      set           slice
# sorted        sum           tuple         zip


# PART 3 — 8
#
# callable      filter        globals       iter
# locals        map           next          __import__


# PART 4 — 11
#
# classmethod   delattr       getattr       hasattr
# issubclass    object        property      setattr
# staticmethod  super         vars


# PART 5 — 5
#
# breakpoint    compile       eval          exec
# open


# PART 6 — 2
#
# aiter         anext


# TOTAL         25 + 20 + 8 + 11 + 5 + 2
#
#               71 / 71


# =============================================================================
# OFFICIAL REFERENCES FOR CONTINUED STUDY
# =============================================================================

# Python 3.14 documentation
# https://docs.python.org/3.14/
#
# Language reference
# https://docs.python.org/3.14/reference/
#
# Built-in functions
# https://docs.python.org/3.14/library/functions.html
#
# Built-in types
# https://docs.python.org/3.14/library/stdtypes.html
#
# Data model
# https://docs.python.org/3.14/reference/datamodel.html
#
# Standard library
# https://docs.python.org/3.14/library/
#
# asyncio
# https://docs.python.org/3.14/library/asyncio.html
#
# Threading
# https://docs.python.org/3.14/library/threading.html
#
# Multiprocessing
# https://docs.python.org/3.14/library/multiprocessing.html
#
# Free-threaded Python
# https://docs.python.org/3.14/howto/free-threading-python.html
#
# Python packaging
# https://packaging.python.org/
#
# Python typing specification
# https://typing.python.org/
#
# Python Enhancement Proposals
# https://peps.python.org/
#
# CPython implementation
# https://github.com/python/cpython


# =============================================================================
# HOW TO ASSESS YOUR MASTERY
# =============================================================================

# Stage 1 — Recognition
#
# You can read an unfamiliar Python expression and explain its behavior.


# Stage 2 — Prediction
#
# You can predict output, exceptions, mutations and execution order.


# Stage 3 — Implementation
#
# You can implement a solution independently using appropriate data structures.


# Stage 4 — Debugging
#
# You can identify the underlying cause of an unfamiliar failure.


# Stage 5 — Design
#
# You can organize a substantial application into maintainable components.


# Stage 6 — Reliability
#
# You can demonstrate correctness under invalid input, concurrency,
# partial failure, cancellation and persistent storage.


# Stage 7 — Professional independence
#
# You can consult specifications, evaluate trade-offs, measure performance,
# explain implementation decisions and maintain other people's Python code.


# Complete the examination without looking at the answers.
# Complete the capstone without copying the observatory implementation.
# Write tests that try to break your design.
# Explain every failure you encounter.
# Revisit any checklist item you cannot demonstrate independently.


# =============================================================================
# PYTHON IN SIX PARTS — COURSE COMPLETE
# =============================================================================
#
# 1. Foundations, syntax and primitive types
# 2. Data structures, iteration and control flow
# 3. Functions, generators, decorators and modules
# 4. Object-oriented programming and the Python data model
# 5. Reliable applications, external data and testing
# 6. Concurrency, internals, performance and professional development
#
# All 71 documented built-in functions reviewed.
# Core built-in primitive and container public interfaces reviewed.
# Six progressive project stages.
# Sixty-question final examination.
# Independent capstone with fifty test requirements.
#
# Reading provides knowledge.
# Independent implementation, debugging and repeated practice build mastery.
#
# =============================================================================
# END OF PART 6 OF 6
# =============================================================================