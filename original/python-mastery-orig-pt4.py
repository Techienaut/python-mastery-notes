# =============================================================================
# PYTHON IN SIX PARTS
# PART 4 OF 6 — OBJECT-ORIENTED PROGRAMMING AND THE PYTHON DATA MODEL
# =============================================================================
# Python 3.14
#
# Read examples individually, from top to bottom.
# => indicates a result.
# Error examples are intentional.
# Class names are occasionally reused to demonstrate alternative designs.
#
# =============================================================================
# CONTENTS
# =============================================================================
#
# 01. Objects, classes and instances
# 02. Defining classes
# 03. Instance attributes and class attributes
# 04. Instance methods and self
# 05. Constructors and initialization
# 06. Class methods and static methods
# 07. Attribute access and introspection
# 08. Encapsulation and name mangling
# 09. Properties, getters, setters and deleters
# 10. Inheritance
# 11. Method overriding and super()
# 12. Multiple inheritance and method resolution order
# 13. Composition, aggregation and delegation
# 14. Polymorphism and duck typing
# 15. Abstract base classes
# 16. Protocols and structural typing
# 17. The Python data model
# 18. Object representation
# 19. Equality, ordering and hashing
# 20. Arithmetic and operator overloading
# 21. Numeric conversion protocols
# 22. Truthiness and container protocols
# 23. Custom sequences, mappings and iterators
# 24. Callable objects
# 25. Object creation with __new__
# 26. Attribute interception
# 27. Descriptors
# 28. __slots__, weak references and object lifetime
# 29. Copying, replacement and object state
# 30. Dataclasses
# 31. Enumerations
# 32. Class decorators and subclass initialization
# 33. Metaclasses and dynamic class creation
# 34. Runtime types and advanced introspection
# 35. Type hints and static typing
# 36. Generics and advanced typing
# 37. Class pattern matching
# 38. Additional Python protocols
# 39. Template strings
# 40. Object-oriented design patterns
# 41. Complete observatory application project
# 42. Mastery exercises


# =============================================================================
# 1. OBJECTS, CLASSES AND INSTANCES
# =============================================================================

# Everything in Python is an object.

42
3.14
"Python"
[1, 2, 3]
{"name": "Ada"}
True
None

# Every object has an identity, a type and a value.

x = 42

id(x)                           # Unique identity during its lifetime
type(x)                         # => <class 'int'>
x                               # => 42

# Objects can possess attributes and methods.

x.real                          # => 42
x.imag                          # => 0

x.bit_length()                  # => 6
x.bit_count()                   # => 3

"Python".upper()                # => 'PYTHON'

[1, 2, 3].count(2)              # => 1

# A class defines a type of object.
# An instance is an object belonging to a class.

isinstance(42, int)             # => True
isinstance("Ada", str)          # => True
isinstance([], list)            # => True

# Classes are themselves objects.

type(int)                       # => <class 'type'>
type(str)                       # => <class 'type'>
type(list)                      # => <class 'type'>
type(type)                      # => <class 'type'>

# object is the root of Python's ordinary class hierarchy.

isinstance(42, object)          # => True
isinstance("Ada", object)       # => True
isinstance(None, object)        # => True
isinstance(int, object)         # => True

issubclass(int, object)         # => True
issubclass(bool, int)           # => True
issubclass(bool, object)        # => True

issubclass(object, object)      # => True

# object() creates a minimal object.

a = object()
b = object()

a == b                          # => False
a is b                          # => False

a is a                          # => True

# a.name = "Ada"                # AttributeError

# Plain object instances have no instance dictionary.


# =============================================================================
# 2. DEFINING CLASSES
# =============================================================================

# class ClassName:
#     class_body

class Person:
    pass


Person                          # => <class '__main__.Person'>

type(Person)                    # => <class 'type'>

# Instantiate the class by calling it.

p = Person()

type(p)                         # => <class '__main__.Person'>

isinstance(p, Person)           # => True
isinstance(p, object)           # => True

p.__class__ is Person           # => True

Person.__name__                 # => 'Person'
Person.__module__               # => '__main__' when defined directly

# Explicitly inheriting object is equivalent.

class Person(object):
    pass


# Empty classes can use pass or Ellipsis.

class Empty:
    pass


class Placeholder:
    ...


# A one-line class is legal.

class Example: pass


# -----------------------------------------------------------------------------
# 2.1 Creating multiple instances
# -----------------------------------------------------------------------------

class Person:
    pass


ada = Person()
grace = Person()

ada is grace                    # => False
ada == grace                    # => False

type(ada) is type(grace)        # => True

# Ordinary user-defined classes use identity-based equality by default.


# -----------------------------------------------------------------------------
# 2.2 Adding attributes dynamically
# -----------------------------------------------------------------------------

ada.name = "Ada"
ada.age = 25

grace.name = "Grace"
grace.age = 30

ada.name                        # => 'Ada'
grace.name                      # => 'Grace'

ada.age += 1

ada.age                         # => 26
grace.age                       # => 30

# ada.country                   # AttributeError

ada.country = "UK"

ada.country                     # => 'UK'

del ada.country

# ada.country                   # AttributeError


# -----------------------------------------------------------------------------
# 2.3 Instance namespaces
# -----------------------------------------------------------------------------

vars(ada)

# => {'name': 'Ada', 'age': 26}

ada.__dict__

# => {'name': 'Ada', 'age': 26}

vars(ada) is ada.__dict__       # => True

# Ordinary instances store attributes in an instance dictionary.

ada.__dict__["city"] = "London"

ada.city                        # => 'London'

vars(ada)["age"] = 100

ada.age                         # => 100

# Direct namespace manipulation can bypass intended APIs.
# Some classes use other storage mechanisms.


# -----------------------------------------------------------------------------
# 2.4 Class bodies execute immediately
# -----------------------------------------------------------------------------

class Example:
    print("Creating the class")

    x = 10
    y = x * 2

# Creating the class

Example.x                       # => 10
Example.y                       # => 20

# Creating an instance does not execute the class body again.

a = Example()
b = Example()

# No additional output.

# Conditional class definitions

debug = True

class Configuration:
    if debug:
        level = "DEBUG"
    else:
        level = "INFO"


Configuration.level             # => 'DEBUG'


# =============================================================================
# 3. INSTANCE ATTRIBUTES AND CLASS ATTRIBUTES
# =============================================================================

# Class attributes belong to the class namespace.

class Dog:
    species = "Canis familiaris"


a = Dog()
b = Dog()

Dog.species                     # => 'Canis familiaris'
a.species                       # => 'Canis familiaris'
b.species                       # => 'Canis familiaris'

vars(a)                         # => {}

# The instances obtain species through attribute lookup.


# -----------------------------------------------------------------------------
# 3.1 Updating a class attribute
# -----------------------------------------------------------------------------

Dog.species = "Domestic dog"

a.species                       # => 'Domestic dog'
b.species                       # => 'Domestic dog'


# -----------------------------------------------------------------------------
# 3.2 Shadowing a class attribute
# -----------------------------------------------------------------------------

a.species = "Special dog"

a.species                       # => 'Special dog'
b.species                       # => 'Domestic dog'
Dog.species                     # => 'Domestic dog'

vars(a)                         # => {'species': 'Special dog'}

del a.species

a.species                       # => 'Domestic dog'

# Removing the instance attribute reveals the class attribute again.

# del b.species                 # AttributeError

# b has no instance attribute named species.


# -----------------------------------------------------------------------------
# 3.3 The shared mutable class attribute trap
# -----------------------------------------------------------------------------

class Student:
    subjects = []


ada = Student()
grace = Student()

ada.subjects.append("Python")

ada.subjects                    # => ['Python']
grace.subjects                  # => ['Python']

ada.subjects is grace.subjects  # => True

# The list is stored once in the class.

# Use instance initialization for independent mutable state.

class Student:
    def __init__(self):
        self.subjects = []


ada = Student()
grace = Student()

ada.subjects.append("Python")

ada.subjects                    # => ['Python']
grace.subjects                  # => []

ada.subjects is grace.subjects  # => False


# -----------------------------------------------------------------------------
# 3.4 Reading and modifying numeric class attributes
# -----------------------------------------------------------------------------

class Counter:
    count = 0


a = Counter()
b = Counter()

a.count += 1

a.count                         # => 1
b.count                         # => 0
Counter.count                   # => 0

# Equivalent to reading a.count, adding 1 and assigning to a.count.

Counter.count += 1

Counter.count                   # => 1
b.count                         # => 1

Counter.count += 1

a.count                         # => 1
b.count                         # => 2


# =============================================================================
# 4. INSTANCE METHODS AND SELF
# =============================================================================

# Functions defined inside a class can become bound methods.

class Person:
    def greet(self):
        return "Hello!"


p = Person()

p.greet()                       # => 'Hello!'

Person.greet(p)                 # => 'Hello!'

# p.greet() supplies p as the first argument automatically.

# Person.greet()                # TypeError, missing self


# -----------------------------------------------------------------------------
# 4.1 Accessing instance data
# -----------------------------------------------------------------------------

class Person:
    def greet(self):
        return f"Hello, I am {self.name}"


ada = Person()
ada.name = "Ada"

grace = Person()
grace.name = "Grace"

ada.greet()                     # => 'Hello, I am Ada'
grace.greet()                   # => 'Hello, I am Grace'


# -----------------------------------------------------------------------------
# 4.2 self is a convention
# -----------------------------------------------------------------------------

class Example:
    def identify(this):
        return this


e = Example()

e.identify() is e               # => True

# Python permits another parameter name.
# Use self consistently in ordinary instance methods.


# -----------------------------------------------------------------------------
# 4.3 Methods calling other methods
# -----------------------------------------------------------------------------

class Rectangle:
    def area(self):
        return self.width * self.height

    def description(self):
        return f"Area = {self.area()}"


r = Rectangle()

r.width = 4
r.height = 5

r.area()                        # => 20
r.description()                 # => 'Area = 20'


# -----------------------------------------------------------------------------
# 4.4 Bound methods
# -----------------------------------------------------------------------------

class Calculator:
    def add(self, a, b):
        return a + b


calculator = Calculator()

method = calculator.add

method(2, 3)                    # => 5

method.__self__ is calculator   # => True
method.__func__ is Calculator.add
# => True

Calculator.add(calculator, 2, 3)

# => 5

type(Calculator.add)            # => <class 'function'>
type(calculator.add)            # => <class 'method'>

# Repeated attribute access can produce distinct bound method objects.

calculator.add is calculator.add
# => False for ordinary Python methods

calculator.add == calculator.add
# => True


# -----------------------------------------------------------------------------
# 4.5 Functions assigned directly to an instance
# -----------------------------------------------------------------------------

class Example:
    pass


e = Example()

e.greet = lambda: "Hello"

e.greet()                       # => 'Hello'

# A function stored directly on the instance receives no automatic self.

def describe(self):
    return self.name


e.name = "Ada"

e.describe = describe

# e.describe()                  # TypeError

e.describe(e)                   # => 'Ada'

# Bind a method explicitly.

from types import MethodType

e.describe = MethodType(describe, e)

e.describe()                    # => 'Ada'


# -----------------------------------------------------------------------------
# 4.6 Returning self for method chaining
# -----------------------------------------------------------------------------

class Builder:
    def __init__(self):
        self.parts = []

    def add(self, text):
        self.parts.append(text)
        return self

    def build(self):
        return " ".join(self.parts)


builder = Builder()

builder.add("Hello").add("Python").add("World").build()

# => 'Hello Python World'


# =============================================================================
# 5. CONSTRUCTORS AND INITIALIZATION
# =============================================================================

# __new__ creates an instance.
# __init__ initializes the newly created instance.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, I am {self.name}"


ada = Person("Ada", 25)

ada.name                        # => 'Ada'
ada.age                         # => 25

ada.greet()                     # => 'Hello, I am Ada'

vars(ada)                       # => {'name': 'Ada', 'age': 25}

# Person()                      # TypeError, missing arguments

Person(age=30, name="Grace")


# -----------------------------------------------------------------------------
# 5.1 Default and keyword-only constructor arguments
# -----------------------------------------------------------------------------

class User:
    def __init__(self, name, *, active=True, admin=False):
        self.name = name
        self.active = active
        self.admin = admin


u = User("Ada")

u.active                        # => True
u.admin                         # => False

u = User("Grace", admin=True)

u.admin                         # => True

# User("Ada", True, False)      # TypeError


# -----------------------------------------------------------------------------
# 5.2 Constructor validation
# -----------------------------------------------------------------------------

class Ticket:
    def __init__(self, quantity):
        if type(quantity) is not int:
            raise TypeError("Quantity must be an integer")

        if not 1 <= quantity <= 8:
            raise ValueError("Quantity must be between 1 and 8")

        self.quantity = quantity


Ticket(4).quantity              # => 4

# Ticket(0)                     # ValueError
# Ticket(9)                     # ValueError
# Ticket(2.5)                   # TypeError
# Ticket(True)                  # TypeError

# isinstance(True, int) is True.
# Exact type checking here deliberately excludes bool.


# -----------------------------------------------------------------------------
# 5.3 __init__ must return None
# -----------------------------------------------------------------------------

class Broken:
    def __init__(self):
        return 42


# Broken()
# TypeError, __init__ should return None.

class Valid:
    def __init__(self):
        self.value = 42
        return None


Valid().value                   # => 42


# -----------------------------------------------------------------------------
# 5.4 Avoiding mutable constructor defaults
# -----------------------------------------------------------------------------

class Incorrect:
    def __init__(self, items=[]):
        self.items = items


a = Incorrect()
b = Incorrect()

a.items.append(1)

b.items                         # => [1]


class Correct:
    def __init__(self, items=None):
        self.items = [] if items is None else list(items)


a = Correct()
b = Correct()

a.items.append(1)

b.items                         # => []

original = [1, 2]

c = Correct(original)

c.items.append(3)

original                        # => [1, 2]

# The constructor also copied the supplied outer collection.


# =============================================================================
# 6. CLASS METHODS AND STATIC METHODS
# =============================================================================

# Instance methods receive self.
# Class methods receive cls.
# Static methods receive no implicit first argument.


# -----------------------------------------------------------------------------
# 6.1 Instance methods
# -----------------------------------------------------------------------------

class Example:
    def instance_method(self):
        return self


e = Example()

e.instance_method() is e       # => True


# -----------------------------------------------------------------------------
# 6.2 @classmethod
# -----------------------------------------------------------------------------

class Example:
    @classmethod
    def class_method(cls):
        return cls


e = Example()

Example.class_method() is Example
# => True

e.class_method() is Example
# => True

Example.class_method.__self__ is Example
# => True


# -----------------------------------------------------------------------------
# 6.3 Alternative constructors
# -----------------------------------------------------------------------------

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, text):
        name, age = text.split(",")
        return cls(name.strip(), int(age))

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["age"])


ada = Person.from_string("Ada,25")

ada.name                        # => 'Ada'
ada.age                         # => 25

grace = Person.from_dict({
    "name": "Grace",
    "age": 30,
})

grace.name                      # => 'Grace'

# cls preserves inheritance.

class Student(Person):
    pass


student = Student.from_string("Alan,20")

type(student)                   # => <class '__main__.Student'>


# -----------------------------------------------------------------------------
# 6.4 Class-level shared state
# -----------------------------------------------------------------------------

class Employee:
    count = 0

    def __init__(self, name):
        self.name = name
        Employee.count += 1

    @classmethod
    def total(cls):
        return cls.count


a = Employee("Ada")
b = Employee("Grace")

Employee.total()                # => 2
a.total()                       # => 2


# -----------------------------------------------------------------------------
# 6.5 @staticmethod
# -----------------------------------------------------------------------------

class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def is_even(number):
        return number % 2 == 0


Calculator.add(2, 3)            # => 5
Calculator.is_even(4)           # => True

calculator = Calculator()

calculator.add(10, 20)          # => 30

# No automatic self or cls.

Calculator.add is calculator.add
# => True for this ordinary static method


# -----------------------------------------------------------------------------
# 6.6 Combining all three method types
# -----------------------------------------------------------------------------

class Temperature:
    def __init__(self, celsius):
        if not self.is_valid(celsius):
            raise ValueError("Below absolute zero")

        self.celsius = celsius

    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    @classmethod
    def from_fahrenheit(cls, fahrenheit):
        return cls((fahrenheit - 32) * 5 / 9)

    @staticmethod
    def is_valid(celsius):
        return celsius >= -273.15


t = Temperature(100)

t.fahrenheit()                  # => 212.0

t = Temperature.from_fahrenheit(32)

t.celsius                       # => 0.0

Temperature.is_valid(-300)      # => False

# Method type      Implicit argument    Typical purpose
#
# Instance         self                 Instance behavior
# Class            cls                  Alternative constructors
# Static           None                 Related utility operations


# =============================================================================
# 7. ATTRIBUTE ACCESS AND INTROSPECTION
# =============================================================================

class User:
    role = "member"

    def __init__(self, name):
        self.name = name


user = User("Ada")


# -----------------------------------------------------------------------------
# 7.1 getattr(object, name, default)
# -----------------------------------------------------------------------------

getattr(user, "name")             # => 'Ada'
getattr(user, "role")             # => 'member'

getattr(user, "age", 0)           # => 0
getattr(user, "missing", None)    # => None

# getattr(user, "missing")        # AttributeError

attribute = "name"

getattr(user, attribute)          # => 'Ada'

# Dynamic method calls

getattr("hello", "upper")()       # => 'HELLO'

# Attribute names need only be strings.

setattr(user, "first-name", "Ada")

getattr(user, "first-name")       # => 'Ada'

# user.first-name would be parsed as subtraction.


# -----------------------------------------------------------------------------
# 7.2 setattr(object, name, value)
# -----------------------------------------------------------------------------

setattr(user, "age", 25)

user.age                          # => 25

setattr(user, "age", 30)

user.age                          # => 30

# Equivalent to user.age = 30 for this name.


# -----------------------------------------------------------------------------
# 7.3 hasattr(object, name)
# -----------------------------------------------------------------------------

hasattr(user, "name")             # => True
hasattr(user, "country")          # => False

# hasattr performs attribute lookup.
# It treats AttributeError as an absent attribute.

class Example:
    @property
    def broken(self):
        raise AttributeError("Internal failure")


hasattr(Example(), "broken")      # => False

# Other exception types can propagate.


# -----------------------------------------------------------------------------
# 7.4 delattr(object, name)
# -----------------------------------------------------------------------------

delattr(user, "age")

hasattr(user, "age")              # => False

# delattr(user, "age")            # AttributeError


# -----------------------------------------------------------------------------
# 7.5 vars(), dir() and __dict__
# -----------------------------------------------------------------------------

user = User("Ada")

vars(user)                        # => {'name': 'Ada'}

vars(User)                        # Class namespace

type(vars(User))                  # => <class 'mappingproxy'>

"name" in vars(user)              # => True
"role" in vars(user)              # => False

"role" in dir(user)               # => True

# dir() includes available class and inherited names.
# Its output is intended for discovery and can be customized.

vars()                            # Current local namespace

# vars(42)                        # TypeError, no __dict__

# The class namespace proxy is read-only.

# User.__dict__["role"] = "admin" # TypeError

User.role = "admin"

user.role                         # => 'admin'


# -----------------------------------------------------------------------------
# 7.6 type() versus isinstance() versus issubclass()
# -----------------------------------------------------------------------------

class Animal:
    pass


class Dog(Animal):
    pass


dog = Dog()

type(dog) is Dog                  # => True
type(dog) is Animal               # => False

isinstance(dog, Dog)              # => True
isinstance(dog, Animal)           # => True
isinstance(dog, object)           # => True

issubclass(Dog, Animal)           # => True
issubclass(Animal, Dog)           # => False
issubclass(Dog, Dog)              # => True

isinstance(dog, (Dog, str))       # => True
isinstance(dog, Dog | str)        # => True

issubclass(Dog, Animal | str)     # => True

# issubclass(dog, Animal)         # TypeError, first argument must be a class


# =============================================================================
# 8. ENCAPSULATION AND NAME MANGLING
# =============================================================================

# -----------------------------------------------------------------------------
# 8.1 Public attributes
# -----------------------------------------------------------------------------

class Person:
    def __init__(self, name):
        self.name = name


p = Person("Ada")

p.name                           # => 'Ada'
p.name = "Grace"


# -----------------------------------------------------------------------------
# 8.2 Single leading underscore
# -----------------------------------------------------------------------------

class Account:
    def __init__(self, balance):
        self._balance = balance


account = Account(100)

account._balance                # => 100

# A leading underscore communicates internal use.
# Python still permits access.


# -----------------------------------------------------------------------------
# 8.3 Double leading underscore
# -----------------------------------------------------------------------------

