# OOP = bundling DATA (attributes) + BEHAVIOR (methods) into one unit.
# class    → the blueprint
# object   → one thing built from the blueprint (an "instance")
# self     → the instance itself, passed automatically as the 1st arg
#
# JS:      class Dog { constructor(name){ this.name = name } }
# Python:  class Dog:      def __init__(self, name): self.name = name
# Same idea. Python just makes `this` an explicit parameter called `self`.


# ---------------------------------------------------------------
# 1. CLASS + __init__ + self
# ---------------------------------------------------------------
class Dog:
    def __init__(self, name, age):   # __init__ = constructor, runs on Dog(...)
        self.name = name             # instance attribute
        self.age = age

    def bark(self):                  # instance method — self is automatic
        return f"{self.name} says woof!"

d = Dog("Bruno", 3)
print(d.bark())
# print(d.name)          # attributes are read with a dot
# d.name = "Rex"         # ...and freely reassigned (no `private` keyword)
# print(d.name)
# print(type(d))         # <class '__main__.Dog'>
# print(isinstance(d, Dog))   # True

# NOTE: you write bark(self) but call d.bark() with NO args.
# Python passes the instance for you. Forgetting `self` in the def is
# the #1 beginner error → TypeError: bark() takes 0 positional arguments


# ---------------------------------------------------------------
# 2. INSTANCE vs CLASS attributes
# ---------------------------------------------------------------
class Counter:
    species = "counter"    # CLASS attr — shared by every instance
    count = 0

    def __init__(self, label):
        self.label = label          # INSTANCE attr — unique per object
        Counter.count += 1          # mutate the shared one

c1 = Counter("a")
c2 = Counter("b")
# print(c1.label, c2.label)   # a b        — separate
# print(Counter.count)        # 2          — shared
# print(c1.species)           # instances can READ class attrs

# ⚠️ GOTCHA — mutable class attribute is shared by ALL instances:
class BadCart:
    items = []                      # ❌ one list for everyone
    def add(self, x): self.items.append(x)

class GoodCart:
    def __init__(self): self.items = []   # ✅ fresh list per object
    def add(self, x): self.items.append(x)

# a, b = BadCart(), BadCart()
# a.add("apple")
# print(b.items)     # ['apple']  ← b never added anything!


# ---------------------------------------------------------------
# 3. THREE KINDS OF METHODS
# ---------------------------------------------------------------
class Pizza:
    def __init__(self, size, toppings):
        self.size = size
        self.toppings = toppings

    def describe(self):                    # instance method → needs the object
        return f"{self.size} pizza with {', '.join(self.toppings)}"

    @classmethod
    def margherita(cls, size):             # gets the CLASS → alternate constructor
        return cls(size, ["cheese", "basil"])

    @staticmethod
    def is_valid_size(size):               # gets nothing → just a namespaced helper
        return size in ("small", "medium", "large")

# p = Pizza.margherita("large")     # factory — no need to remember the toppings
# print(p.describe())
# print(Pizza.is_valid_size("huge"))   # False — called on the class, no instance


# ---------------------------------------------------------------
# 4. __str__ vs __repr__   (dunder = "double underscore" methods)
# ---------------------------------------------------------------
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __str__(self):                     # for humans → print()
        return f"({self.x}, {self.y})"

    def __repr__(self):                    # for developers → REPL, debugger, lists
        return f"Point(x={self.x}, y={self.y})"

    def __eq__(self, other):               # makes == compare VALUES not identity
        return (self.x, self.y) == (other.x, other.y)

    def __len__(self):                     # makes len() work
        return 2

pt = Point(1, 2)
# print(pt)              # (1, 2)               ← __str__
# print([pt])            # [Point(x=1, y=2)]    ← __repr__ (containers use repr!)
# print(Point(1,2) == Point(1,2))   # True — without __eq__ this is False
# print(len(pt))

# Without __repr__ you'd see <__main__.Point object at 0x104f2b1d0> — useless
# when debugging. Define __repr__ on every class you write. It's free value.