class Account:
    def __init__(self, balance):
        self.__balance = balance

    def balance(self):
        return self.__balance


account = Account(100)

account.balance()               # => 100

# account.__balance             # AttributeError

vars(account)

# => {'_Account__balance': 100}

account._Account__balance       # => 100

# __balance is transformed into _Account__balance.
# This mechanism reduces accidental naming collisions in subclasses.


# -----------------------------------------------------------------------------
# 8.4 Name mangling and inheritance
# -----------------------------------------------------------------------------

class Parent:
    def __init__(self):
        self.__value = "parent"

    def parent_value(self):
        return self.__value


class Child(Parent):
    def __init__(self):
        super().__init__()
        self.__value = "child"

    def child_value(self):
        return self.__value


obj = Child()

obj.parent_value()              # => 'parent'
obj.child_value()               # => 'child'

vars(obj)

# => {'_Parent__value': 'parent', '_Child__value': 'child'}

# Names ending with at least two underscores avoid this mangling.

# __init__
# __str__
# __repr__
# __len__

# Reserve documented double-underscore names for Python protocols.


# =============================================================================
# 9. PROPERTIES, GETTERS, SETTERS AND DELETERS
# =============================================================================

# A property exposes method-controlled behavior through attribute syntax.


# -----------------------------------------------------------------------------
# 9.1 Read-only properties
# -----------------------------------------------------------------------------

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height


r = Rectangle(4, 5)

r.area                          # => 20

r.width = 10

r.area                          # => 50

# r.area()                      # TypeError, int is not callable
# r.area = 100                  # AttributeError, no setter


# -----------------------------------------------------------------------------
# 9.2 Property setters
# -----------------------------------------------------------------------------

class Person:
    def __init__(self, age):
        self.age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if type(value) is not int:
            raise TypeError("Age must be an integer")

        if not 0 <= value <= 130:
            raise ValueError("Age outside accepted range")

        self._age = value


p = Person(25)

p.age                           # => 25

p.age = 30

p.age                           # => 30

# p.age = -1                    # ValueError
# p.age = "30"                  # TypeError
# Person(200)                   # ValueError

# Initialization also passes through the setter.


# -----------------------------------------------------------------------------
# 9.3 Recursive setter mistake
# -----------------------------------------------------------------------------

class Broken:
    @property
    def age(self):
        return self.age

    @age.setter
    def age(self, value):
        self.age = value


# Broken().age                  # RecursionError

# Use a separate storage name such as self._age.


# -----------------------------------------------------------------------------
# 9.4 Property deleters
# -----------------------------------------------------------------------------

class Document:
    def __init__(self, title):
        self.title = title

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        self._title = value.strip()

    @title.deleter
    def title(self):
        del self._title


document = Document("  Python  ")

document.title                  # => 'Python'

del document.title

hasattr(document, "title")      # => False

document.title = "New title"

document.title                  # => 'New title'


# -----------------------------------------------------------------------------
# 9.5 property() without decorator syntax
# -----------------------------------------------------------------------------

class Example:
    def get_value(self):
        return self._value

    def set_value(self, value):
        self._value = value

    def delete_value(self):
        del self._value

    value = property(
        get_value,
        set_value,
        delete_value,
        "A managed value.",
    )


e = Example()

e.value = 42
e.value                         # => 42

Example.value.fget              # Getter function
Example.value.fset              # Setter function
Example.value.fdel              # Deleter function

Example.value.__doc__           # => 'A managed value.'

# Python 3.13+

Example.value.__name__          # => 'value'


# -----------------------------------------------------------------------------
# 9.6 Computed properties with multiple interfaces
# -----------------------------------------------------------------------------

class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero")

        self._celsius = value

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5 / 9


t = Temperature(0)

t.fahrenheit                    # => 32.0

t.fahrenheit = 212

t.celsius                       # => 100.0

t.celsius = 20

t.fahrenheit                    # => 68.0


# =============================================================================
# 10. INHERITANCE
# =============================================================================

# A subclass inherits behavior and attributes from its base classes.

class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"

    def sleep(self):
        return f"{self.name} is sleeping"


class Dog(Animal):
    def bark(self):
        return "Woof!"


dog = Dog("Max")

dog.name                        # => 'Max'

dog.eat()                       # => 'Max is eating'
dog.sleep()                     # => 'Max is sleeping'
dog.bark()                      # => 'Woof!'

isinstance(dog, Dog)            # => True
isinstance(dog, Animal)         # => True

issubclass(Dog, Animal)         # => True

Dog.__bases__                   # => (Animal,)
Dog.__base__ is Animal          # => True


# -----------------------------------------------------------------------------
# 10.1 Multilevel inheritance
# -----------------------------------------------------------------------------

class Animal:
    def breathe(self):
        return "Breathing"


class Mammal(Animal):
    def feed_young(self):
        return "Feeding young"


class Dog(Mammal):
    def speak(self):
        return "Woof"


dog = Dog()

dog.breathe()                   # => 'Breathing'
dog.feed_young()                # => 'Feeding young'
dog.speak()                     # => 'Woof'

issubclass(Dog, Animal)         # => True


# -----------------------------------------------------------------------------
# 10.2 Hierarchical inheritance
# -----------------------------------------------------------------------------

class Animal:
    def eat(self):
        return "Eating"


class Dog(Animal):
    def speak(self):
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"


Dog().eat()                     # => 'Eating'
Cat().eat()                     # => 'Eating'

Dog().speak()                   # => 'Woof'
Cat().speak()                   # => 'Meow'

isinstance(Dog(), Cat)          # => False


# =============================================================================
# 11. METHOD OVERRIDING AND SUPER()
# =============================================================================

class Animal:
    def speak(self):
        return "Some sound"


class Dog(Animal):
    def speak(self):
        return "Woof"


Animal().speak()                # => 'Some sound'
Dog().speak()                   # => 'Woof'


# -----------------------------------------------------------------------------
# 11.1 Extending inherited behavior
# -----------------------------------------------------------------------------

class Parent:
    def greet(self):
        return "Hello"


class Child(Parent):
    def greet(self):
        message = super().greet()
        return message + ", world!"


Child().greet()                 # => 'Hello, world!'


# -----------------------------------------------------------------------------
# 11.2 Calling base initializers
# -----------------------------------------------------------------------------

class Person:
    def __init__(self, name):
        self.name = name


class Employee(Person):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary


employee = Employee("Ada", 100000)

employee.name                   # => 'Ada'
employee.salary                 # => 100000

# Defining a subclass initializer replaces the inherited initializer.

class BrokenEmployee(Person):
    def __init__(self, name, salary):
        self.salary = salary


employee = BrokenEmployee("Ada", 100000)

# employee.name                 # AttributeError


# -----------------------------------------------------------------------------
# 11.3 Dynamic method dispatch
# -----------------------------------------------------------------------------

class Animal:
    def speak(self):
        return "Unknown"

    def introduce(self):
        return f"I say {self.speak()}"


class Cat(Animal):
    def speak(self):
        return "Meow"


Cat().introduce()               # => 'I say Meow'

# self.speak() resolves according to the runtime type.

# Be careful when calling overridable methods during initialization.

class Base:
    def __init__(self):
        self.configure()

    def configure(self):
        pass


class Child(Base):
    def __init__(self):
        super().__init__()
        self.value = 42

    def configure(self):
        print(self.value)


# Child()                       # AttributeError

# Child.configure ran before self.value existed.


# -----------------------------------------------------------------------------
# 11.4 Explicit super()
# -----------------------------------------------------------------------------

class Parent:
    def greet(self):
        return "Parent"


class Child(Parent):
    def greet(self):
        return super(Child, self).greet()


Child().greet()                 # => 'Parent'

# In an ordinary instance method, zero-argument super() derives
# the defining class and first argument automatically.

# super() in class methods

class Base:
    @classmethod
    def identify(cls):
        return cls.__name__


class Sub(Base):
    @classmethod
    def identify(cls):
        return super().identify() + "!"


Sub.identify()                  # => 'Sub!'

# super() without arguments can fail inside nested functions
# that lack the required first argument.


# =============================================================================
# 12. MULTIPLE INHERITANCE AND METHOD RESOLUTION ORDER
# =============================================================================

class Walker:
    def walk(self):
        return "Walking"


class Swimmer:
    def swim(self):
        return "Swimming"


class Duck(Walker, Swimmer):
    pass


duck = Duck()

duck.walk()                     # => 'Walking'
duck.swim()                     # => 'Swimming'

Duck.__bases__                  # => (Walker, Swimmer)


# -----------------------------------------------------------------------------
# 12.1 Conflicting method names
# -----------------------------------------------------------------------------

class A:
    def identify(self):
        return "A"


class B:
    def identify(self):
        return "B"


class C(A, B):
    pass


class D(B, A):
    pass


C().identify()                  # => 'A'
D().identify()                  # => 'B'

[cls.__name__ for cls in C.__mro__]

# => ['C', 'A', 'B', 'object']

[cls.__name__ for cls in D.mro()]

# => ['D', 'B', 'A', 'object']


# -----------------------------------------------------------------------------
# 12.2 The diamond inheritance problem
# -----------------------------------------------------------------------------

#               A
#              / \
#             B   C
#              \ /
#               D

class A:
    def identify(self):
        return ["A"]


class B(A):
    def identify(self):
        return ["B"] + super().identify()


class C(A):
    def identify(self):
        return ["C"] + super().identify()


class D(B, C):
    def identify(self):
        return ["D"] + super().identify()


D().identify()

# => ['D', 'B', 'C', 'A']

[cls.__name__ for cls in D.__mro__]

# => ['D', 'B', 'C', 'A', 'object']

B().identify()                  # => ['B', 'A']

# super() searches after the defining class in the object's MRO.
# Inside B, that next class is C when the instance belongs to D.

super(B, D()).identify()

# => ['C', 'A']


# -----------------------------------------------------------------------------
# 12.3 Cooperative initialization
# -----------------------------------------------------------------------------

class Named:
    def __init__(self, *, name, **kwargs):
        super().__init__(**kwargs)
        self.name = name


class Aged:
    def __init__(self, *, age, **kwargs):
        super().__init__(**kwargs)
        self.age = age


class Person(Named, Aged):
    pass


p = Person(name="Ada", age=25)

p.name                          # => 'Ada'
p.age                           # => 25

[cls.__name__ for cls in Person.mro()]

# => ['Person', 'Named', 'Aged', 'object']

# Each initializer consumes its arguments and forwards the rest.

# Person(name="Ada", age=25, extra=1)
# TypeError when the unused argument reaches object.__init__.


# -----------------------------------------------------------------------------
# 12.4 Inconsistent inheritance hierarchies
# -----------------------------------------------------------------------------

class A:
    pass


class B:
    pass


class X(A, B):
    pass


class Y(B, A):
    pass


# class Z(X, Y):
#     pass
#
# TypeError, cannot create a consistent method resolution order.

# Python uses the C3 linearization algorithm.

# class Duplicate(A, A):
#     pass
#
# TypeError, duplicate base class.


# -----------------------------------------------------------------------------
# 12.5 Mixins
# -----------------------------------------------------------------------------

# A mixin supplies focused reusable behavior.

class DisplayMixin:
    def display(self):
        print(str(self))


class DictionaryMixin:
    def to_dict(self):
        return vars(self).copy()


class Customer(DisplayMixin, DictionaryMixin):
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name


customer = Customer("Ada")

customer.display()              # Ada
customer.to_dict()              # => {'name': 'Ada'}

# This mixin assumes instances provide __dict__.


# =============================================================================
# 13. COMPOSITION, AGGREGATION AND DELEGATION
# =============================================================================

# Inheritance models an "is a" relationship.
# Composition models a "has a" relationship.


# -----------------------------------------------------------------------------
# 13.1 Composition
# -----------------------------------------------------------------------------

class Engine:
    def start(self):
        return "Engine started"


class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        return self.engine.start()


car = Car()

car.start()                     # => 'Engine started'

isinstance(car.engine, Engine)  # => True
isinstance(car, Engine)         # => False


# -----------------------------------------------------------------------------
# 13.2 Aggregation
# -----------------------------------------------------------------------------

class Employee:
    def __init__(self, name):
        self.name = name


class Department:
    def __init__(self, employees):
        self.employees = list(employees)

    def names(self):
        return [employee.name for employee in self.employees]


ada = Employee("Ada")
grace = Employee("Grace")

engineering = Department([ada, grace])

engineering.names()             # => ['Ada', 'Grace']

del engineering

ada.name                        # => 'Ada'

# The employee objects can exist independently.


# -----------------------------------------------------------------------------
# 13.3 Dependency injection
# -----------------------------------------------------------------------------

class EmailNotifier:
    def send(self, message):
        return f"Email: {message}"


class ConsoleNotifier:
    def send(self, message):
        return f"Console: {message}"


class BookingService:
    def __init__(self, notifier):
        self.notifier = notifier

    def confirm(self, customer):
        return self.notifier.send(f"Booked for {customer}")


service = BookingService(EmailNotifier())

service.confirm("Ada")          # => 'Email: Booked for Ada'

service = BookingService(ConsoleNotifier())

service.confirm("Ada")          # => 'Console: Booked for Ada'

# The caller supplies the dependency.


# =============================================================================
# 14. POLYMORPHISM AND DUCK TYPING
# =============================================================================

class Dog:
    def speak(self):
        return "Woof"


class Cat:
    def speak(self):
        return "Meow"


class Robot:
    def speak(self):
        return "Beep"


def announce(speaker):
    return speaker.speak()


announce(Dog())                 # => 'Woof'
announce(Cat())                 # => 'Meow'
announce(Robot())               # => 'Beep'

# The objects support the behavior required by announce().

speakers = [Dog(), Cat(), Robot()]

[speaker.speak() for speaker in speakers]

# => ['Woof', 'Meow', 'Beep']


# -----------------------------------------------------------------------------
# 14.1 Polymorphism in built-ins
# -----------------------------------------------------------------------------

len("Python")                   # => 6
len([1, 2, 3])                  # => 3
len({"a": 1})                   # => 1

1 + 2                           # => 3
"Py" + "thon"                   # => 'Python'
[1] + [2]                       # => [1, 2]

# These operations use protocols implemented by the operand types.


# =============================================================================
# 15. ABSTRACT BASE CLASSES
# =============================================================================

from abc import ABC, abstractmethod


# -----------------------------------------------------------------------------
# 15.1 Abstract methods
# -----------------------------------------------------------------------------

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


# Shape()                       # TypeError, abstract method area

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math
        return math.pi * self.radius ** 2


Rectangle(4, 5).area()          # => 20

round(Circle(3).area(), 2)       # => 28.27

isinstance(Rectangle(1, 2), Shape)

# => True

# A subclass stays abstract until its abstract methods are implemented.

class Incomplete(Shape):
    pass


# Incomplete()                  # TypeError


# -----------------------------------------------------------------------------
# 15.2 Abstract methods can contain implementations
# -----------------------------------------------------------------------------

class BaseReport(ABC):
    @abstractmethod
    def render(self):
        return "Report"


class SalesReport(BaseReport):
    def render(self):
        return super().render() + " — Sales"


SalesReport().render()          # => 'Report — Sales'


# -----------------------------------------------------------------------------
# 15.3 Abstract properties and class methods
# -----------------------------------------------------------------------------

class Document(ABC):
    @property
    @abstractmethod
    def title(self):
        pass

    @classmethod
    @abstractmethod
    def from_text(cls, text):
        pass

    @staticmethod
    @abstractmethod
    def valid(text):
        pass


# @abstractmethod is the innermost decorator in these combinations.

Document.__abstractmethods__

# Contains 'title', 'from_text' and 'valid'.


# -----------------------------------------------------------------------------
# 15.4 Virtual subclasses
# -----------------------------------------------------------------------------

class Exportable(ABC):
    def export(self):
        return "Exported"


class External:
    pass


Exportable.register(External)

issubclass(External, Exportable) # => True
isinstance(External(), Exportable)
# => True

Exportable in External.__mro__   # => False

# External().export()           # AttributeError

# Registration affects type checks without supplying inherited methods.


# -----------------------------------------------------------------------------
# 15.5 Structural subclass hooks
# -----------------------------------------------------------------------------

class Closable(ABC):
    @classmethod
    def __subclasshook__(cls, candidate):
        if cls is Closable:
            if any("close" in base.__dict__ for base in candidate.__mro__):
                return True

        return NotImplemented


class Connection:
    def close(self):
        return "Closed"


issubclass(Connection, Closable)

# => True


# -----------------------------------------------------------------------------
# 15.6 Standard abstract collection types
# -----------------------------------------------------------------------------

from collections.abc import (
    Iterable,
    Iterator,
    Sequence,
    MutableSequence,
    Mapping,
    MutableMapping,
    Set,
    MutableSet,
    Collection,
    Container,
    Sized,
    Hashable,
    Callable,
)

isinstance([], Sequence)        # => True
isinstance([], MutableSequence) # => True

isinstance({}, Mapping)         # => True
isinstance({}, MutableMapping)  # => True

isinstance(set(), Set)          # => True
isinstance(frozenset(), MutableSet)
# => False

isinstance("Python", Iterable)  # => True
isinstance(iter([]), Iterator)  # => True

isinstance([], Sized)           # => True
isinstance([], Container)       # => True
isinstance([], Collection)      # => True

isinstance(len, Callable)       # => True

isinstance([], Hashable)        # => False


# =============================================================================
# 16. PROTOCOLS AND STRUCTURAL TYPING
# =============================================================================

from typing import Protocol, runtime_checkable


# -----------------------------------------------------------------------------
# 16.1 Defining an interface structurally
# -----------------------------------------------------------------------------

class Speaker(Protocol):
    def speak(self) -> str:
        ...


class Dog:
    def speak(self) -> str:
        return "Woof"


class Robot:
    def speak(self) -> str:
        return "Beep"


def announce(speaker: Speaker) -> str:
    return speaker.speak()


announce(Dog())                 # => 'Woof'
announce(Robot())               # => 'Beep'

# Neither implementation needs to inherit Speaker.
# Static type checkers can verify the required interface.


# -----------------------------------------------------------------------------
# 16.2 Runtime-checkable protocols
# -----------------------------------------------------------------------------

@runtime_checkable
class Closable(Protocol):
    def close(self) -> None:
        ...


class FileLike:
    def close(self):
        print("Closed")


isinstance(FileLike(), Closable)
# => True

isinstance("hello", Closable)
# => False

class IncorrectSignature:
    def close(self, required_argument):
        pass


isinstance(IncorrectSignature(), Closable)
# => True

# Runtime protocol checks establish member presence.
# They do not validate complete signatures or behavior.

# isinstance(Dog(), Speaker)
# TypeError, Speaker lacks @runtime_checkable.


# -----------------------------------------------------------------------------
# 16.3 Protocols with attributes
# -----------------------------------------------------------------------------

class Named(Protocol):
    name: str


class Customer:
    def __init__(self, name):
        self.name = name


def display_name(obj: Named) -> str:
    return obj.name.upper()


display_name(Customer("Ada"))   # => 'ADA'

# A read-only requirement can use a property.

class HasPrice(Protocol):
    @property
    def price(self) -> int:
        ...


# Protocols containing data attributes have additional issubclass restrictions.


# =============================================================================
# 17. THE PYTHON DATA MODEL
# =============================================================================

# Special methods define how objects participate in language operations.
# Their names begin and end with double underscores.

# Expression                 Relevant special method
#
# Class(...)                 __new__, __init__
# repr(x)                    __repr__
# str(x)                     __str__
# format(x, spec)            __format__
# bytes(x)                   __bytes__
#
# x == y                     __eq__
# x < y                      __lt__
# hash(x)                    __hash__
#
# x + y                      __add__, __radd__
# x += y                     __iadd__
# -x                         __neg__
#
# int(x)                     __int__
# float(x)                   __float__
# complex(x)                 __complex__
# round(x)                   __round__
#
# bool(x)                    __bool__, __len__
# len(x)                     __len__
# x[key]                     __getitem__
# x[key] = value             __setitem__
# del x[key]                 __delitem__
# value in x                 __contains__
# iter(x)                    __iter__
# next(x)                    __next__
# reversed(x)                __reversed__
#
# x(...)                     __call__
# x.attribute                __getattribute__, __getattr__
# x.attribute = value        __setattr__
# del x.attribute            __delattr__
#
# with x                     __enter__, __exit__
# await x                    __await__
# async for                  __aiter__, __anext__
# async with                 __aenter__, __aexit__


# -----------------------------------------------------------------------------
# 17.1 Special-method lookup
# -----------------------------------------------------------------------------

class Box:
    def __len__(self):
        return 3


box = Box()

len(box)                        # => 3
box.__len__()                   # => 3

box.__len__ = lambda: 100

box.__len__()                   # => 100
len(box)                        # => 3

# Implicit special operations generally look on the object's type.

Box.__len__ = lambda self: 50

len(box)                        # => 50

# Prefer the public operation, such as len(box), in ordinary code.


# -----------------------------------------------------------------------------
# 17.2 NotImplemented
# -----------------------------------------------------------------------------

class Example:
    def __add__(self, other):
        return NotImplemented


x = Example()

x.__add__(5) is NotImplemented  # => True

# x + 5                         # TypeError

# Returning NotImplemented allows Python to try another implementation.

type(NotImplemented)            # => <class 'NotImplementedType'>

# bool(NotImplemented)          # TypeError in Python 3.14

# NotImplementedError is a separate exception.

def unfinished():
    raise NotImplementedError("Implement this operation")


# return NotImplemented         # Decline an unsupported operation.
# raise NotImplementedError     # Raise an exception.


# -----------------------------------------------------------------------------
# 17.3 Ellipsis
# -----------------------------------------------------------------------------

... is Ellipsis                 # => True
type(...)                       # => <class 'ellipsis'>

def placeholder():
    ...


# Ellipsis can also be used as a distinct object.

def lookup(key, default=...):
    if default is ...:
        return "No default supplied"

    return default


lookup("x")                     # => 'No default supplied'
lookup("x", None)               # => None


# =============================================================================
# 18. OBJECT REPRESENTATION
# =============================================================================

# -----------------------------------------------------------------------------
# 18.1 __repr__()
# -----------------------------------------------------------------------------

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x!r}, {self.y!r})"


p = Point(3, 4)

repr(p)                         # => 'Point(3, 4)'

print(p)                        # Point(3, 4)

[p, Point(5, 6)]

# => [Point(3, 4), Point(5, 6)]

# __repr__ should provide an informative developer-facing representation.


# -----------------------------------------------------------------------------
# 18.2 __str__()
# -----------------------------------------------------------------------------

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x!r}, {self.y!r})"

    def __str__(self):
        return f"({self.x}, {self.y})"


p = Point(3, 4)

str(p)                          # => '(3, 4)'
repr(p)                         # => 'Point(3, 4)'

print(p)                        # (3, 4)

f"{p}"                          # => '(3, 4)'
f"{p!s}"                        # => '(3, 4)'
f"{p!r}"                        # => 'Point(3, 4)'

print([p])                      # [Point(3, 4)]

# Containers generally use repr() for their elements.
# If __str__ is absent, the default implementation uses __repr__.

class Broken:
    def __str__(self):
        return 42


# str(Broken())                 # TypeError, expected str


# -----------------------------------------------------------------------------
# 18.3 __format__()
# -----------------------------------------------------------------------------

class Distance:
    def __init__(self, meters):
        self.meters = meters

    def __str__(self):
        return f"{self.meters} m"

    def __format__(self, spec):
        if spec == "km":
            return f"{self.meters / 1000:.2f} km"

        if spec == "cm":
            return f"{self.meters * 100} cm"

        if not spec:
            return str(self)

        return f"{format(self.meters, spec)} m"


d = Distance(1500)

str(d)                          # => '1500 m'

format(d, "km")                 # => '1.50 km'

f"{d:km}"                       # => '1.50 km'
f"{d:cm}"                       # => '150000 cm'
f"{d:,.2f}"                     # => '1,500.00 m'

# f-string conversion flags can bypass the object's own formatting.

f"{d!s:>12}"                    # => '      1500 m'


# -----------------------------------------------------------------------------
# 18.4 __bytes__()
# -----------------------------------------------------------------------------

class Message:
    def __init__(self, text):
        self.text = text

    def __bytes__(self):
        return self.text.encode("utf-8")


message = Message("Hello")

bytes(message)                  # => b'Hello'

# __bytes__ must return bytes.


# =============================================================================
# 19. EQUALITY, ORDERING AND HASHING
# =============================================================================

# -----------------------------------------------------------------------------
# 19.1 Default equality
# -----------------------------------------------------------------------------

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


a = Point(1, 2)
b = Point(1, 2)

a == b                          # => False
a is b                          # => False


# -----------------------------------------------------------------------------
# 19.2 Value equality
# -----------------------------------------------------------------------------

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if type(other) is not type(self):
            return NotImplemented

        return (self.x, self.y) == (other.x, other.y)


a = Point(1, 2)
b = Point(1, 2)
c = Point(2, 3)

a == b                          # => True
a != b                          # => False
a == c                          # => False

a is b                          # => False
a == (1, 2)                     # => False

a.__eq__((1, 2)) is NotImplemented
# => True

# When both equality implementations decline, identity supplies the fallback.

Point.__hash__ is None          # => True

# hash(a)                       # TypeError

# Implementing __eq__ without __hash__ normally makes a class unhashable.


# -----------------------------------------------------------------------------
# 19.3 Rich comparison methods
# -----------------------------------------------------------------------------

# a == b       a.__eq__(b)
# a != b       a.__ne__(b)
# a < b        a.__lt__(b)
# a <= b       a.__le__(b)
# a > b        a.__gt__(b)
# a >= b       a.__ge__(b)

# Comparisons can try the reflected counterpart.

# a < b        may try b.__gt__(a)
# a <= b       may try b.__ge__(a)
# a == b       may try b.__eq__(a)

# Python does not automatically derive all ordering operations from __lt__.


# -----------------------------------------------------------------------------
# 19.4 total_ordering
# -----------------------------------------------------------------------------

from functools import total_ordering

@total_ordering
class Version:
    def __init__(self, major, minor):
        self.major = major
        self.minor = minor

    def key(self):
        return self.major, self.minor

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented

        return self.key() == other.key()

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented

        return self.key() < other.key()

    def __repr__(self):
        return f"Version({self.major}, {self.minor})"


Version(3, 9) < Version(3, 10)      # => True
Version(3, 14) >= Version(3, 12)    # => True
Version(3, 14) == Version(3, 14)    # => True

sorted([
    Version(3, 14),
    Version(3, 9),
    Version(3, 12),
])

# => [Version(3, 9), Version(3, 12), Version(3, 14)]

# Version(3, 14) < "3.15"           # TypeError


# -----------------------------------------------------------------------------
# 19.5 Hashable value objects
# -----------------------------------------------------------------------------

# Equal hashable objects must have equal hashes.
# Values contributing to the hash must remain stable.

class Coordinate(tuple):
    def __new__(cls, x, y):
        return super().__new__(cls, (x, y))

    @property
    def x(self):
        return self[0]

    @property
    def y(self):
        return self[1]


a = Coordinate(1, 2)
b = Coordinate(1, 2)

a == b                          # => True
hash(a) == hash(b)              # => True

locations = {a: "Office"}

locations[b]                    # => 'Office'

# Immutable dataclasses provide an easier approach in section 30.


# -----------------------------------------------------------------------------
# 19.6 The equality-hashing contract
# -----------------------------------------------------------------------------

# Required
#
# a == b  implies  hash(a) == hash(b)
#
# The reverse implication is false.

hash(-1) == hash(-2)            # => True on CPython
-1 == -2                        # => False

# For mutable value objects, disabling hashing is often appropriate.

class MutablePoint:
    __hash__ = None

    def __init__(self, x, y):
        self.x = x
        self.y = y


# hash(MutablePoint(1, 2))      # TypeError


# =============================================================================
# 20. ARITHMETIC AND OPERATOR OVERLOADING
# =============================================================================

# -----------------------------------------------------------------------------
# 20.1 Creating a vector type
# -----------------------------------------------------------------------------

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return self.x == other.x and self.y == other.y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        if not isinstance(scalar, (int, float)):
            return NotImplemented

        return Vector(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):
        return self * scalar

    def __truediv__(self, scalar):
        if not isinstance(scalar, (int, float)):
            return NotImplemented

        return Vector(self.x / scalar, self.y / scalar)

    def __neg__(self):
        return Vector(-self.x, -self.y)

    def __abs__(self):
        import math
        return math.hypot(self.x, self.y)

    def __matmul__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return self.x * other.x + self.y * other.y


a = Vector(3, 4)
b = Vector(1, 2)

a + b                           # => Vector(4, 6)
a - b                           # => Vector(2, 2)

a * 3                           # => Vector(9, 12)
3 * a                           # => Vector(9, 12)

a / 2                           # => Vector(1.5, 2.0)

-a                              # => Vector(-3, -4)

abs(a)                          # => 5.0

a @ b                           # => 11, dot product

a == Vector(3, 4)               # => True

# a + 10                        # TypeError

sum([a, b], Vector(0, 0))

# => Vector(4, 6)


# -----------------------------------------------------------------------------
# 20.2 Reflected operators
# -----------------------------------------------------------------------------

# a * b first considers the applicable multiplication implementations.
# b.__rmul__(a) can handle multiplication with b on the right.

class Repeat:
    def __init__(self, text):
        self.text = text

    def __mul__(self, times):
        return self.text * times

    def __rmul__(self, times):
        return self * times


word = Repeat("Hi")

word * 3                        # => 'HiHiHi'
3 * word                        # => 'HiHiHi'

# A proper subclass's distinct reflected implementation can take priority.

class Left:
    def __add__(self, other):
        return "left"


class Right(Left):
    def __radd__(self, other):
        return "right"


Left() + Right()                # => 'right'


# -----------------------------------------------------------------------------
# 20.3 In-place operators
# -----------------------------------------------------------------------------

class Wallet:
    def __init__(self, cents=0):
        self.cents = cents

    def __iadd__(self, amount):
        if type(amount) is not int:
            return NotImplemented

        self.cents += amount
        return self


wallet = Wallet(100)
alias = wallet

wallet += 50

wallet.cents                    # => 150
alias.cents                     # => 150

wallet is alias                 # => True

# If __iadd__ is absent or declines, Python can fall back to addition.

a = Vector(1, 2)
b = a

a += Vector(3, 4)

a                               # => Vector(4, 6)
b                               # => Vector(1, 2)

a is b                          # => False

# Augmented assignment always assigns its result back to the target.


# -----------------------------------------------------------------------------
# 20.4 Complete arithmetic method families
# -----------------------------------------------------------------------------

# Operator    Ordinary            Reflected           In-place
#
# +           __add__             __radd__            __iadd__
# -           __sub__             __rsub__            __isub__
# *           __mul__             __rmul__            __imul__
# @           __matmul__          __rmatmul__         __imatmul__
# /           __truediv__         __rtruediv__        __itruediv__
# //          __floordiv__        __rfloordiv__       __ifloordiv__
# %           __mod__             __rmod__            __imod__
# **          __pow__             __rpow__            __ipow__
# <<          __lshift__          __rlshift__         __ilshift__
# >>          __rshift__          __rrshift__         __irshift__
# &           __and__             __rand__            __iand__
# ^           __xor__             __rxor__            __ixor__
# |           __or__              __ror__             __ior__
# divmod      __divmod__          __rdivmod__
#
# Unary operators
#
# +x          __pos__
# -x          __neg__
# abs(x)      __abs__
# ~x          __invert__


# -----------------------------------------------------------------------------
# 20.5 Power and divmod
# -----------------------------------------------------------------------------

class Number:
    def __init__(self, value):
        self.value = value

    def __pow__(self, exponent, modulo=None):
        if modulo is None:
            return self.value ** exponent

        return pow(self.value, exponent, modulo)

    def __divmod__(self, other):
        return divmod(self.value, other)

    def __invert__(self):
        return ~self.value


n = Number(10)

n ** 2                          # => 100
pow(n, 2)                       # => 100
pow(n, 2, 7)                    # => 2

divmod(n, 3)                    # => (3, 1)

~n                              # => -11

# Python 3.14 can try __rpow__ for three-argument pow().

class Exponent:
    def __rpow__(self, base, modulo=None):
        return base, modulo


pow(2, Exponent(), 7)           # => (2, 7)


# =============================================================================
# 21. NUMERIC CONVERSION PROTOCOLS
# =============================================================================

import math


class Measurement:
    def __init__(self, value):
        self.value = value

    def __int__(self):
        return int(self.value)

    def __float__(self):
        return float(self.value)

    def __complex__(self):
        return complex(self.value)

    def __round__(self, ndigits=None):
        return round(self.value, ndigits)

    def __floor__(self):
        return math.floor(self.value)

    def __ceil__(self):
        return math.ceil(self.value)

    def __trunc__(self):
        return math.trunc(self.value)


m = Measurement(3.75)

int(m)                          # => 3
float(m)                        # => 3.75
complex(m)                      # => (3.75+0j)

round(m)                        # => 4
round(m, 1)                     # => 3.8

math.floor(m)                   # => 3
math.ceil(m)                    # => 4
math.trunc(m)                   # => 3


# -----------------------------------------------------------------------------
# 21.1 __index__()
# -----------------------------------------------------------------------------

# __index__ supplies an exact integer representation for indexing.

class Index:
    def __init__(self, value):
        self.value = value

    def __index__(self):
        return self.value


index = Index(2)

"Python"[index]                 # => 't'

[10, 20, 30][index]             # => 30

list(range(Index(4)))           # => [0, 1, 2, 3]

bin(index)                      # => '0b10'
oct(index)                      # => '0o2'
hex(index)                      # => '0x2'

int(index)                      # => 2
float(index)                    # => 2.0
complex(index)                  # => (2+0j)

import operator

operator.index(index)           # => 2

# __int__ alone does not make an object valid as an index.

class Convertible:
    def __int__(self):
        return 2


int(Convertible())              # => 2

# "Python"[Convertible()]       # TypeError

# Python 3.14 removed int()'s historical fallback to __trunc__.


# =============================================================================
# 22. TRUTHINESS AND CONTAINER PROTOCOLS
# =============================================================================

# -----------------------------------------------------------------------------
# 22.1 __bool__()
# -----------------------------------------------------------------------------

class Account:
    def __init__(self, balance):
        self.balance = balance

    def __bool__(self):
        return self.balance > 0


bool(Account(100))              # => True
bool(Account(0))                # => False
bool(Account(-10))              # => False

# __bool__ must return an actual bool.

class Broken:
    def __bool__(self):
        return 1


# bool(Broken())                # TypeError


# -----------------------------------------------------------------------------
# 22.2 __len__()
# -----------------------------------------------------------------------------

class Playlist:
    def __init__(self, songs):
        self.songs = list(songs)

    def __len__(self):
        return len(self.songs)


playlist = Playlist(["A", "B", "C"])

len(playlist)                   # => 3
bool(playlist)                  # => True

bool(Playlist([]))              # => False

# Truth testing first considers __bool__, then __len__.

class Example:
    def __len__(self):
        return 0

    def __bool__(self):
        return True


len(Example())                  # => 0
bool(Example())                 # => True

class NegativeLength:
    def __len__(self):
        return -1


# len(NegativeLength())         # ValueError

# With neither method, ordinary objects are truthy.

bool(object())                  # => True


# -----------------------------------------------------------------------------
# 22.3 __getitem__()
# -----------------------------------------------------------------------------

class Collection:
    def __init__(self, items):
        self.items = list(items)

    def __getitem__(self, key):
        return self.items[key]


c = Collection([10, 20, 30, 40])

c[0]                            # => 10
c[-1]                           # => 40
c[1:3]                          # => [20, 30]
c[::-1]                         # => [40, 30, 20, 10]

# Slices arrive as slice objects.

class InspectKey:
    def __getitem__(self, key):
        return key


x = InspectKey()

x[5]                            # => 5
x[1:10:2]                       # => slice(1, 10, 2)
x[1, 2]                         # => (1, 2)
x[1:3, 5]                       # => (slice(1, 3, None), 5)
x[...]                          # => Ellipsis


# -----------------------------------------------------------------------------
# 22.4 __setitem__ and __delitem__
# -----------------------------------------------------------------------------

class Collection:
    def __init__(self, values):
        self.values = list(values)

    def __getitem__(self, key):
        return self.values[key]

    def __setitem__(self, key, value):
        self.values[key] = value

    def __delitem__(self, key):
        del self.values[key]


c = Collection([1, 2, 3])

c[0] = 100

c.values                        # => [100, 2, 3]

c[1:] = [20, 30]

c.values                        # => [100, 20, 30]

del c[1]

c.values                        # => [100, 30]


# -----------------------------------------------------------------------------
# 22.5 __contains__()
# -----------------------------------------------------------------------------

class Interval:
    def __init__(self, start, stop):
        self.start = start
        self.stop = stop

    def __contains__(self, value):
        return self.start <= value < self.stop


interval = Interval(10, 20)

10 in interval                  # => True
15 in interval                  # => True
20 in interval                  # => False

100 not in interval             # => True

# Membership generally tries __contains__, then iteration,
# then legacy integer indexing.


# -----------------------------------------------------------------------------
# 22.6 __missing__ for dictionary subclasses
# -----------------------------------------------------------------------------

class ZeroDict(dict):
    def __missing__(self, key):
        return 0


d = ZeroDict(a=10)

d["a"]                          # => 10
d["b"]                          # => 0

d.get("b")                      # => None

"b" in d                        # => False

# __missing__ is invoked by dict subclass indexing.
# It does not automatically insert the missing key.


# =============================================================================
# 23. CUSTOM SEQUENCES, MAPPINGS AND ITERATORS
# =============================================================================

# -----------------------------------------------------------------------------
# 23.1 Custom iterable
# -----------------------------------------------------------------------------

class Countdown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        number = self.start

        while number > 0:
            yield number
            number -= 1


countdown = Countdown(3)

list(countdown)                 # => [3, 2, 1]
list(countdown)                 # => [3, 2, 1]

# A generator function provides the iterator.


# -----------------------------------------------------------------------------
# 23.2 Custom iterator
# -----------------------------------------------------------------------------

class CountdownIterator:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration

        result = self.current
        self.current -= 1

        return result

    def __length_hint__(self):
        return max(0, self.current)


iterator = CountdownIterator(3)

operator.length_hint(iterator)  # => 3

next(iterator)                  # => 3

operator.length_hint(iterator)  # => 2

list(iterator)                  # => [2, 1]
list(iterator)                  # => []

# __length_hint__ provides an optional estimate.


# -----------------------------------------------------------------------------
# 23.3 Custom immutable sequence
# -----------------------------------------------------------------------------

from collections.abc import Sequence

class Playlist(Sequence):
    def __init__(self, songs):
        self._songs = tuple(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return type(self)(self._songs[index])

        return self._songs[index]

    def __repr__(self):
        return f"Playlist({list(self._songs)!r})"


playlist = Playlist(["A", "B", "C"])

len(playlist)                   # => 3

playlist[0]                     # => 'A'
playlist[-1]                    # => 'C'

playlist[1:]                    # => Playlist(['B', 'C'])

list(playlist)                  # => ['A', 'B', 'C']

"B" in playlist                 # => True

playlist.index("B")             # => 1
playlist.count("A")             # => 1

list(reversed(playlist))        # => ['C', 'B', 'A']

# Sequence supplies iteration, membership, index, count and reversal
# from the required methods.


# -----------------------------------------------------------------------------
# 23.4 Custom mutable sequence
# -----------------------------------------------------------------------------

from collections.abc import MutableSequence

class SimpleList(MutableSequence):
    def __init__(self, items=()):
        self._data = list(items)

    def __len__(self):
        return len(self._data)

    def __getitem__(self, index):
        return self._data[index]

    def __setitem__(self, index, value):
        self._data[index] = value

    def __delitem__(self, index):
        del self._data[index]

    def insert(self, index, value):
        self._data.insert(index, value)


items = SimpleList([1, 2])

items.append(3)
items.extend([4, 5])
items.remove(2)

list(items)                     # => [1, 3, 4, 5]

items.pop()                     # => 5

items.reverse()

list(items)                     # => [4, 3, 1]


# -----------------------------------------------------------------------------
# 23.5 Custom mapping
# -----------------------------------------------------------------------------

from collections.abc import MutableMapping

class CaseInsensitiveDict(MutableMapping):
    def __init__(self, data=()):
        self._data = {}
        self.update(data)

    @staticmethod
    def _normalize(key):
        if not isinstance(key, str):
            raise TypeError("Keys must be strings")

        return key.casefold()

    def __getitem__(self, key):
        return self._data[self._normalize(key)]

    def __setitem__(self, key, value):
        self._data[self._normalize(key)] = value

    def __delitem__(self, key):
        del self._data[self._normalize(key)]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)


headers = CaseInsensitiveDict()

headers["Content-Type"] = "application/json"

headers["content-type"]         # => 'application/json'
headers["CONTENT-TYPE"]         # => 'application/json'

"Content-Type" in headers       # => True

headers.get("Missing", "none")  # => 'none'

headers["CONTENT-TYPE"] = "text/plain"

len(headers)                    # => 1

dict(headers)

# => {'content-type': 'text/plain'}