# ---------------------------------------------------------------
# 5. @property — getters/setters WITHOUT changing the caller's syntax
# ---------------------------------------------------------------
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius            # _ prefix = "internal, don't touch"

    @property
    def celsius(self):                     # read: t.celsius   (no parens!)
        return self._celsius

    @celsius.setter
    def celsius(self, value):              # write: t.celsius = 25
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):                  # computed, read-only
        return self._celsius * 9/5 + 32

t = Temperature(25)
# print(t.celsius)        # 25    — looks like an attribute, runs a method
# print(t.fahrenheit)     # 77.0  — derived on the fly, always in sync
# t.celsius = 30
# print(t.fahrenheit)     # 86.0
# t.celsius = -300        # ValueError ✅ validation without the caller knowing

# This is why Python code has no getName()/setName() everywhere: start with a
# plain attribute, and if you later need validation, swap in @property.
# Callers never change. (JS get/set do the same job.)


# ---------------------------------------------------------------
# 6. INHERITANCE + super()
# ---------------------------------------------------------------
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def intro(self):
        return f"I am {self.name} and I say {self.speak()}"

class Cat(Animal):                         # Cat inherits from Animal
    def __init__(self, name, indoor=True):
        super().__init__(name)             # run the parent constructor FIRST
        self.indoor = indoor

    def speak(self):                       # OVERRIDE the parent's version
        return "meow"

class Cow(Animal):
    def speak(self):
        return "moo"

# c = Cat("Whiskers")
# print(c.intro())        # Animal.intro() calls Cat.speak() → "meow"
# print(isinstance(c, Animal))   # True — a Cat IS an Animal
# print(Cat.__mro__)      # method resolution order: where Python looks, in order

# POLYMORPHISM — same call, different behavior, no if/else:
# for a in [Cat("Tom"), Cow("Lulu"), Animal("Blob")]:
#     print(a.speak())


# ---------------------------------------------------------------
# 7. "PRIVATE" — convention, not enforcement
# ---------------------------------------------------------------
class Account:
    def __init__(self, balance):
        self.balance = balance      # public
        self._pin = "1234"          # _  → "internal, please don't"  (honour system)
        self.__secret = "xyz"       # __ → name-mangled to _Account__secret

a = Account(100)
# print(a._pin)            # works! Python only ASKS you not to
# print(a.__secret)        # AttributeError
# print(a._Account__secret)  # ...but still reachable. Nothing is truly private.

# Python has no `private` keyword. One underscore = a note to the reader.
# Two underscores = avoid accidental name clashes in subclasses (rarely needed).


# ---------------------------------------------------------------
# 8. @dataclass — the shortcut you'll actually use
# ---------------------------------------------------------------
from dataclasses import dataclass, field

@dataclass
class Book:
    title: str
    author: str
    year: int = 2024
    tags: list = field(default_factory=list)   # ✅ mutable default, per-instance

# Free: __init__, __repr__, __eq__ — all generated from the annotations.
# b = Book("Dune", "Herbert", 1965)
# print(b)                          # Book(title='Dune', ...)  ← repr for free
# print(b == Book("Dune", "Herbert", 1965))   # True           ← eq for free

# Writing that by hand is ~15 lines. Use @dataclass for anything that's
# mostly data. (Closest JS cousin: a plain object literal, but typed.)


# ---------------------------------------------------------------
# 9. DUCK TYPING — "if it walks like a duck..."
# ---------------------------------------------------------------
class Duck:   
    def speak(self): return "quack"

class Robot:                                # NOT related to Duck at all
    def speak(self): return "beep"

def make_it_speak(thing):
    return thing.speak()                    # no interface, no inheritance needed

# print(make_it_speak(Duck()), make_it_speak(Robot()))

# Python cares that the METHOD exists, not what class you inherited from.
# Same as JS duck typing — you rarely need deep inheritance trees here.