# -----------------------------------------------------------------------------
# 23.6 Custom reversal
# -----------------------------------------------------------------------------

class Countdown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        return iter(range(self.start, 0, -1))

    def __reversed__(self):
        return iter(range(1, self.start + 1))


c = Countdown(4)

list(c)                         # => [4, 3, 2, 1]
list(reversed(c))               # => [1, 2, 3, 4]


# =============================================================================
# 24. CALLABLE OBJECTS
# =============================================================================

# __call__ allows an instance to be called like a function.

class Multiplier:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, number):
        return number * self.factor


double = Multiplier(2)
triple = Multiplier(3)

double(5)                       # => 10
triple(5)                       # => 15

callable(double)                # => True

list(map(double, [1, 2, 3]))

# => [2, 4, 6]


# -----------------------------------------------------------------------------
# 24.1 Stateful callable objects
# -----------------------------------------------------------------------------

class Counter:
    def __init__(self, start=0, step=1):
        self.value = start
        self.step = step

    def __call__(self):
        self.value += self.step
        return self.value

    def reset(self):
        self.value = 0


counter = Counter(10, 5)

counter()                       # => 15
counter()                       # => 20
counter()                       # => 25

counter.reset()

counter()                       # => 5


# -----------------------------------------------------------------------------
# 24.2 Callable objects as decorators
# -----------------------------------------------------------------------------

from functools import update_wrapper

class CountCalls:
    def __init__(self, function):
        self.function = function
        self.calls = 0
        update_wrapper(self, function)

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.function(*args, **kwargs)


@CountCalls
def square(x):
    return x ** 2


square(5)                       # => 25
square(6)                       # => 36

square.calls                    # => 2
square.__name__                 # => 'square'

# Decorating ordinary instance methods also requires binding support.
# Descriptors explain that behavior in section 27.


# =============================================================================
# 25. OBJECT CREATION WITH __new__
# =============================================================================

# Typically, calling a class involves
#
# 1. The metaclass's __call__
# 2. The class's __new__
# 3. The instance's __init__


class Example:
    def __new__(cls, value):
        print("Creating instance")

        instance = super().__new__(cls)

        return instance

    def __init__(self, value):
        print("Initializing instance")
        self.value = value


e = Example(42)

# Creating instance
# Initializing instance

e.value                         # => 42


# -----------------------------------------------------------------------------
# 25.1 __new__ can return an object of another type
# -----------------------------------------------------------------------------

class Example:
    def __new__(cls):
        return 42

    def __init__(self):
        print("Initializing")


e = Example()

e                               # => 42
type(e)                         # => <class 'int'>

# Example.__init__ was skipped because the returned object
# is not an instance of Example.


# -----------------------------------------------------------------------------
# 25.2 Subclassing immutable types
# -----------------------------------------------------------------------------

class PositiveInt(int):
    def __new__(cls, value):
        if type(value) is not int or value <= 0:
            raise ValueError("Expected a positive integer")

        return super().__new__(cls, value)


n = PositiveInt(10)

n                               # => 10
type(n)                         # => <class '__main__.PositiveInt'>

isinstance(n, int)              # => True

n + 5                           # => 15

type(n + 5)                     # => <class 'int'>

# PositiveInt(-1)               # ValueError

# Inherited arithmetic may return the original built-in type.


class UpperString(str):
    def __new__(cls, text):
        return super().__new__(cls, text.upper())


s = UpperString("hello")

s                               # => 'HELLO'

isinstance(s, str)              # => True


# -----------------------------------------------------------------------------
# 25.3 Reusing instances
# -----------------------------------------------------------------------------

class NamedToken:
    _instances = {}

    def __new__(cls, name):
        key = (cls, name)

        if key not in cls._instances:
            instance = super().__new__(cls)
            instance.name = name
            cls._instances[key] = instance

        return cls._instances[key]


a = NamedToken("START")
b = NamedToken("START")
c = NamedToken("END")

a is b                          # => True
a is c                          # => False

# __init__ may still run each time a cached instance is returned.
# This cache retains strong references and is not synchronized.


# =============================================================================
# 26. ATTRIBUTE INTERCEPTION
# =============================================================================

# -----------------------------------------------------------------------------
# 26.1 __getattr__()
# -----------------------------------------------------------------------------

# Called when ordinary attribute lookup fails with AttributeError.

class Settings:
    def __init__(self):
        self.theme = "dark"

    def __getattr__(self, name):
        if name == "language":
            return "English"

        raise AttributeError(name)


settings = Settings()

settings.theme                  # => 'dark'
settings.language               # => 'English'

hasattr(settings, "language")   # => True
hasattr(settings, "unknown")    # => False

# settings.unknown              # AttributeError

# Always raising or returning something for unknown attributes
# changes how hasattr() behaves.


# -----------------------------------------------------------------------------
# 26.2 __getattribute__()
# -----------------------------------------------------------------------------

# Intercepts ordinary attribute reads.

class Logged:
    def __init__(self):
        self.value = 42

    def __getattribute__(self, name):
        print("Reading", name)

        return object.__getattribute__(self, name)


obj = Logged()

obj.value

# Reading value
# => 42

# Recursive mistake

class Broken:
    def __getattribute__(self, name):
        return self.__dict__[name]


# Broken().value                # RecursionError

# Accessing self.__dict__ invokes __getattribute__ again.

class Correct:
    def __getattribute__(self, name):
        return super().__getattribute__(name)


# -----------------------------------------------------------------------------
# 26.3 __setattr__()
# -----------------------------------------------------------------------------

class PositiveValues:
    def __setattr__(self, name, value):
        if value < 0:
            raise ValueError("Negative value")

        object.__setattr__(self, name, value)


obj = PositiveValues()

obj.x = 10
obj.y = 20

obj.x                           # => 10

# obj.z = -1                    # ValueError

# Avoid recursive assignment.

class Broken:
    def __setattr__(self, name, value):
        self.name = value


# Broken().x = 10               # RecursionError


# -----------------------------------------------------------------------------
# 26.4 __delattr__()
# -----------------------------------------------------------------------------

class Protected:
    def __init__(self):
        self.identifier = 42
        self.description = "Example"

    def __delattr__(self, name):
        if name == "identifier":
            raise AttributeError("Cannot delete identifier")

        super().__delattr__(name)


p = Protected()

del p.description

# del p.identifier              # AttributeError


# -----------------------------------------------------------------------------
# 26.5 __dir__()
# -----------------------------------------------------------------------------

class Dynamic:
    def __getattr__(self, name):
        if name == "answer":
            return 42

        raise AttributeError(name)

    def __dir__(self):
        return [*super().__dir__(), "answer"]


d = Dynamic()

d.answer                        # => 42

"answer" in dir(d)              # => True


# -----------------------------------------------------------------------------
# 26.6 Delegating attributes
# -----------------------------------------------------------------------------

class Wrapper:
    def __init__(self, wrapped):
        self._wrapped = wrapped

    def __getattr__(self, name):
        return getattr(self._wrapped, name)


wrapped = Wrapper("Python")

wrapped.upper()                 # => 'PYTHON'
wrapped.lower()                 # => 'python'

# len(wrapped)                  # TypeError

# Special-method lookup generally bypasses __getattr__.
# Implement required special methods explicitly.


# =============================================================================
# 27. DESCRIPTORS
# =============================================================================

# A descriptor is an object defining one or more of
#
# __get__(self, instance, owner)
# __set__(self, instance, value)
# __delete__(self, instance)
#
# __set_name__ can learn the attribute name during class creation.


# -----------------------------------------------------------------------------
# 27.1 A simple descriptor
# -----------------------------------------------------------------------------

class Greeting:
    def __get__(self, instance, owner=None):
        if instance is None:
            return self

        return f"Hello, {instance.name}!"


class Person:
    greeting = Greeting()

    def __init__(self, name):
        self.name = name


ada = Person("Ada")
grace = Person("Grace")

ada.greeting                    # => 'Hello, Ada!'
grace.greeting                  # => 'Hello, Grace!'

type(Person.greeting)           # => <class '__main__.Greeting'>

# The Greeting descriptor lives in the class namespace.


# -----------------------------------------------------------------------------
# 27.2 A reusable validation descriptor
# -----------------------------------------------------------------------------

class NonNegativeInteger:
    def __set_name__(self, owner, name):
        self.public_name = name
        self.storage_name = "_" + name

    def __get__(self, instance, owner=None):
        if instance is None:
            return self

        return getattr(instance, self.storage_name)

    def __set__(self, instance, value):
        if type(value) is not int:
            raise TypeError(f"{self.public_name} must be an integer")

        if value < 0:
            raise ValueError(f"{self.public_name} cannot be negative")

        setattr(instance, self.storage_name, value)

    def __delete__(self, instance):
        delattr(instance, self.storage_name)


class Product:
    price = NonNegativeInteger()
    quantity = NonNegativeInteger()

    def __init__(self, price, quantity):
        self.price = price
        self.quantity = quantity

    @property
    def total(self):
        return self.price * self.quantity


product = Product(100, 5)

product.price                   # => 100
product.quantity                # => 5
product.total                   # => 500

product.quantity = 10

product.total                   # => 1000

# product.price = -1            # ValueError
# product.quantity = 3.5        # TypeError

vars(product)

# => {'_price': 100, '_quantity': 10}

Product.price.public_name       # => 'price'

del product.quantity

hasattr(product, "quantity")    # => False


# -----------------------------------------------------------------------------
# 27.3 Descriptor state must be stored per instance
# -----------------------------------------------------------------------------

class IncorrectDescriptor:
    def __get__(self, instance, owner=None):
        return self.value

    def __set__(self, instance, value):
        self.value = value


class Example:
    x = IncorrectDescriptor()


a = Example()
b = Example()

a.x = 10
b.x = 20

a.x                             # => 20
b.x                             # => 20

# Both instances used the same descriptor object.
# Store instance-specific values on the instance or in suitable storage.


# -----------------------------------------------------------------------------
# 27.4 Data and non-data descriptors
# -----------------------------------------------------------------------------

# A descriptor defining __set__ or __delete__ is a data descriptor.
# A descriptor defining only __get__ is a non-data descriptor.

class NonData:
    def __get__(self, instance, owner=None):
        return "descriptor"


class Example:
    value = NonData()


e = Example()

e.value                         # => 'descriptor'

e.value = "instance"

e.value                         # => 'instance'

# Instance attributes can shadow non-data descriptors.


class Example:
    @property
    def value(self):
        return "property"


e = Example()

e.__dict__["value"] = "instance"

e.value                         # => 'property'

# Even a read-only property is a data descriptor.


# -----------------------------------------------------------------------------
# 27.5 Default attribute lookup order
# -----------------------------------------------------------------------------

# For ordinary instance attribute lookup
#
# 1. Search the class MRO for the attribute.
# 2. If a data descriptor was found, invoke it.
# 3. Otherwise examine the instance dictionary.
# 4. Use the non-data descriptor or ordinary class attribute.
# 5. Invoke __getattr__ if lookup raises AttributeError.
#
# Custom __getattribute__ implementations can change this behavior.


# -----------------------------------------------------------------------------
# 27.6 Methods are descriptors
# -----------------------------------------------------------------------------

class Example:
    def greet(self):
        return "Hello"


e = Example()

function = Example.__dict__["greet"]

bound = function.__get__(e, Example)

bound()                         # => 'Hello'

bound.__self__ is e             # => True
bound.__func__ is function      # => True

# Ordinary functions implement the non-data descriptor protocol.


# -----------------------------------------------------------------------------
# 27.7 Assigning a descriptor after class creation
# -----------------------------------------------------------------------------

class Example:
    pass


field = NonNegativeInteger()

Example.score = field

# __set_name__ is not called automatically by later assignment.

field.__set_name__(Example, "score")

e = Example()

e.score = 100

e.score                         # => 100


# -----------------------------------------------------------------------------
# 27.8 Inspecting descriptors without executing them
# -----------------------------------------------------------------------------

import inspect

class Expensive:
    @property
    def result(self):
        print("Computing")
        return 42


obj = Expensive()

getattr(obj, "result")

# Computing
# => 42

descriptor = inspect.getattr_static(obj, "result")

isinstance(descriptor, property)
# => True

# No property computation occurred.


# =============================================================================
# 28. SLOTS, WEAK REFERENCES AND OBJECT LIFETIME
# =============================================================================

# -----------------------------------------------------------------------------
# 28.1 __slots__
# -----------------------------------------------------------------------------

class Point:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


p = Point(3, 4)

p.x                             # => 3
p.y                             # => 4

p.x = 100                       # Allowed

# p.z = 10                      # AttributeError
# vars(p)                       # TypeError

hasattr(p, "__dict__")           # => False

# Slots restrict ordinary attribute storage.
# They can reduce memory usage for large numbers of instances.

# A single slot may be specified as a string.

class Single:
    __slots__ = "value"


# Slot names become class-level member descriptors.

type(Point.__dict__["x"])

# => <class 'member_descriptor'>


# -----------------------------------------------------------------------------
# 28.2 Slots and inheritance
# -----------------------------------------------------------------------------

class Point3D(Point):
    __slots__ = ("z",)

    def __init__(self, x, y, z):
        super().__init__(x, y)
        self.z = z


p = Point3D(1, 2, 3)

p.x, p.y, p.z                   # => (1, 2, 3)

# Omitting slots in a subclass generally restores an instance dictionary.

class FlexiblePoint(Point):
    pass


p = FlexiblePoint(1, 2)

p.color = "red"

vars(p)                         # => {'color': 'red'}

# Explicitly allow a dictionary.

class Flexible:
    __slots__ = ("x", "__dict__")


f = Flexible()

f.x = 1
f.anything = 2

# Slots cannot remove a dictionary inherited from an unslotted base.
# Multiple inheritance with conflicting nonempty slot layouts can fail.


# -----------------------------------------------------------------------------
# 28.3 Weak references
# -----------------------------------------------------------------------------

import weakref

class User:
    def __init__(self, name):
        self.name = name


user = User("Ada")

reference = weakref.ref(user)

reference() is user             # => True
reference().name                # => 'Ada'

del user

# After the object has been collected

reference()                     # => None

# A weak reference does not keep its target alive.

# Safely obtain a strong reference before using the target.

target = reference()

if target is not None:
    print(target.name)


# Slotted instances need weak-reference support in their layout.

class Slotted:
    __slots__ = ("name", "__weakref__")


obj = Slotted()

reference = weakref.ref(obj)

reference() is obj              # => True


# -----------------------------------------------------------------------------
# 28.4 Weak-reference collections
# -----------------------------------------------------------------------------

cache = weakref.WeakValueDictionary()

user = User("Ada")

cache["ada"] = user

"ada" in cache                  # => True

# Once the last strong reference disappears and the user is collected,
# the corresponding weak mapping entry disappears.

weak_keys = weakref.WeakKeyDictionary()

weak_keys[user] = "metadata"

weak_keys[user]                 # => 'metadata'

weak_set = weakref.WeakSet()

weak_set.add(user)

user in weak_set                # => True


# -----------------------------------------------------------------------------
# 28.5 __del__ and finalization
# -----------------------------------------------------------------------------

class Resource:
    def __del__(self):
        print("Finalizing resource")


resource = Resource()

alias = resource

del resource

# alias still references the object.

del alias

# Finalization timing depends on implementation and references.

# Avoid relying on __del__ for timely cleanup.
# Context managers and explicit close methods are covered in Part 5.


# =============================================================================
# 29. COPYING, REPLACEMENT AND OBJECT STATE
# =============================================================================

import copy


# -----------------------------------------------------------------------------
# 29.1 Shallow and deep copying instances
# -----------------------------------------------------------------------------

class Group:
    def __init__(self, members):
        self.members = list(members)


original = Group(["Ada", "Grace"])

shallow = copy.copy(original)
deep = copy.deepcopy(original)

original is shallow             # => False
original is deep                # => False

original.members is shallow.members
# => True

original.members is deep.members
# => False

original.members.append("Alan")

shallow.members                 # => ['Ada', 'Grace', 'Alan']
deep.members                    # => ['Ada', 'Grace']


# -----------------------------------------------------------------------------
# 29.2 Custom copy behavior
# -----------------------------------------------------------------------------

class Document:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __copy__(self):
        return type(self)(self.title, self.pages)

    def __deepcopy__(self, memo):
        cls = type(self)

        clone = cls.__new__(cls)

        memo[id(self)] = clone

        clone.title = copy.deepcopy(self.title, memo)
        clone.pages = copy.deepcopy(self.pages, memo)

        return clone


doc = Document("Python", [["Page 1"]])

a = copy.copy(doc)
b = copy.deepcopy(doc)

a.pages is doc.pages            # => True
b.pages is doc.pages            # => False

# Registering the clone in memo supports cycles and shared references.


# -----------------------------------------------------------------------------
# 29.3 copy.replace() — Python 3.13+
# -----------------------------------------------------------------------------

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __replace__(self, /, **changes):
        unknown = changes.keys() - {"x", "y"}

        if unknown:
            raise TypeError(f"Unknown fields {unknown}")

        return type(self)(
            changes.get("x", self.x),
            changes.get("y", self.y),
        )


p = Point(1, 2)

q = copy.replace(p, x=10)

p.x, p.y                        # => (1, 2)
q.x, q.y                        # => (10, 2)

# copy.replace also supports dataclasses and named tuples.


# -----------------------------------------------------------------------------
# 29.4 Object state hooks
# -----------------------------------------------------------------------------

class Document:
    def __init__(self, text):
        self.text = text
        self._cache = {}

    def __getstate__(self):
        return {"text": self.text}

    def __setstate__(self, state):
        self.text = state["text"]
        self._cache = {}


doc = Document("Hello")

doc.__getstate__()              # => {'text': 'Hello'}

# Related serialization hooks
#
# __getstate__
# __setstate__
# __reduce__
# __reduce_ex__
# __getnewargs__
# __getnewargs_ex__
#
# Part 5 covers serialization and safe data handling.


# =============================================================================
# 30. DATACLASSES
# =============================================================================

# Dataclasses generate common methods from annotated fields.

from dataclasses import dataclass


# -----------------------------------------------------------------------------
# 30.1 Basic dataclass
# -----------------------------------------------------------------------------

@dataclass
class Person:
    name: str
    age: int


ada = Person("Ada", 25)

ada.name                        # => 'Ada'
ada.age                         # => 25

repr(ada)

# => "Person(name='Ada', age=25)"

Person("Ada", 25) == Person("Ada", 25)

# => True

Person("Ada", 25) == Person("Ada", 30)

# => False

# Dataclasses normally generate
#
# __init__
# __repr__
# __eq__
# __match_args__

# Annotations do not automatically validate input.

Person("Ada", "twenty-five")    # Runtime construction succeeds


# -----------------------------------------------------------------------------
# 30.2 Defaults
# -----------------------------------------------------------------------------

@dataclass
class User:
    name: str
    active: bool = True
    role: str = "member"


User("Ada")

# => User(name='Ada', active=True, role='member')

User("Grace", role="admin")

# => User(name='Grace', active=True, role='admin')

# Required positional fields must precede defaulted positional fields.

# @dataclass
# class Invalid:
#     age: int = 25
#     name: str
#
# TypeError


# -----------------------------------------------------------------------------
# 30.3 Mutable fields and default_factory
# -----------------------------------------------------------------------------

from dataclasses import field

# @dataclass
# class Incorrect:
#     items: list = []
#
# ValueError, unhashable default

@dataclass
class ShoppingCart:
    items: list[str] = field(default_factory=list)


a = ShoppingCart()
b = ShoppingCart()

a.items.append("Book")

a.items                         # => ['Book']
b.items                         # => []

a.items is b.items              # => False


# -----------------------------------------------------------------------------
# 30.4 Customizing individual fields
# -----------------------------------------------------------------------------

@dataclass
class Account:
    username: str
    internal_id: int = field(repr=False)
    visits: int = field(default=0, compare=False)


a = Account("Ada", 101, visits=5)
b = Account("Ada", 101, visits=100)

repr(a)

# => "Account(username='Ada', visits=5)"

a == b                          # => True

# repr=False excludes a field from generated repr.
# compare=False excludes a field from generated comparisons.

# Additional field options

@dataclass
class Product:
    name: str

    price: int = field(
        metadata={"unit": "cents"},
        doc="Price in integer cents",   # Python 3.14+
    )


# -----------------------------------------------------------------------------
# 30.5 __post_init__()
# -----------------------------------------------------------------------------

@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)

    def __post_init__(self):
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Dimensions must be positive")

        self.area = self.width * self.height


r = Rectangle(4, 5)

r.area                          # => 20

# Rectangle(-1, 5)              # ValueError

# area is calculated during initialization.

r.width = 10

r.area                          # => 20, the stored area is now stale

# Prefer a computed property when the inputs can change.


# -----------------------------------------------------------------------------
# 30.6 Frozen dataclasses
# -----------------------------------------------------------------------------

@dataclass(frozen=True)
class Point:
    x: int
    y: int


p = Point(3, 4)

# p.x = 100                     # FrozenInstanceError

hash(p)                         # Valid

locations = {
    Point(0, 0): "Origin",
}

locations[Point(0, 0)]          # => 'Origin'

# Frozen behavior is shallow.

@dataclass(frozen=True)
class Group:
    members: list[str]


group = Group(["Ada"])

group.members.append("Grace")

group.members                   # => ['Ada', 'Grace']

# hash(group)                   # TypeError, list is unhashable


# -----------------------------------------------------------------------------
# 30.7 Frozen fields calculated during initialization
# -----------------------------------------------------------------------------

@dataclass(frozen=True)
class Rectangle:
    width: int
    height: int
    area: int = field(init=False)

    def __post_init__(self):
        object.__setattr__(
            self,
            "area",
            self.width * self.height,
        )


r = Rectangle(4, 5)

r.area                          # => 20


# -----------------------------------------------------------------------------
# 30.8 Ordering
# -----------------------------------------------------------------------------

@dataclass(order=True)
class Student:
    grade: int
    name: str


a = Student(90, "Ada")
b = Student(95, "Grace")

a < b                           # => True

students = [
    Student(90, "Grace"),
    Student(80, "Alan"),
    Student(90, "Ada"),
]

sorted(students)

# => [
#     Student(grade=80, name='Alan'),
#     Student(grade=90, name='Ada'),
#     Student(grade=90, name='Grace'),
# ]

# Generated ordering follows field declaration order.

# @dataclass(order=True, eq=False)
# class Invalid:
#     x: int
#
# ValueError

# Generated equality normally requires the same concrete class.


# -----------------------------------------------------------------------------
# 30.9 Keyword-only fields
# -----------------------------------------------------------------------------

@dataclass(kw_only=True)
class Customer:
    name: str
    age: int


Customer(name="Ada", age=25)

# Customer("Ada", 25)           # TypeError

from dataclasses import KW_ONLY

@dataclass
class Booking:
    name: str
    _: KW_ONLY
    quantity: int
    discount: int = 0


Booking("Ada", quantity=3)

# Booking("Ada", 3)             # TypeError

Booking.__match_args__          # => ('name',)

# Keyword-only fields are excluded from generated positional matching.


# -----------------------------------------------------------------------------
# 30.10 ClassVar and InitVar
# -----------------------------------------------------------------------------

from typing import ClassVar
from dataclasses import InitVar, fields

@dataclass
class Invoice:
    currency: ClassVar[str] = "USD"

    subtotal: int
    discount: InitVar[int] = 0

    total: int = field(init=False)

    def __post_init__(self, discount):
        self.total = self.subtotal - discount


invoice = Invoice(1000, discount=200)

invoice.total                   # => 800
invoice.currency                # => 'USD'

[f.name for f in fields(Invoice)]

# => ['subtotal', 'total']

# ClassVar is excluded from ordinary dataclass fields.
# InitVar supplies initialization-only input.


# -----------------------------------------------------------------------------
# 30.11 Dataclass helper functions
# -----------------------------------------------------------------------------

from dataclasses import (
    asdict,
    astuple,
    fields,
    is_dataclass,
    make_dataclass,
    replace,
)

@dataclass
class Person:
    name: str
    age: int


person = Person("Ada", 25)

asdict(person)                  # => {'name': 'Ada', 'age': 25}
astuple(person)                 # => ('Ada', 25)

[f.name for f in fields(person)]

# => ['name', 'age']

is_dataclass(person)            # => True
is_dataclass(Person)            # => True

older = replace(person, age=26)

person.age                      # => 25
older.age                       # => 26

# replace reruns initialization and applicable __post_init__ behavior.

copy.replace(person, name="Grace")

# => Person(name='Grace', age=25)

# asdict and astuple recursively transform nested dataclasses
# and can deep-copy other values.

# Shallow field extraction

{f.name: getattr(person, f.name) for f in fields(person)}

# => {'name': 'Ada', 'age': 25}


# -----------------------------------------------------------------------------
# 30.12 Dynamic dataclasses
# -----------------------------------------------------------------------------

Point = make_dataclass(
    "Point",
    [
        ("x", int),
        ("y", int),
    ],
    frozen=True,
)

Point(1, 2)

# => Point(x=1, y=2)


# -----------------------------------------------------------------------------
# 30.13 Slotted dataclasses
# -----------------------------------------------------------------------------

@dataclass(slots=True, weakref_slot=True)
class Location:
    latitude: float
    longitude: float


location = Location(51.5, -0.1)

hasattr(location, "__dict__")    # => False

weakref.ref(location)() is location
# => True

# weakref_slot=True requires slots=True.
# slots=True creates a replacement class.

# Zero-argument super() can fail in a slots=True dataclass.
# An explicit two-argument super(CurrentClass, self) can resolve it.


# -----------------------------------------------------------------------------
# 30.14 Dataclass inheritance
# -----------------------------------------------------------------------------

@dataclass
class Person:
    name: str


@dataclass
class Employee(Person):
    salary: int


employee = Employee("Ada", 100000)

employee.name                   # => 'Ada'
employee.salary                 # => 100000

# A required positional subclass field cannot follow an inherited
# defaulted positional field.

@dataclass
class Base:
    active: bool = True


@dataclass(kw_only=True)
class Derived(Base):
    name: str


Derived(name="Ada")

# => Derived(active=True, name='Ada')

# A generated initializer does not automatically invoke the initializer
# of an ordinary non-dataclass base.

class Base:
    def __init__(self):
        self.initialized = True


@dataclass
class Derived(Base):
    name: str

    def __post_init__(self):
        super().__init__()


Derived("Ada").initialized      # => True


# -----------------------------------------------------------------------------
# 30.15 Dataclass configuration reference
# -----------------------------------------------------------------------------

# @dataclass(
#     init=True,             Generate __init__
#     repr=True,             Generate __repr__
#     eq=True,               Generate __eq__
#     order=False,           Generate ordering methods
#     unsafe_hash=False,     Force hash generation when enabled
#     frozen=False,          Restrict attribute reassignment
#     match_args=True,       Generate __match_args__
#     kw_only=False,         Make fields keyword-only
#     slots=False,           Generate slots
#     weakref_slot=False,    Add weak-reference support
# )

# Common hash behavior with default unsafe_hash=False
#
# eq=True,  frozen=False     Unhashable by default
# eq=True,  frozen=True      Generated hash
# eq=False                   Existing superclass hash behavior retained
#
# A generated hash still requires hashable participating field values.
# unsafe_hash=True requires careful reasoning about mutability.


# =============================================================================
# 31. ENUMERATIONS
# =============================================================================

from enum import (
    Enum,
    IntEnum,
    StrEnum,
    Flag,
    IntFlag,
    auto,
    unique,
)


# -----------------------------------------------------------------------------
# 31.1 Enum
# -----------------------------------------------------------------------------

class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


Color.RED                       # => <Color.RED: 1>

Color.RED.name                  # => 'RED'
Color.RED.value                 # => 1

Color(1)                        # => Color.RED
Color["RED"]                    # => Color.RED

Color.RED is Color(1)           # => True

Color.RED == 1                  # => False

isinstance(Color.RED, Color)    # => True

list(Color)

# => [<Color.RED: 1>, <Color.GREEN: 2>, <Color.BLUE: 3>]

len(Color)                      # => 3

"RED" in Color.__members__      # => True

1 in Color                      # => True since Python 3.12

# Color(99)                     # ValueError
# Color["PURPLE"]               # KeyError
# Color.RED < Color.BLUE        # TypeError


# -----------------------------------------------------------------------------
# 31.2 auto()
# -----------------------------------------------------------------------------

class Status(Enum):
    PENDING = auto()
    CONFIRMED = auto()
    CANCELLED = auto()


Status.PENDING.value            # => 1
Status.CONFIRMED.value          # => 2
Status.CANCELLED.value          # => 3


# -----------------------------------------------------------------------------
# 31.3 Aliases and unique values
# -----------------------------------------------------------------------------

class Response(Enum):
    OK = 200
    SUCCESS = 200
    NOT_FOUND = 404


Response.OK is Response.SUCCESS
# => True

Response.SUCCESS.name           # => 'OK'

len(Response)                   # => 2

list(Response.__members__)

# => ['OK', 'SUCCESS', 'NOT_FOUND']

# @unique
# class Invalid(Enum):
#     FIRST = 1
#     SECOND = 1
#
# ValueError

# Python 3.13+ allows explicit alias registration.

Response.OK._add_alias_("ACCEPTED_ALIAS")

Response.ACCEPTED_ALIAS is Response.OK
# => True

Response.OK._add_value_alias_(299)

Response(299) is Response.OK    # => True


# -----------------------------------------------------------------------------
# 31.4 IntEnum
# -----------------------------------------------------------------------------

class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


Priority.HIGH > Priority.LOW    # => True
Priority.HIGH == 3              # => True

Priority.HIGH + 1               # => 4
type(Priority.HIGH + 1)         # => <class 'int'>


# -----------------------------------------------------------------------------
# 31.5 StrEnum
# -----------------------------------------------------------------------------

class TicketType(StrEnum):
    ADULT = "adult"
    CHILD = "child"
    SENIOR = auto()


TicketType.ADULT == "adult"     # => True

str(TicketType.CHILD)           # => 'child'

TicketType.SENIOR.value         # => 'senior'

TicketType("adult")             # => TicketType.ADULT

# TicketType("ADULT")           # ValueError

# StrEnum auto() generates the lowercase member name.


# -----------------------------------------------------------------------------
# 31.6 Custom enum methods
# -----------------------------------------------------------------------------

class TicketType(StrEnum):
    ADULT = "adult"
    CHILD = "child"

    @property
    def price(self):
        if self is TicketType.ADULT:
            return 1250

        return 750

    @classmethod
    def parse(cls, text):
        return cls(text.strip().casefold())


TicketType.ADULT.price          # => 1250
TicketType.CHILD.price          # => 750

TicketType.parse("  ADULT ")    # => TicketType.ADULT


# -----------------------------------------------------------------------------
# 31.7 Custom missing-value resolution
# -----------------------------------------------------------------------------

class Direction(StrEnum):
    NORTH = "north"
    SOUTH = "south"

    @classmethod
    def _missing_(cls, value):
        if isinstance(value, str):
            normalized = value.strip().casefold()

            for member in cls:
                if member.value == normalized:
                    return member

        return None


Direction(" NORTH ")            # => Direction.NORTH

# Direction("east")             # ValueError


# -----------------------------------------------------------------------------
# 31.8 Flag
# -----------------------------------------------------------------------------

class Permission(Flag):
    READ = auto()
    WRITE = auto()
    EXECUTE = auto()


Permission.READ.value           # => 1
Permission.WRITE.value          # => 2
Permission.EXECUTE.value        # => 4

access = Permission.READ | Permission.WRITE

Permission.READ in access       # => True
Permission.EXECUTE in access    # => False

access & Permission.READ        # => Permission.READ

access ^ Permission.WRITE       # => Permission.READ

~access                         # => Permission.EXECUTE

len(access)                     # => 2

bool(Permission(0))             # => False

access |= Permission.EXECUTE

Permission.EXECUTE in access    # => True


# -----------------------------------------------------------------------------
# 31.9 IntFlag
# -----------------------------------------------------------------------------

class Access(IntFlag):
    READ = 1
    WRITE = 2
    EXECUTE = 4


access = Access.READ | Access.WRITE

int(access)                     # => 3
access == 3                     # => True

access | 4                      # => Access.READ|WRITE|EXECUTE

# Ordinary Enum classes containing members cannot be extended
# by adding more enum members through subclassing.


# =============================================================================
# 32. CLASS DECORATORS AND SUBCLASS INITIALIZATION
# =============================================================================

# -----------------------------------------------------------------------------
# 32.1 Class decorators
# -----------------------------------------------------------------------------

def add_category(cls):
    cls.category = "example"
    return cls


@add_category
class Product:
    pass


Product.category               # => 'example'

# Equivalent
#
# class Product:
#     pass
#
# Product = add_category(Product)


# -----------------------------------------------------------------------------
# 32.2 Parameterized class decorators
# -----------------------------------------------------------------------------

registry = {}

def register(name):
    def decorator(cls):
        registry[name] = cls
        return cls

    return decorator


@register("email")
class Email:
    def send(self):
        return "Sending email"


@register("sms")
class SMS:
    def send(self):
        return "Sending SMS"


registry["email"]().send()     # => 'Sending email'
registry["sms"]().send()       # => 'Sending SMS'


# -----------------------------------------------------------------------------
# 32.3 __init_subclass__()
# -----------------------------------------------------------------------------

class Plugin:
    registry = {}

    def __init_subclass__(cls, *, name, **kwargs):
        super().__init_subclass__(**kwargs)

        if name in cls.registry:
            raise ValueError("Duplicate plugin name")

        cls.registry[name] = cls


class EmailPlugin(Plugin, name="email"):
    def run(self):
        return "Email"


class SMSPlugin(Plugin, name="sms"):
    def run(self):
        return "SMS"


Plugin.registry["email"]().run()

# => 'Email'

Plugin.registry["sms"]().run()

# => 'SMS'

# __init_subclass__ runs when a subclass is created.
# It behaves as a class method automatically.


# -----------------------------------------------------------------------------
# 32.4 Validate subclasses
# -----------------------------------------------------------------------------

class Command:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)

        if "execute" not in cls.__dict__:
            raise TypeError("Subclass must define execute()")


class Hello(Command):
    def execute(self):
        return "Hello"


# class Broken(Command):
#     pass
#
# TypeError during class creation.

# This particular rule requires a direct definition.
# ABCs are usually more suitable for inherited abstract-method contracts.


# =============================================================================
# 33. METACLASSES AND DYNAMIC CLASS CREATION
# =============================================================================

# An instance is created by a class.
# A class is created by a metaclass.

class Person:
    pass


p = Person()

type(p) is Person              # => True
type(Person) is type           # => True

type(type) is type             # => True
type(object) is type           # => True

issubclass(type, object)       # => True


# -----------------------------------------------------------------------------
# 33.1 The two forms of type()
# -----------------------------------------------------------------------------

type(42)                       # => <class 'int'>

# type(name, bases, namespace) constructs a class dynamically.

Person = type(
    "Person",
    (),
    {
        "species": "Human",
    },
)

p = Person()

p.species                      # => 'Human'

# Equivalent class syntax

class Person:
    species = "Human"


# Dynamic class with methods

def initialize(self, name):
    self.name = name


def greet(self):
    return f"Hello, {self.name}!"


DynamicPerson = type(
    "DynamicPerson",
    (),
    {
        "__init__": initialize,
        "greet": greet,
    },
)

p = DynamicPerson("Ada")

p.greet()                      # => 'Hello, Ada!'


# -----------------------------------------------------------------------------
# 33.2 Dynamic inheritance
# -----------------------------------------------------------------------------

class Animal:
    def eat(self):
        return "Eating"


Dog = type(
    "Dog",
    (Animal,),
    {
        "speak": lambda self: "Woof",
    },
)

Dog().eat()                    # => 'Eating'
Dog().speak()                  # => 'Woof'


# -----------------------------------------------------------------------------
# 33.3 Custom metaclasses
# -----------------------------------------------------------------------------

class Meta(type):
    def __new__(mcls, name, bases, namespace, **kwargs):
        print("Creating class", name)

        namespace["category"] = "generated"

        return super().__new__(
            mcls,
            name,
            bases,
            namespace,
            **kwargs,
        )


class Example(metaclass=Meta):
    pass

# Creating class Example

Example.category                # => 'generated'

type(Example) is Meta           # => True
type(Example()) is Example      # => True


# -----------------------------------------------------------------------------
# 33.4 Metaclass __call__()
# -----------------------------------------------------------------------------

class LoggingMeta(type):
    def __call__(cls, *args, **kwargs):
        print("Creating instance of", cls.__name__)

        return super().__call__(*args, **kwargs)


class Person(metaclass=LoggingMeta):
    def __init__(self, name):
        self.name = name


p = Person("Ada")

# Creating instance of Person

p.name                          # => 'Ada'


# -----------------------------------------------------------------------------
# 33.5 Complete class creation order
# -----------------------------------------------------------------------------

class Meta(type):
    @classmethod
    def __prepare__(mcls, name, bases, **kwargs):
        print("1. Preparing namespace")
        return {}

    def __new__(mcls, name, bases, namespace, **kwargs):
        print("3. Metaclass __new__")

        return super().__new__(
            mcls, name, bases, namespace, **kwargs
        )

    def __init__(cls, name, bases, namespace, **kwargs):
        print("6. Metaclass __init__")

        super().__init__(name, bases, namespace)

    def __call__(cls, *args, **kwargs):
        print("8. Metaclass __call__")

        return super().__call__(*args, **kwargs)


class Field:
    def __set_name__(self, owner, name):
        print("4. Descriptor __set_name__")


class Base:
    def __init_subclass__(cls, **kwargs):
        print("5. Base __init_subclass__")

        super().__init_subclass__(**kwargs)


def decorate(cls):
    print("7. Class decorator")
    return cls


@decorate
class Record(Base, metaclass=Meta):
    print("2. Executing class body")

    identifier = Field()

    def __init__(self):
        print("9. Instance __init__")


record = Record()

# 1. Preparing namespace
# 2. Executing class body
# 3. Metaclass __new__
# 4. Descriptor __set_name__
# 5. Base __init_subclass__
# 6. Metaclass __init__
# 7. Class decorator
# 8. Metaclass __call__
# 9. Instance __init__

# A custom metaclass that transforms the namespace must preserve
# the compiler-provided __classcell__ when present.


# -----------------------------------------------------------------------------
# 33.6 Custom instance and subclass checks
# -----------------------------------------------------------------------------

class IntegerMeta(type):
    def __instancecheck__(cls, instance):
        return type(instance) is int

    def __subclasscheck__(cls, subclass):
        return subclass is int


class ExactInteger(metaclass=IntegerMeta):
    pass


isinstance(42, ExactInteger)    # => True
isinstance(True, ExactInteger)  # => False

issubclass(int, ExactInteger)   # => True

# __instancecheck__ and __subclasscheck__ belong on the metaclass.


# -----------------------------------------------------------------------------
# 33.7 Metaclass conflicts
# -----------------------------------------------------------------------------

class MetaA(type):
    pass


class MetaB(type):
    pass


class A(metaclass=MetaA):
    pass


class B(metaclass=MetaB):
    pass


# class C(A, B):
#     pass
#
# TypeError, metaclass conflict.

class CombinedMeta(MetaA, MetaB):
    pass


class C(A, B, metaclass=CombinedMeta):
    pass


# The selected metaclass must be compatible with every base metaclass.


# -----------------------------------------------------------------------------
# 33.8 __class_getitem__()
# -----------------------------------------------------------------------------

class Example:
    def __class_getitem__(cls, item):
        return cls.__name__, item


Example[int]                   # => ('Example', <class 'int'>)

Example["hello"]               # => ('Example', 'hello')

Example[int, str]

# => ('Example', (<class 'int'>, <class 'str'>))

# This hook supports class subscription.
# Generic built-ins such as list[int] use related machinery.


# -----------------------------------------------------------------------------
# 33.9 __mro_entries__()
# -----------------------------------------------------------------------------

class ActualBase:
    def greet(self):
        return "Hello"


class BaseProvider:
    def __mro_entries__(self, bases):
        return (ActualBase,)


provider = BaseProvider()

class Derived(provider):
    pass


Derived.__bases__              # => (ActualBase,)

Derived().greet()              # => 'Hello'

from types import get_original_bases

get_original_bases(Derived)    # => (provider,)

# Non-type bases can participate in base-class resolution.


# =============================================================================
# 34. RUNTIME TYPES AND ADVANCED INTROSPECTION
# =============================================================================

import types
import inspect


# -----------------------------------------------------------------------------
# 34.1 Runtime type objects
# -----------------------------------------------------------------------------

types.NoneType is type(None)                 # => True
types.EllipsisType is type(...)              # => True

types.NotImplementedType is type(NotImplemented)
# => True

def example(x):
    return x


type(example) is types.FunctionType          # => True

type(len) is types.BuiltinFunctionType      # => True

type(example.__code__) is types.CodeType    # => True

type(types) is types.ModuleType             # => True

type((x for x in [])) is types.GeneratorType
# => True

type(list.append)                   # => <class 'method_descriptor'>
type([].append)                     # => <class 'builtin_function_or_method'>


# -----------------------------------------------------------------------------
# 34.2 Bound methods and static introspection
# -----------------------------------------------------------------------------

class Example:
    def method(self):
        return 42


e = Example()

isinstance(e.method, types.MethodType)
# => True

inspect.ismethod(e.method)          # => True
inspect.isfunction(Example.method)  # => True

inspect.isclass(Example)            # => True
inspect.ismodule(types)             # => True

inspect.getmembers(Example, inspect.isfunction)

# Returns name-function pairs for matching attributes.

inspect.getattr_static(e, "method") is Example.method

# => True


# -----------------------------------------------------------------------------
# 34.3 Class metadata
# -----------------------------------------------------------------------------

class Example:
    """A demonstration class."""

    category = "demo"

    def __init__(self):
        self.value = 42


Example.__name__                    # => 'Example'
Example.__qualname__                # => 'Example'
Example.__doc__                     # => 'A demonstration class.'
Example.__bases__                   # => (object,)
Example.__mro__                     # => (Example, object)

Example.__subclasses__()            # Direct live subclasses

Example.__firstlineno__             # First class definition line, 3.13+
Example.__static_attributes__       # => ('value',), 3.13+

# __static_attributes__ describes certain attributes assigned
# through self in methods defined in the class body.


# -----------------------------------------------------------------------------
# 34.4 Generic aliases
# -----------------------------------------------------------------------------

alias = list[int]

type(alias)                         # => <class 'types.GenericAlias'>

alias.__origin__ is list            # => True
alias.__args__                      # => (<class 'int'>,)

list[int] == types.GenericAlias(list, int)

# => True

values = list[int]([1, 2, 3])

type(values)                        # => <class 'list'>

# Parameterized built-in construction does not enforce element types.

list[int](["a", "b"])               # => ['a', 'b']

# isinstance([1, 2], list[int])     # TypeError

isinstance([1, 2], list)            # => True


# -----------------------------------------------------------------------------
# 34.5 Union types
# -----------------------------------------------------------------------------

from typing import Union, get_origin, get_args

Number = int | float

isinstance(42, Number)              # => True
isinstance(3.14, Number)            # => True
isinstance("42", Number)            # => False

int | int                           # => <class 'int'>

(int | str) == (str | int)          # => True

(int | str) == Union[int, str]      # => True

get_args(int | str)                 # => (int, str)

# Python 3.14 unifies the runtime union types.

types.UnionType is Union            # => True

get_origin(int | str) is Union      # => True

# Invalid union branches can be masked by short-circuiting.

isinstance(1, int | list[int])      # => True

# isinstance([], int | list[int])   # TypeError


# -----------------------------------------------------------------------------
# 34.6 Code objects, frames and tracebacks
# -----------------------------------------------------------------------------

def calculate(a, b):
    result = a + b
    return result


code = calculate.__code__

code.co_name                        # => 'calculate'
code.co_argcount                    # => 2
code.co_varnames                    # => ('a', 'b', 'result')

code.co_freevars                    # Enclosing names used by this function
code.co_cellvars                    # Locals captured by nested functions
code.co_code                        # Compiled bytecode

# Frames describe active or suspended execution.

def current_function():
    frame = inspect.currentframe()

    try:
        return frame.f_code.co_name
    finally:
        del frame


current_function()                 # => 'current_function' on CPython

# Tracebacks retain execution context.

try:
    1 / 0
except ZeroDivisionError as error:
    traceback = error.__traceback__

    print(traceback.tb_lineno)
    print(traceback.tb_frame.f_code.co_name)

    del traceback

# Avoid unnecessarily retaining frames and traceback objects.


# =============================================================================
# 35. TYPE HINTS AND STATIC TYPING
# =============================================================================

# Type hints describe intended types for people and tools.
# Python normally executes without enforcing them.

name: str = "Ada"
age: int = 25
height: float = 1.75
active: bool = True

age = "twenty-five"             # Runs, but a type checker should flag it.


# -----------------------------------------------------------------------------
# 35.1 Collection types
# -----------------------------------------------------------------------------

numbers: list[int] = [1, 2, 3]

names: set[str] = {"Ada", "Grace"}

prices: dict[str, int] = {
    "adult": 1250,
    "child": 750,
}

point: tuple[int, int] = (3, 4)

record: tuple[str, int, bool] = ("Ada", 25, True)

values: tuple[int, ...] = (1, 2, 3, 4, 5)

single: tuple[int] = (42,)

empty: tuple[()] = ()

matrix: list[list[int]] = [
    [1, 2],
    [3, 4],
]

users: dict[str, list[str]] = {
    "admins": ["Ada"],
    "members": ["Grace"],
}


# -----------------------------------------------------------------------------
# 35.2 Union types and optional values
# -----------------------------------------------------------------------------

from typing import Optional, Union

value: int | str = 42

value = "Hello"

result: int | None = None

result = 100

Optional[int] == (int | None)       # => True

Union[int, str] == (int | str)      # => True

# An optional value and an optional argument are different concepts.

def required(value: int | None):
    return value


required(None)                  # => None

# required()                    # TypeError

def optional(value: int | None = None):
    return value


optional()                      # => None


# -----------------------------------------------------------------------------
# 35.3 Any versus object
# -----------------------------------------------------------------------------

from typing import Any

def unrestricted(value: Any):
    return value.upper()


def restricted(value: object):
    if isinstance(value, str):
        return value.upper()

    return None


# Any permits operations without meaningful static checking.
# object usually requires narrowing before type-specific operations.

restricted("Python")            # => 'PYTHON'
restricted(42)                  # => None

# unrestricted(42)              # AttributeError


# -----------------------------------------------------------------------------
# 35.4 Abstract collection annotations
# -----------------------------------------------------------------------------

from collections.abc import (
    Iterable,
    Iterator,
    Sequence,
    Mapping,
    MutableMapping,
    Callable,
    Generator,
)

def total(numbers: Iterable[int]) -> int:
    return sum(numbers)


total([1, 2, 3])                # => 6
total((1, 2, 3))                # => 6
total(range(4))                 # => 6

def first(items: Sequence[str]) -> str:
    return items[0]


def get_price(prices: Mapping[str, int], name: str) -> int:
    return prices[name]


def update_price(
    prices: MutableMapping[str, int],
    name: str,
    price: int,
) -> None:
    prices[name] = price


# Choose an annotation describing the operations actually required.


# -----------------------------------------------------------------------------
# 35.5 Callable and generator annotations
# -----------------------------------------------------------------------------

def apply(
    function: Callable[[int], int],
    value: int,
) -> int:
    return function(value)


def execute(function: Callable[..., str]) -> str:
    return function()


def numbers(limit: int) -> Iterator[int]:
    yield from range(limit)


def accumulator() -> Generator[int, int, str]:
    total = 0

    while total < 100:
        value = yield total
        total += value

    return "Finished"


# Generator[YieldType, SendType, ReturnType]


# -----------------------------------------------------------------------------
# 35.6 Type aliases
# -----------------------------------------------------------------------------

# Traditional assignment aliases

UserId = int

identifier: UserId = 42

# Python 3.12+ type statement

type Coordinates = tuple[float, float]

point: Coordinates = (10.5, 20.2)

type UserRecord = dict[str, str | int]

record: UserRecord = {
    "name": "Ada",
    "age": 25,
}

type Matrix = list[list[float]]

# Runtime type alias objects resolve their values lazily.

Coordinates.__name__             # => 'Coordinates'
Coordinates.__value__            # => tuple[float, float]

# isinstance(point, Coordinates) # TypeError

# Recursive aliases

type JSON = (
    None
    | bool
    | int
    | float
    | str
    | list[JSON]
    | dict[str, JSON]
)

# Use the following ordering for a runtime-evaluable union expression.

type JSONValue = (
    bool
    | int
    | float
    | str
    | None
    | list[JSONValue]
    | dict[str, JSONValue]
)


# -----------------------------------------------------------------------------
# 35.7 NewType
# -----------------------------------------------------------------------------

from typing import NewType

CustomerId = NewType("CustomerId", int)
OrderId = NewType("OrderId", int)

customer_id = CustomerId(100)
order_id = OrderId(100)

type(customer_id)                # => <class 'int'>

customer_id == order_id          # => True at runtime

def find_customer(identifier: CustomerId):
    return identifier


find_customer(customer_id)

# find_customer(order_id)
# Static type-checking error.

# NewType creates a distinct static type while retaining the underlying value.

value = 1000

CustomerId(value) is value       # => True


# -----------------------------------------------------------------------------
# 35.8 Literal
# -----------------------------------------------------------------------------

from typing import Literal

type Direction = Literal["north", "south", "east", "west"]

def move(direction: Direction) -> str:
    return f"Moving {direction}"


move("north")                   # => 'Moving north'

move("up")                      # Runs, static type-checking error

# Add runtime validation separately when needed.

def move(direction: Direction) -> str:
    if direction not in {"north", "south", "east", "west"}:
        raise ValueError("Invalid direction")

    return f"Moving {direction}"


# -----------------------------------------------------------------------------
# 35.9 TypedDict
# -----------------------------------------------------------------------------

from typing import TypedDict, Required, NotRequired, ReadOnly

class UserData(TypedDict):
    name: str
    age: int
    email: NotRequired[str]


user: UserData = {
    "name": "Ada",
    "age": 25,
}

type(user)                      # => <class 'dict'>

user["name"]                    # => 'Ada'

# isinstance(user, UserData)    # TypeError

class Settings(TypedDict, total=False):
    username: Required[str]
    theme: str
    language: str


class Record(TypedDict):
    identifier: ReadOnly[int]
    description: str


record: Record = {
    "identifier": 42,
    "description": "Example",
}

# record["identifier"] = 100
# Static type-checking error. The runtime dictionary remains mutable.

UserData.__required_keys__       # => frozenset({'name', 'age'})
UserData.__optional_keys__       # => frozenset({'email'})

Record.__readonly_keys__         # => frozenset({'identifier'})


# -----------------------------------------------------------------------------
# 35.10 NamedTuple
# -----------------------------------------------------------------------------

from typing import NamedTuple

class Point(NamedTuple):
    x: float
    y: float

    def distance_squared(self) -> float:
        return self.x ** 2 + self.y ** 2


point = Point(3, 4)

point.x                          # => 3
point[1]                         # => 4

point.distance_squared()         # => 25

x, y = point

point._asdict()                  # => {'x': 3, 'y': 4}

point._replace(x=10)             # => Point(x=10, y=4)

# NamedTuple instances are tuple subclasses.


# -----------------------------------------------------------------------------
# 35.11 Annotated
# -----------------------------------------------------------------------------

from typing import Annotated, get_type_hints

type PositiveInteger = Annotated[int, "Must be positive"]

def purchase(
    quantity: Annotated[int, "Minimum 1", "Maximum 8"],
) -> int:
    return quantity * 1250


get_type_hints(purchase)

# => {'quantity': int, 'return': int}

get_type_hints(purchase, include_extras=True)

# Preserves Annotated metadata.

# The metadata requires a consumer to interpret or enforce it.


# -----------------------------------------------------------------------------
# 35.12 Final, final and override
# -----------------------------------------------------------------------------

from typing import Final, final, override

MAX_TICKETS: Final[int] = 8

# MAX_TICKETS = 100
# Static type-checking error.

@final
class FinalClass:
    pass


# class Child(FinalClass):
#     pass
#
# Static type-checking error. Python can still execute this definition.

class Animal:
    def speak(self) -> str:
        return "Sound"

    @final
    def category(self) -> str:
        return "Animal"


class Dog(Animal):
    @override
    def speak(self) -> str:
        return "Woof"


# @override helps type checkers catch accidental method name mistakes.


# -----------------------------------------------------------------------------
# 35.13 Self
# -----------------------------------------------------------------------------

from typing import Self

class Builder:
    def __init__(self):
        self.parts: list[str] = []

    def add(self, text: str) -> Self:
        self.parts.append(text)
        return self

    @classmethod
    def empty(cls) -> Self:
        return cls()


class SpecialBuilder(Builder):
    pass


result = SpecialBuilder.empty().add("Hello")

type(result)                     # => SpecialBuilder

# Self preserves the concrete subclass in the inferred return type.


# -----------------------------------------------------------------------------
# 35.14 Never and NoReturn
# -----------------------------------------------------------------------------

from typing import Never, NoReturn

def fail(message: str) -> NoReturn:
    raise ValueError(message)


def impossible(value: Never) -> Never:
    raise RuntimeError(f"Unexpected value {value!r}")


# Never represents a type with no possible values.
# NoReturn traditionally describes functions that never return normally.


# -----------------------------------------------------------------------------
# 35.15 cast()
# -----------------------------------------------------------------------------

from typing import cast

value: object = "Hello"

text = cast(str, value)

text.upper()                     # => 'HELLO'

# cast changes the type checker's interpretation.
# It performs no runtime conversion or validation.

x = cast(int, "123")

type(x)                          # => <class 'str'>

# x + 1                          # TypeError

int("123")                       # => 123, actual conversion


# -----------------------------------------------------------------------------
# 35.16 Type narrowing
# -----------------------------------------------------------------------------

def describe(value: str | int | None) -> str:
    if value is None:
        return "Missing"

    if isinstance(value, int):
        return f"Number {value}"

    return value.upper()


describe(None)                  # => 'Missing'
describe(42)                    # => 'Number 42'
describe("hello")               # => 'HELLO'


# -----------------------------------------------------------------------------
# 35.17 TypeGuard and TypeIs
# -----------------------------------------------------------------------------

from typing import TypeGuard, TypeIs

def is_string_list(values: list[object]) -> TypeGuard[list[str]]:
    return all(isinstance(value, str) for value in values)


def joined(values: list[object]) -> str | None:
    if is_string_list(values):
        return ", ".join(values)

    return None


joined(["Ada", "Grace"])        # => 'Ada, Grace'
joined(["Ada", 42])             # => None

# TypeIs — Python 3.13+

def is_text(value: object) -> TypeIs[str]:
    return isinstance(value, str)


def process(value: str | int):
    if is_text(value):
        return value.upper()

    return value * 2


process("hello")                # => 'HELLO'
process(5)                      # => 10

# TypeIs can narrow both branches and requires a compatible subtype.
# TypeGuard can express transformations such as list[object] to list[str].


# -----------------------------------------------------------------------------
# 35.18 TYPE_CHECKING
# -----------------------------------------------------------------------------

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from some_package import ExternalType


TYPE_CHECKING                   # => False at runtime

# Type checkers treat TYPE_CHECKING as True.

# Useful for imports needed only by static type analysis.
# Runtime annotation evaluation may still require those names.


# =============================================================================
# 36. GENERICS AND ADVANCED TYPING
# =============================================================================

# Generic types express relationships between input and output types.


# -----------------------------------------------------------------------------
# 36.1 Generic functions — Python 3.12+
# -----------------------------------------------------------------------------

def identity[T](value: T) -> T:
    return value


identity(42)                    # => 42
identity("Hello")               # => 'Hello'

def first[T](items: Sequence[T]) -> T:
    return items[0]


first([1, 2, 3])                # => 1
first(["Ada", "Grace"])         # => 'Ada'

# The inferred return type follows the element type.


# -----------------------------------------------------------------------------
# 36.2 Generic classes
# -----------------------------------------------------------------------------

class Box[T]:
    def __init__(self, value: T):
        self.value = value

    def get(self) -> T:
        return self.value

    def set(self, value: T) -> None:
        self.value = value


integer_box = Box[int](42)
string_box = Box[str]("Hello")

integer_box.get()               # => 42
string_box.get()                # => 'Hello'

integer_box.set(100)

# integer_box.set("Hello")      # Static type-checking error

type(integer_box) is Box        # => True

Box.__type_params__             # => (T,)

# isinstance(integer_box, Box[int])   # TypeError

isinstance(integer_box, Box)    # => True


# -----------------------------------------------------------------------------
# 36.3 Multiple type parameters
# -----------------------------------------------------------------------------

class Pair[K, V]:
    def __init__(self, key: K, value: V):
        self.key = key
        self.value = value

    def unpack(self) -> tuple[K, V]:
        return self.key, self.value


pair = Pair[str, int]("age", 25)

pair.unpack()                   # => ('age', 25)


# -----------------------------------------------------------------------------
# 36.4 Generic type aliases
# -----------------------------------------------------------------------------

type Result[T] = tuple[T, str | None]

type Matrix[T] = list[list[T]]

type Lookup[K, V] = dict[K, V]

numbers: Matrix[int] = [
    [1, 2],
    [3, 4],
]

result: Result[int] = (42, None)


# -----------------------------------------------------------------------------
# 36.5 Type variable bounds
# -----------------------------------------------------------------------------

from typing import SupportsAbs

def magnitude[T: SupportsAbs[float]](value: T) -> float:
    return abs(value)


magnitude(-4.5)                 # => 4.5
magnitude(3 + 4j)               # => 5.0

class Animal:
    def speak(self) -> str:
        return "Sound"


class Dog(Animal):
    pass


def same_animal[T: Animal](animal: T) -> T:
    return animal


dog = same_animal(Dog())

type(dog)                       # => Dog


# -----------------------------------------------------------------------------
# 36.6 Constrained type parameters
# -----------------------------------------------------------------------------

def concatenate[T: (str, bytes)](a: T, b: T) -> T:
    return a + b


concatenate("Py", "thon")       # => 'Python'
concatenate(b"Py", b"thon")     # => b'Python'

# concatenate("Py", b"thon")    # Type-checking error and runtime TypeError

# Bounds permit compatible subtypes.
# Constraints select from specified type alternatives.


# -----------------------------------------------------------------------------
# 36.7 Type parameter defaults — Python 3.13+
# -----------------------------------------------------------------------------

class Container[T = str]:
    def __init__(self, value: T):
        self.value = value


text: Container = Container("Hello")

number: Container[int] = Container(42)

Container.__type_params__[0].__default__
# => <class 'str'>


# -----------------------------------------------------------------------------
# 36.8 Traditional TypeVar and Generic syntax
# -----------------------------------------------------------------------------

# Common in existing codebases and older Python versions.

from typing import TypeVar, Generic

T = TypeVar("T")

class Box(Generic[T]):
    def __init__(self, value: T):
        self.value = value

    def get(self) -> T:
        return self.value


box = Box[int](42)

box.get()                       # => 42

TAnimal = TypeVar("TAnimal", bound=Animal)

Text = TypeVar("Text", str, bytes)


# -----------------------------------------------------------------------------
# 36.9 Variance
# -----------------------------------------------------------------------------

class Animal:
    pass


class Dog(Animal):
    pass


dogs: list[Dog] = [Dog()]

# animals: list[Animal] = dogs
# Static type-checking error.

# If that assignment were accepted, someone could append an arbitrary
# Animal to a list whose users expect only Dog instances.

def count_animals(animals: Sequence[Animal]) -> int:
    return len(animals)


count_animals(dogs)              # => 1

# Mutable list[T] is invariant.
# Read-only Sequence[T] is covariant.

T_co = TypeVar("T_co", covariant=True)

T_contra = TypeVar("T_contra", contravariant=True)

# Covariance preserves subtype direction.
# Contravariance reverses subtype direction.
# Invariance requires compatible matching type arguments.

# Python 3.12+ generic class syntax supports variance inference.


# -----------------------------------------------------------------------------
# 36.10 ParamSpec and typed decorators
# -----------------------------------------------------------------------------

from typing import ParamSpec, TypeVar
from collections.abc import Callable
from functools import wraps

P = ParamSpec("P")
R = TypeVar("R")

def logged(function: Callable[P, R]) -> Callable[P, R]:
    @wraps(function)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print("Calling", function.__name__)
        return function(*args, **kwargs)

    return wrapper


@logged
def add(a: int, b: int) -> int:
    return a + b


add(2, 3)                       # Prints Calling add, returns 5

# Modern syntax

def logged[**P, R](function: Callable[P, R]) -> Callable[P, R]:
    @wraps(function)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print("Calling", function.__name__)
        return function(*args, **kwargs)

    return wrapper


# ParamSpec retains the wrapped function's parameter structure.


# -----------------------------------------------------------------------------
# 36.11 Concatenate
# -----------------------------------------------------------------------------

from typing import Concatenate

def supply_prefix[**P, R](
    function: Callable[Concatenate[str, P], R],
) -> Callable[P, R]:

    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        return function("INFO", *args, **kwargs)

    return wrapper


@supply_prefix
def message(prefix: str, text: str) -> str:
    return f"{prefix} {text}"


message("Started")              # => 'INFO Started'


# -----------------------------------------------------------------------------
# 36.12 TypeVarTuple
# -----------------------------------------------------------------------------

# Preserve a variable-length sequence of types.

def pack[*Ts](*values: *Ts) -> tuple[*Ts]:
    return values


pack(1, "Ada", True)

# => (1, 'Ada', True)
# Inferred shape resembles tuple[int, str, bool].

class Bundle[*Ts]:
    def __init__(self, *values: *Ts):
        self.values = values


bundle = Bundle(1, "Python", False)

bundle.values                   # => (1, 'Python', False)


# -----------------------------------------------------------------------------
# 36.13 Typed **kwargs
# -----------------------------------------------------------------------------

from typing import TypedDict, Unpack

class Options(TypedDict):
    name: str
    age: int


def create_user(**kwargs: Unpack[Options]) -> str:
    return f"{kwargs['name']} is {kwargs['age']}"


create_user(name="Ada", age=25)

# => 'Ada is 25'

# Static type checkers can now inspect supported keyword names.


# -----------------------------------------------------------------------------
# 36.14 @overload
# -----------------------------------------------------------------------------

from typing import overload

@overload
def double(value: int) -> int:
    ...


@overload
def double(value: str) -> str:
    ...


def double(value: int | str) -> int | str:
    return value * 2


double(5)                       # => 10
double("Hi")                    # => 'HiHi'

# Overload signatures describe type relationships.
# The final implementation handles runtime calls.

from typing import get_overloads

len(get_overloads(double))      # => 2


# -----------------------------------------------------------------------------
# 36.15 Class objects as type annotations
# -----------------------------------------------------------------------------

class Animal:
    pass


class Dog(Animal):
    pass


def create[T: Animal](cls: type[T]) -> T:
    return cls()


dog = create(Dog)

isinstance(dog, Dog)            # => True

# Animal describes an instance.
# type[Animal] describes a compatible class object.


# -----------------------------------------------------------------------------
# 36.16 Runtime inspection of annotations
# -----------------------------------------------------------------------------

from typing import get_args, get_origin, get_type_hints

get_origin(list[int]) is list   # => True

get_args(list[int])             # => (int,)

get_origin(dict[str, int])      # => <class 'dict'>

get_args(dict[str, int])        # => (str, int)

get_args(tuple[int, ...])       # => (int, Ellipsis)

get_origin(int)                 # => None

# Python 3.14 deferred annotations

import annotationlib

class Node:
    value: int
    next: Node | None


annotationlib.get_annotations(
    Node,
    format=annotationlib.Format.STRING,
)

# => {'value': 'int', 'next': 'Node | None'}

get_type_hints(Node)

# Resolves available annotations into runtime objects.

# Annotation evaluation can execute expressions.
# Inspect annotations from trusted sources.


# =============================================================================
# 37. CLASS PATTERN MATCHING
# =============================================================================

# -----------------------------------------------------------------------------
# 37.1 Keyword class patterns
# -----------------------------------------------------------------------------

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


point = Point(3, 4)

match point:
    case Point(x=0, y=0):
        print("Origin")

    case Point(x=x, y=y):
        print(x, y)

# 3 4

# Keyword patterns inspect the specified attributes.


# -----------------------------------------------------------------------------
# 37.2 __match_args__
# -----------------------------------------------------------------------------

class Point:
    __match_args__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


point = Point(3, 4)

match point:
    case Point(0, 0):
        print("Origin")

    case Point(x, 0):
        print("On horizontal axis")

    case Point(0, y):
        print("On vertical axis")

    case Point(x, y):
        print(f"Point at {x}, {y}")

# Point at 3, 4

# Point(x, y) corresponds to Point(x=x, y=y).

# Too many positional subpatterns can raise TypeError.


# -----------------------------------------------------------------------------
# 37.3 Dataclass patterns
# -----------------------------------------------------------------------------

@dataclass(frozen=True)
class Circle:
    radius: float


@dataclass(frozen=True)
class Rectangle:
    width: float
    height: float


def area(shape):
    match shape:
        case Circle(radius) if radius >= 0:
            return math.pi * radius ** 2

        case Rectangle(width, height) if width >= 0 and height >= 0:
            return width * height

        case _:
            raise ValueError("Invalid shape")


area(Rectangle(4, 5))           # => 20

round(area(Circle(3)), 2)       # => 28.27

Circle.__match_args__           # => ('radius',)


# -----------------------------------------------------------------------------
# 37.4 Matching enums
# -----------------------------------------------------------------------------

class Status(Enum):
    PENDING = auto()
    COMPLETED = auto()
    CANCELLED = auto()


def describe(status):
    match status:
        case Status.PENDING:
            return "Waiting"

        case Status.COMPLETED:
            return "Done"

        case Status.CANCELLED:
            return "Cancelled"


describe(Status.COMPLETED)      # => 'Done'

# Use qualified enum names.
# A bare name would normally become a capture pattern.


# =============================================================================
# 38. ADDITIONAL PYTHON PROTOCOLS
# =============================================================================

# -----------------------------------------------------------------------------
# 38.1 Context manager protocol
# -----------------------------------------------------------------------------

class Resource:
    def __enter__(self):
        print("Opening")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing")
        return False

    def use(self):
        print("Using resource")


with Resource() as resource:
    resource.use()

# Opening
# Using resource
# Closing

# A truthy return from __exit__ suppresses a raised exception.
# False or None allows the exception to propagate.

# Part 5 covers context managers comprehensively.


# -----------------------------------------------------------------------------
# 38.2 Filesystem path protocol
# -----------------------------------------------------------------------------

import os

class ProjectPath:
    def __init__(self, filename):
        self.filename = filename

    def __fspath__(self):
        return self.filename


path = ProjectPath("data.txt")

os.fspath(path)                 # => 'data.txt'

# __fspath__ must return str or bytes.


# -----------------------------------------------------------------------------
# 38.3 Buffer protocol — Python 3.12+
# -----------------------------------------------------------------------------

class Packet:
    def __init__(self, data):
        self.data = bytearray(data)

    def __buffer__(self, flags):
        return memoryview(self.data)

    def __release_buffer__(self, view):
        print("Buffer released")


packet = Packet(b"ABC")

with memoryview(packet) as view:
    print(view.tobytes())

# b'ABC'
# Buffer released

# A production buffer exporter must honor the requested buffer flags.


# -----------------------------------------------------------------------------
# 38.4 Asynchronous protocols — preview
# -----------------------------------------------------------------------------

# __await__       Implements awaitable behavior.
# __aiter__       Supplies an asynchronous iterator.
# __anext__       Supplies the next awaitable iteration result.
# __aenter__      Enters an asynchronous context manager.
# __aexit__       Exits an asynchronous context manager.

class AsyncCountdown:
    def __init__(self, start):
        self.current = start

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.current <= 0:
            raise StopAsyncIteration

        value = self.current
        self.current -= 1
        return value


async def consume():
    async for number in AsyncCountdown(3):
        print(number)


# Running consume() in an event loop produces
#
# 3
# 2
# 1

# Part 6 covers asynchronous execution and concurrency.


# =============================================================================
# 39. TEMPLATE STRINGS — PYTHON 3.14+
# =============================================================================

from string.templatelib import Template, Interpolation, convert

name = "Ada"
price = 12.5

formatted = f"Hello {name}, pay ${price:.2f}"

formatted

# => 'Hello Ada, pay $12.50'

template = t"Hello {name}, pay ${price:.2f}"

type(template)

# => <class 'string.templatelib.Template'>

# Template strings preserve literal text and interpolation information.

template.strings

# => ('Hello ', ', pay $', '')

template.values

# => ('Ada', 12.5)

template.interpolations[0].value

# => 'Ada'

template.interpolations[0].expression

# => 'name'

template.interpolations[1].value

# => 12.5

template.interpolations[1].format_spec

# => '.2f'

template.interpolations[1].conversion

# => None


# -----------------------------------------------------------------------------
# 39.1 Iterating over templates
# -----------------------------------------------------------------------------

for part in template:
    print(type(part).__name__)

# str
# Interpolation
# str
# Interpolation

# Iteration skips empty literal strings.

list(t"{1}{2}")

# Contains two Interpolation objects.


# -----------------------------------------------------------------------------
# 39.2 Implementing a template renderer
# -----------------------------------------------------------------------------

def render(template: Template) -> str:
    parts = []

    for part in template:
        match part:
            case str() as text:
                parts.append(text)

            case Interpolation(value, _, conversion, spec):
                converted = convert(value, conversion)
                parts.append(format(converted, spec))

    return "".join(parts)


render(template)

# => 'Hello Ada, pay $12.50'

render(t"Name {name!r}")

# => "Name 'Ada'"


# -----------------------------------------------------------------------------
# 39.3 Constructing and combining templates
# -----------------------------------------------------------------------------

template = Template(
    "Hello ",
    Interpolation("Ada", "name"),
    "!",
)

render(template)                # => 'Hello Ada!'

first = t"Hello {name}"
second = t"!"

combined = first + second

render(combined)                # => 'Hello Ada!'

# Templates preserve structure so applications can choose
# context-appropriate formatting or escaping.


# =============================================================================
# 40. OBJECT-ORIENTED DESIGN PATTERNS
# =============================================================================

# -----------------------------------------------------------------------------
# 40.1 Strategy
# -----------------------------------------------------------------------------

# Substitute different algorithms through a common interface.

class StandardPrice:
    def __call__(self, subtotal):
        return subtotal


class FixedDiscount:
    def __init__(self, discount):
        self.discount = discount

    def __call__(self, subtotal):
        return max(0, subtotal - self.discount)


class Checkout:
    def __init__(self, pricing):
        self.pricing = pricing

    def total(self, prices):
        return self.pricing(sum(prices))


checkout = Checkout(StandardPrice())

checkout.total([100, 200, 300])     # => 600

checkout.pricing = FixedDiscount(100)

checkout.total([100, 200, 300])     # => 500

# Ordinary functions work as strategies too.

checkout.pricing = lambda subtotal: subtotal // 2

checkout.total([100, 200, 300])     # => 300


# -----------------------------------------------------------------------------
# 40.2 Factory
# -----------------------------------------------------------------------------

class Email:
    def send(self):
        return "Email sent"


class TextMessage:
    def send(self):
        return "Text sent"


def create_notifier(kind):
    classes = {
        "email": Email,
        "text": TextMessage,
    }

    if kind not in classes:
        raise ValueError("Unknown notifier")

    return classes[kind]()


notifier = create_notifier("email")

notifier.send()                     # => 'Email sent'


# -----------------------------------------------------------------------------
# 40.3 Adapter
# -----------------------------------------------------------------------------

class ExistingPrinter:
    def output_text(self, text):
        return text.upper()


class PrinterAdapter:
    def __init__(self, printer):
        self.printer = printer

    def send(self, message):
        return self.printer.output_text(message)


adapter = PrinterAdapter(ExistingPrinter())

adapter.send("Hello")               # => 'HELLO'


# -----------------------------------------------------------------------------
# 40.4 Observer
# -----------------------------------------------------------------------------

class EventBus:
    def __init__(self):
        self._listeners = []

    def subscribe(self, listener):
        self._listeners.append(listener)

    def unsubscribe(self, listener):
        self._listeners.remove(listener)

    def publish(self, event):
        for listener in tuple(self._listeners):
            listener(event)


events = EventBus()

events.subscribe(print)

received = []

events.subscribe(received.append)

events.publish("Booking confirmed")

# Booking confirmed

received                            # => ['Booking confirmed']


# -----------------------------------------------------------------------------
# 40.5 Object decorator pattern
# -----------------------------------------------------------------------------

class Text:
    def __init__(self, content):
        self.content = content

    def render(self):
        return self.content


class Bold:
    def __init__(self, component):
        self.component = component

    def render(self):
        return f"<b>{self.component.render()}</b>"


class Italic:
    def __init__(self, component):
        self.component = component

    def render(self):
        return f"<i>{self.component.render()}</i>"


text = Bold(Italic(Text("Hello")))

text.render()                       # => '<b><i>Hello</i></b>'

# This example demonstrates composition of rendering behavior.
# Real HTML rendering requires appropriate escaping of external text.


# -----------------------------------------------------------------------------
# 40.6 Repository
# -----------------------------------------------------------------------------

class UserRepository:
    def __init__(self):
        self._users = {}

    def add(self, identifier, name):
        if identifier in self._users:
            raise ValueError("Duplicate identifier")

        self._users[identifier] = name

    def get(self, identifier):
        return self._users.get(identifier)

    def remove(self, identifier):
        return self._users.pop(identifier)


users = UserRepository()

users.add(1, "Ada")
users.add(2, "Grace")

users.get(1)                       # => 'Ada'

users.remove(1)                    # => 'Ada'

users.get(1)                       # => None

# Part 5 can replace the in-memory storage with SQLite.


# =============================================================================
# 41. PART 4 PROJECT — OBJECT-ORIENTED OBSERVATORY BOOKING SYSTEM
# =============================================================================

# Part 1 introduced ticket pricing.
# Part 2 introduced seat allocation.
# Part 3 introduced booking events and reports.
# Part 4 introduces reusable domain objects and pricing policies.
#
# Requirements
#
#   Represent seats, customers, tickets, bookings and sales.
#   Preserve exact prices using integer cents.
#   Validate objects when constructed.
#   Reject duplicate and unavailable seats.
#   Allow interchangeable pricing policies.
#   Preserve the original price for cancellation refunds.
#   Support iteration over active sales.


# -----------------------------------------------------------------------------
# 41.1 Imports
# -----------------------------------------------------------------------------

from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from enum import StrEnum
from itertools import count
from typing import Protocol, Self


# -----------------------------------------------------------------------------
# 41.2 Seat value object
# -----------------------------------------------------------------------------

@dataclass(frozen=True, slots=True, order=True)
class Seat:
    row: str
    number: int

    def __post_init__(self):
        if not isinstance(self.row, str) or not (
            len(self.row) == 1 and "A" <= self.row <= "Z"
        ):
            raise ValueError("Row must be A through Z")

        if type(self.number) is not int or self.number < 1:
            raise ValueError("Seat number must be a positive integer")

    @classmethod
    def parse(cls, text: str) -> Self:
        text = text.strip()
        digits = text[1:]

        if not (text.isascii() and digits.isdecimal()):
            raise ValueError("Expected a seat such as A12")

        return cls(text[0].upper(), int(digits))

    def __str__(self):
        return f"{self.row}{self.number}"


seat = Seat("A", 1)

str(seat)                           # => 'A1'

Seat.parse(" a01 ") == seat         # => True

Seat("A", 2) < Seat("A", 10)       # => True

# Numeric comparison avoids lexicographic A10-before-A2 ordering.

{Seat("A", 1), Seat.parse("A1")}

# Contains one distinct seat.

# Seat("AA", 1)                     # ValueError
# Seat("A", 0)                      # ValueError
# Seat("A", True)                   # ValueError
# Seat.parse("")                    # ValueError


# -----------------------------------------------------------------------------
# 41.3 Ticket categories
# -----------------------------------------------------------------------------

class Kind(StrEnum):
    ADULT = "adult"
    CHILD = "child"

    @property
    def cents(self):
        return 1250 if self is Kind.ADULT else 750


Kind.ADULT.cents                    # => 1250

Kind.CHILD.cents                    # => 750

Kind("adult")                       # => Kind.ADULT


# -----------------------------------------------------------------------------
# 41.4 Customers
# -----------------------------------------------------------------------------

@dataclass(frozen=True, slots=True)
class Customer:
    name: str

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Customer name required")

        object.__setattr__(
            self,
            "name",
            self.name.strip(),
        )


ada = Customer("  Ada  ")

ada.name                            # => 'Ada'

# Customer("")                      # ValueError
# Customer("    ")                  # ValueError


# -----------------------------------------------------------------------------
# 41.5 Tickets
# -----------------------------------------------------------------------------

@dataclass(frozen=True, slots=True)
class Ticket:
    seat: Seat
    kind: Kind

    def __post_init__(self):
        if not isinstance(self.seat, Seat):
            raise TypeError("Expected a Seat")

        if not isinstance(self.kind, Kind):
            raise TypeError("Expected a Kind")


ticket = Ticket(Seat("A", 1), Kind.ADULT)

ticket.seat                         # => Seat(row='A', number=1)
ticket.kind.cents                   # => 1250

# Ticket(Seat("A", 1), "adult")     # TypeError


# -----------------------------------------------------------------------------
# 41.6 Bookings
# -----------------------------------------------------------------------------

@dataclass(frozen=True, slots=True)
class Booking:
    customer: Customer
    tickets: tuple[Ticket, ...]

    def __post_init__(self):
        if not isinstance(self.customer, Customer):
            raise TypeError("Expected a Customer")

        if not isinstance(self.tickets, tuple) or not all(
            isinstance(ticket, Ticket)
            for ticket in self.tickets
        ):
            raise TypeError("Expected a tuple of tickets")

        if not 1 <= len(self.tickets) <= 8:
            raise ValueError("Choose 1 to 8 tickets")

        if len(self.seats) != len(self.tickets):
            raise ValueError("Duplicate seat in this booking")

    @property
    def seats(self) -> frozenset[Seat]:
        return frozenset(
            ticket.seat
            for ticket in self.tickets
        )

    @property
    def subtotal(self) -> int:
        return sum(
            ticket.kind.cents
            for ticket in self.tickets
        )


booking = Booking(
    Customer("Ada"),
    (
        Ticket(Seat("A", 1), Kind.ADULT),
        Ticket(Seat("A", 2), Kind.CHILD),
    ),
)

booking.subtotal                    # => 2000

len(booking.tickets)                # => 2

Seat("A", 1) in booking.seats       # => True

# Reject duplicate seats, including different ticket types.

# Booking(
#     Customer("Ada"),
#     (
#         Ticket(Seat("A", 1), Kind.ADULT),
#         Ticket(Seat("A", 1), Kind.CHILD),
#     ),
# )
#
# ValueError


# -----------------------------------------------------------------------------
# 41.7 Pricing protocol
# -----------------------------------------------------------------------------

class Pricing(Protocol):
    def __call__(self, booking: Booking, /) -> int:
        ...


# Every pricing policy receives a booking and returns final integer cents.


# -----------------------------------------------------------------------------
# 41.8 Standard pricing
# -----------------------------------------------------------------------------

def standard(booking: Booking) -> int:
    return booking.subtotal


standard(booking)                   # => 2000


# -----------------------------------------------------------------------------
# 41.9 Configurable group discount
# -----------------------------------------------------------------------------

@dataclass(frozen=True, slots=True)
class GroupRate:
    minimum: int = 4
    discount: int = 200

    def __post_init__(self):
        if type(self.minimum) is not int or self.minimum < 1:
            raise ValueError("Invalid group size")

        if type(self.discount) is not int or self.discount < 0:
            raise ValueError("Invalid discount")

    def __call__(self, booking: Booking, /) -> int:
        if len(booking.tickets) < self.minimum:
            return booking.subtotal

        return max(0, booking.subtotal - self.discount)


standard_group_discount = GroupRate()

special_group_discount = GroupRate(
    minimum=5,
    discount=500,
)

# GroupRate instances and standard() both satisfy Pricing.


# -----------------------------------------------------------------------------
# 41.10 Completed sales
# -----------------------------------------------------------------------------

@dataclass(frozen=True, slots=True)
class Sale:
    number: int
    booking: Booking
    total: int


# A sale stores the final charged price.
# Future pricing changes cannot alter an existing sale's amount.


# -----------------------------------------------------------------------------
# 41.11 Box office
# -----------------------------------------------------------------------------

class BoxOffice:
    def __init__(self, layout: Iterable[Seat]):
        seats = tuple(layout)

        if not all(isinstance(seat, Seat) for seat in seats):
            raise TypeError("Invalid seat")

        self._layout = frozenset(seats)

        if len(self._layout) != len(seats):
            raise ValueError("Duplicate seat in layout")

        self._sales: dict[int, Sale] = {}
        self._numbers = count(1)

    def __iter__(self) -> Iterator[Sale]:
        return iter(self._sales.values())

    def __len__(self) -> int:
        return len(self._sales)

    @property
    def available(self) -> frozenset[Seat]:
        taken = {
            ticket.seat
            for sale in self
            for ticket in sale.booking.tickets
        }

        return self._layout - taken

    def sell(
        self,
        booking: Booking,
        price: Pricing = standard,
    ) -> Sale:

        if not isinstance(booking, Booking):
            raise TypeError("Expected a Booking")

        total = price(booking)

        if type(total) is not int or total < 0:
            raise ValueError("Price must be nonnegative integer cents")

        if not booking.seats <= self.available:
            raise ValueError("Unknown or occupied seat")

        sale = Sale(
            next(self._numbers),
            booking,
            total,
        )

        self._sales[sale.number] = sale

        return sale

    def cancel(self, number: int) -> int:
        if type(number) is not int:
            raise TypeError("Expected a sale number")

        return self._sales.pop(number).total


# -----------------------------------------------------------------------------
# 41.12 Create the theater
# -----------------------------------------------------------------------------

layout = [
    Seat("A", number)
    for number in range(1, 7)
]

office = BoxOffice(layout)

len(office)                         # => 0, active sales

sorted(map(str, office.available))

# => ['A1', 'A2', 'A3', 'A4', 'A5', 'A6']


# -----------------------------------------------------------------------------
# 41.13 Create a booking
# -----------------------------------------------------------------------------

ada = Customer("Ada")

order = Booking(
    ada,
    tuple(
        Ticket(seat, Kind.CHILD)
        for seat in layout[:4]
    ),
)

order.subtotal                      # => 3000

standard(order)                     # => 3000

GroupRate()(order)                  # => 2800

GroupRate(minimum=5)(order)         # => 3000


# -----------------------------------------------------------------------------
# 41.14 Complete a sale
# -----------------------------------------------------------------------------

sale = office.sell(order, GroupRate())

sale.number                         # => 1
sale.total                          # => 2800

sale.booking.customer.name          # => 'Ada'

len(office)                         # => 1

sorted(map(str, office.available))

# => ['A5', 'A6']

# office.sell(order)
# ValueError, the requested seats are already occupied.


# -----------------------------------------------------------------------------
# 41.15 Cancel a sale
# -----------------------------------------------------------------------------

refund = office.cancel(sale.number)

refund                              # => 2800

len(office)                         # => 0

len(office.available)               # => 6

# office.cancel(sale.number)        # KeyError, already cancelled

# office.cancel(True)               # TypeError


# -----------------------------------------------------------------------------
# 41.16 Add a new pricing strategy
# -----------------------------------------------------------------------------

def half_price(booking: Booking) -> int:
    return booking.subtotal // 2


sale = office.sell(order, half_price)

sale.number                         # => 2
sale.total                          # => 1500

# No changes to BoxOffice, Booking, Customer or Ticket were needed.


# -----------------------------------------------------------------------------
# 41.17 Generate reports from the objects
# -----------------------------------------------------------------------------

def money(cents):
    sign = "-" if cents < 0 else ""
    dollars, remainder = divmod(abs(cents), 100)

    return f"{sign}${dollars:,}.{remainder:02d}"


for sale in office:
    print(
        sale.number,
        sale.booking.customer.name,
        money(sale.total),
    )

# 2 Ada $15.00

revenue = sum(sale.total for sale in office)

money(revenue)                      # => '$15.00'

sold_tickets = sum(
    len(sale.booking.tickets)
    for sale in office
)

sold_tickets                        # => 4

from collections import Counter

ticket_counts = Counter(
    ticket.kind
    for sale in office
    for ticket in sale.booking.tickets
)

ticket_counts[Kind.CHILD]            # => 4

ticket_counts[Kind.ADULT]            # => 0


# -----------------------------------------------------------------------------
# 41.18 Invalid pricing strategies
# -----------------------------------------------------------------------------

def negative_price(booking):
    return -100


def incorrect_type(booking):
    return True


# office.sell(order, negative_price)
# ValueError

# office.sell(order, incorrect_type)
# ValueError

# Both pricing functions are callable.
# The box office also checks the returned value at runtime.


# -----------------------------------------------------------------------------
# 41.19 Design limitations
# -----------------------------------------------------------------------------

# This educational implementation processes requests sequentially.
# Seat availability is recomputed from active sales.
# A sale cancellation releases every seat in that sale.
# Customer names are descriptive values rather than unique account IDs.
# Pricing policies are assumed to be trusted and free of external effects.
#
# Part 5 will add persistence, structured errors and tests.
# Part 6 will handle concurrent buyers and atomic reservations.


# =============================================================================
# 42. PART 4 MASTERY EXERCISES
# =============================================================================

# =============================================================================
# A. PREDICT THE OUTPUT
# =============================================================================

# 01.

class Example:
    x = 10


a = Example()
b = Example()

a.x = 20
Example.x = 30

a.x, b.x, Example.x


# 02.

class Example:
    items = []


a = Example()
b = Example()

a.items.append(1)
b.items.append(2)

a.items
b.items
a.items is b.items


# 03.

class Example:
    count = 0

    def increment(self):
        self.count += 1


a = Example()
b = Example()

a.increment()
a.increment()
b.increment()

a.count, b.count, Example.count


# 04.

class Parent:
    def name(self):
        return "Parent"


class Child(Parent):
    def name(self):
        return "Child"


obj = Child()

obj.name()
Parent.name(obj)
super(Child, obj).name()


# 05.

class Example:
    def method(self):
        return 42


obj = Example()

obj.method.__self__ is obj

obj.method.__func__ is Example.method

Example.method(obj)


# 06.

class Example:
    def __len__(self):
        return 0

    def __bool__(self):
        return True


obj = Example()

len(obj)
bool(obj)


# 07.

class Example:
    def __len__(self):
        return 5


obj = Example()

obj.__len__ = lambda: 100

obj.__len__()
len(obj)


# 08.

class Example:
    def __eq__(self, other):
        return True


Example.__hash__ is None

# hash(Example())


# 09.

class A:
    def identify(self):
        return ["A"]


class B(A):
    def identify(self):
        return ["B"] + super().identify()


class C(A):
    def identify(self):
        return ["C"] + super().identify()


class D(B, C):
    pass


D().identify()

[cls.__name__ for cls in D.mro()]


# 10.

class Example:
    @property
    def x(self):
        return 100


obj = Example()

obj.__dict__["x"] = 500

obj.x


# 11.

class Example:
    def __new__(cls):
        return "Hello"

    def __init__(self):
        print("Initialized")


type(Example())


# 12.

@dataclass
class Point:
    x: int
    y: int


Point(1, 2) == Point(1, 2)

Point(1, 2) == (1, 2)


# 13.

@dataclass(frozen=True)
class Example:
    items: list[int]


obj = Example([1, 2])

obj.items.append(3)

obj.items

# hash(obj)


# 14.

class Status(Enum):
    START = 1
    BEGIN = 1
    END = 2


Status.START is Status.BEGIN

Status.BEGIN.name

len(Status)

list(Status.__members__)


# 15.

class Example:
    def __call__(self, x):
        return x * 2


obj = Example()

callable(obj)

obj(5)


# 16.

class Example:
    def __getattr__(self, name):
        return 42


obj = Example()

obj.unknown

hasattr(obj, "missing")

getattr(obj, "anything", 100)


# 17.

class A:
    pass


class B(A):
    pass


type(B)

type(B())

isinstance(B, type)

isinstance(B(), A)

issubclass(B, A)


# 18.

class Example:
    __slots__ = ("x",)


obj = Example()

obj.x = 10

hasattr(obj, "__dict__")

# obj.y = 20


# 19.

class Example:
    def __init__(self):
        self.__value = 42


obj = Example()

vars(obj)

obj._Example__value


# 20.

class Example:
    def __getitem__(self, key):
        return key


obj = Example()

obj[1:10:2]

obj[1, 2]

obj[..., 5]


# =============================================================================
# B. FIND AND REPAIR THE BUGS
# =============================================================================

# Bug 1 — Missing self

class Person:
    def greet():
        return "Hello"


# Bug 2 — Returning a value from __init__

class Person:
    def __init__(self, name):
        self.name = name
        return self


# Bug 3 — Shared mutable class state

class ShoppingCart:
    items = []

    def add(self, item):
        self.items.append(item)


# Bug 4 — Recursive property assignment

class Person:
    @property
    def age(self):
        return self.age

    @age.setter
    def age(self, value):
        self.age = value


# Bug 5 — Missing parent initialization

class Parent:
    def __init__(self, name):
        self.name = name


class Child(Parent):
    def __init__(self, name, age):
        self.age = age


# Bug 6 — Invalid representation

class Number:
    def __repr__(self):
        return 42


# Bug 7 — Invalid Boolean result

class Example:
    def __bool__(self):
        return 1


# Bug 8 — Recursive attribute interception

class Example:
    def __getattribute__(self, name):
        return self.__dict__[name]


# Bug 9 — Mutable hashing

class User:
    def __init__(self, name):
        self.name = name

    def __hash__(self):
        return hash(self.name)

    def __eq__(self, other):
        return isinstance(other, User) and self.name == other.name


user = User("Ada")

users = {user}

user.name = "Grace"

# Explain why subsequent membership checks can behave incorrectly.


# Bug 10 — In-place operation forgets to return the object

class Counter:
    def __init__(self):
        self.value = 0

    def __iadd__(self, amount):
        self.value += amount


counter = Counter()

counter += 5

counter                         # Unexpected None


# Bug 11 — Treating a type hint as runtime validation

def divide(a: int, b: int) -> float:
    return a / b


# divide("10", "2")


# Bug 12 — Frozen dataclass with mutable state

@dataclass(frozen=True)
class Configuration:
    options: list[str]


configuration = Configuration(["A"])

configuration.options.append("B")


# =============================================================================
# C. IMPLEMENT THESE CLASSES INDEPENDENTLY
# =============================================================================

# -----------------------------------------------------------------------------
# 01. BankAccount
# -----------------------------------------------------------------------------

class BankAccount:
    pass


# Requirements
#
# Store the balance in integer cents.
# Reject negative initial balances.
# Validate deposits and withdrawals.
# Prevent overdrafts.
# Expose a read-only balance property.
# Support a useful str() and repr().

account = BankAccount(1000)

account.deposit(500)            # Expected balance 1500
account.withdraw(200)           # Expected balance 1300

account.balance                 # Expected 1300


# -----------------------------------------------------------------------------
# 02. Rectangle
# -----------------------------------------------------------------------------

class Rectangle:
    pass


# Validate dimensions using properties.
# Compute area and perimeter dynamically.

rectangle = Rectangle(4, 5)

rectangle.area                  # Expected 20
rectangle.perimeter             # Expected 18

rectangle.width = 10

rectangle.area                  # Expected 50


# -----------------------------------------------------------------------------
# 03. Vector2D
# -----------------------------------------------------------------------------

class Vector2D:
    pass


# Implement
#
# __add__, __sub__, __mul__, __rmul__, __truediv__,
# __eq__, __abs__, __neg__, __repr__, __iter__ and __matmul__.

a = Vector2D(3, 4)
b = Vector2D(1, 2)

a + b                           # Expected Vector2D(4, 6)
a - b                           # Expected Vector2D(2, 2)

a * 2                           # Expected Vector2D(6, 8)
2 * a                           # Expected Vector2D(6, 8)

abs(a)                          # Expected 5
tuple(a)                        # Expected (3, 4)
a @ b                           # Expected 11


# -----------------------------------------------------------------------------
# 04. Money
# -----------------------------------------------------------------------------

class Money:
    pass


# Store integer cents and a currency code.
# Make instances immutable and hashable.
# Support addition and subtraction of matching currencies.
# Reject incompatible currency operations.
# Implement formatting.

a = Money(1250, "USD")
b = Money(750, "USD")

a + b                           # Expected Money(2000, 'USD')

str(a)                          # Expected '$12.50'

Money(1250, "USD") == a         # Expected True


# -----------------------------------------------------------------------------
# 05. Custom sequence
# -----------------------------------------------------------------------------

class Playlist(Sequence):
    pass


# Store tracks as a tuple.
# Support positive and negative indexing.
# Return Playlist objects for slices.
# Support len(), iteration, reversal and membership.

playlist = Playlist(["A", "B", "C"])

playlist[-1]                    # Expected 'C'

list(playlist[::-1])            # Expected ['C', 'B', 'A']


# -----------------------------------------------------------------------------
# 06. Validated descriptor
# -----------------------------------------------------------------------------

class IntegerRange:
    pass


class Student:
    age = IntegerRange(0, 130)
    score = IntegerRange(0, 100)


# Support independent values per instance.
# Reject Boolean values.
# Raise TypeError for incompatible types.
# Raise ValueError for out-of-range integers.
# Implement __set_name__, __get__, __set__ and __delete__.


# -----------------------------------------------------------------------------
# 07. Observable value
# -----------------------------------------------------------------------------

class Observable:
    pass


# Register callbacks.
# Notify listeners whenever the value changes.
# Include both previous and new values.
# Avoid notification when the value is unchanged.


# -----------------------------------------------------------------------------
# 08. Shape hierarchy
# -----------------------------------------------------------------------------

class Shape(ABC):
    pass


class Circle(Shape):
    pass


class Rectangle(Shape):
    pass


class Triangle(Shape):
    pass


# Require area and perimeter implementations.
# Validate shape dimensions.
# Calculate the total area of mixed shapes polymorphically.


# -----------------------------------------------------------------------------
# 09. Generic stack
# -----------------------------------------------------------------------------

class Stack[T]:
    pass


# Implement push, pop, peek, clear, len and iteration.
# Raise a meaningful exception when popping an empty stack.

stack = Stack[int]()

stack.push(10)
stack.push(20)

stack.peek()                    # Expected 20
stack.pop()                     # Expected 20
len(stack)                      # Expected 1


# -----------------------------------------------------------------------------
# 10. Custom mapping
# -----------------------------------------------------------------------------

class NormalizedMapping(MutableMapping):
    pass


# Normalize string keys using strip() and casefold().
# Reject non-string keys.
# Support the complete MutableMapping interface.

settings = NormalizedMapping()

settings[" Theme "] = "dark"

settings["theme"]               # Expected 'dark'
settings["THEME"]               # Expected 'dark'


# -----------------------------------------------------------------------------
# 11. Plugin registry
# -----------------------------------------------------------------------------

class Plugin:
    pass


# Register subclasses using __init_subclass__.
# Give every subclass a unique registration name.
# Reject duplicate names.
# Construct a registered plugin from a string.


# -----------------------------------------------------------------------------
# 12. Version
# -----------------------------------------------------------------------------

class Version:
    pass


# Parse major.minor.patch strings.
# Implement comparisons using integer components.
# Support equality and hashing.
# Reject malformed versions.

Version("3.10.0") > Version("3.9.0")

# Expected True


# =============================================================================
# D. INDEPENDENT PROJECT — OBJECT-ORIENTED LIBRARY SYSTEM
# =============================================================================

# Rebuild the Part 2 library management system using classes.

# Required domain objects

@dataclass(frozen=True)
class Book:
    identifier: str
    title: str
    author: str


@dataclass(frozen=True)
class Member:
    identifier: str
    name: str


@dataclass
class Loan:
    book: Book
    member: Member


class Library:
    pass


# Required behaviors
#
# 01. Register books and members using unique identifiers.
#
# 02. Store book inventory separately from descriptive book information.
#
# 03. Track current loans.
#
# 04. Represent book availability using computed properties.
#
# 05. Reject invalid book quantities.
#
# 06. Reject borrowing an unavailable book.
#
# 07. Implement FIFO waiting lists.
#
# 08. Promote eligible waiting members automatically.
#
# 09. Prevent duplicate loans of the same title to one member.
#
# 10. Support different borrowing limits for different membership plans.
#
# 11. Implement a borrowing policy protocol.
#
# 12. Provide multiple interchangeable policy implementations.
#
# 13. Make Library iterable over its books.
#
# 14. Support len(library).
#
# 15. Support membership tests using book identifiers.
#
# 16. Provide useful string and developer representations.
#
# 17. Use properties or descriptors for validation.
#
# 18. Keep each member's mutable state independent.
#
# 19. Preserve inventory consistency after failed operations.
#
# 20. Structure the implementation as a reusable package.


# Suggested package layout
#
# library/
#     __init__.py
#     __main__.py
#     books.py
#     members.py
#     loans.py
#     policies.py
#     inventory.py
#     reports.py


# Example usage

library = Library()

book = Book(
    identifier="B001",
    title="Python Programming",
    author="Example Author",
)

member = Member(
    identifier="M001",
    name="Ada",
)

library.add_book(book, copies=3)
library.register_member(member)

library.borrow("M001", "B001")

library.available_copies("B001")       # Expected 2

"B001" in library                      # Expected True

library.return_book("M001", "B001")

library.available_copies("B001")       # Expected 3


# =============================================================================
# E. ADVANCED CHALLENGES
# =============================================================================

# 01. Implement your own simplified property descriptor.
#
# 02. Implement a descriptor that accepts a validation function.
#
# 03. Implement a cached property without functools.cached_property.
#
# 04. Implement a class decorator that registers classes automatically.
#
# 05. Create a metaclass that rejects duplicate method declarations
#     using a custom namespace returned by __prepare__.
#
# 06. Implement an immutable, hashable three-dimensional vector.
#
# 07. Build a custom matrix supporting +, -, @ and scalar multiplication.
#
# 08. Support matrix[row, column] and matrix[row_slice, column_slice].
#
# 09. Implement a generic binary search tree.
#
# 10. Make the tree iterable in sorted order.
#
# 11. Implement an object proxy with explicit special-method forwarding.
#
# 12. Construct a class dynamically from a field specification.
#
# 13. Create a dataclass with validated initialization-only arguments.
#
# 14. Implement an enum-based permission system using Flag.
#
# 15. Implement a callable strategy for each observatory discount policy.
#
# 16. Build an event bus using weak references to suitable listeners.
#
# 17. Implement a custom MutableMapping that records every modification.
#
# 18. Implement a read-only view over a mutable collection.
#
# 19. Build a type-annotated plugin framework using Protocol and Self.
#
# 20. Extend the observatory project with waiting lists, membership
#     policies, event generation and cancellation reports.


# =============================================================================
# PART 4 — MASTERY CHECKLIST
# =============================================================================

# Classes and object behavior
#
# [ ] Classes, instances and object identity
# [ ] Class and instance namespaces
# [ ] Instance methods and automatic binding
# [ ] Constructors and initialization
# [ ] Class methods and static methods
# [ ] Alternative constructors
# [ ] Attribute access and introspection
# [ ] Encapsulation and name mangling
# [ ] Properties and validation
#
# Inheritance and interfaces
#
# [ ] Inheritance and method overriding
# [ ] super() and cooperative initialization
# [ ] Multiple inheritance and C3 method resolution
# [ ] Mixins
# [ ] Composition, aggregation and delegation
# [ ] Dependency injection
# [ ] Duck typing and polymorphism
# [ ] Abstract base classes
# [ ] Structural protocols
#
# Python data model
#
# [ ] Object representation
# [ ] Custom string formatting
# [ ] Equality and ordering
# [ ] Hashability and the equality contract
# [ ] Arithmetic, reflected and in-place operators
# [ ] Numeric conversions
# [ ] Truthiness and length
# [ ] Container and iterator protocols
# [ ] Callable objects
# [ ] __new__ and immutable subclasses
# [ ] Attribute interception
# [ ] Descriptors and lookup precedence
# [ ] Slots, weak references and finalization
# [ ] Copying and object replacement
#
# Advanced object-oriented Python
#
# [ ] Dataclasses and generated methods
# [ ] Enums and flags
# [ ] Class decorators
# [ ] __init_subclass__
# [ ] Dynamic class construction
# [ ] Metaclasses and class creation order
# [ ] Runtime object types
# [ ] Class pattern matching
# [ ] Template strings
#
# Static typing
#
# [ ] Collection annotations and unions
# [ ] Type aliases and NewType
# [ ] Literal, TypedDict and NamedTuple
# [ ] Annotated, Final, Self and Never
# [ ] Type narrowing
# [ ] Generic classes and functions
# [ ] Bounds, constraints and variance
# [ ] ParamSpec and TypeVarTuple
# [ ] Typed decorators and overloads
# [ ] Runtime annotation inspection
#
# Design
#
# [ ] Strategy
# [ ] Factory
# [ ] Adapter
# [ ] Observer
# [ ] Object decorators
# [ ] Repository
# [ ] Independent domain modeling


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
# all           any           bytearray      bytes
# dict          enumerate     frozenset      hash
# list          max           memoryview     min
# range         reversed      set            slice
# sorted        sum           tuple          zip

# PART 3 — 8 built-ins
#
# callable      filter        globals       iter
# locals        map           next          __import__

# PART 4 — 11 built-ins
#
# classmethod   delattr       getattr       hasattr
# issubclass    object        property      setattr
# staticmethod  super         vars

# Total assigned and introduced through Part 4
#
# 64 of 71 built-in functions and constructors.
#
# REMAINING IN PART 5
#
# breakpoint    compile       eval          exec
# open
#
# REMAINING IN PART 6
#
# aiter         anext


# =============================================================================
# END OF PART 4 OF 6
# =============================================================================
#
# NEXT — PART 5
#
# Exceptions, the complete built-in exception hierarchy, exception groups,
# context managers, files, directories, pathlib, os, shutil, encodings,
# serialization, CSV, JSON, regular expressions, mathematics, statistics,
# dates, time zones, Decimal, Fraction, randomness, SQLite, HTTP, APIs,
# environment variables, command-line programs, subprocesses, logging,
# debugging, testing, mocking, defensive programming and application design.
#
# =============================================================================