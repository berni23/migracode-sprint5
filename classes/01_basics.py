"""
Lesson 1: Class Basics
======================
A class is a blueprint for creating objects. Objects bundle data (attributes)
and behavior (methods) together.

Run this file:
    uv run python classes/01_basics.py

Type-check it:
    uv run mypy classes/01_basics.py
"""


class Dog:
    # Class attribute: shared by ALL instances
    species: str = "Canis familiaris"

    def __init__(self, name: str, age: int) -> None:
        """
        Called automatically when a class is instantiated
        """
        # Instance attributes: unique to each instance
        self.name: str = name
        self.age: int = age

    def bark(self) -> str:
        """An instance method"""
        return f"{self.name} says: Woof!"

    def describe(self) -> str:
        return f"{self.name} is {self.age} years old"


# --- Creating instances ---

buddy = Dog("Buddy", 5)
luna = Dog("Luna", 3)


# ---------------------------------------------------------------------------
#TODO
# ---------------------------------------------------------------------------
# 1. Invent a new method"
#
# 2. Add a `tricks` attribute (a list of strings) initialized to an empty
#    list, and a `learn_trick(trick: str)` method that appends to it.
#
# 3. Run `uv run mypy classes/01_basics.py` — fix any type errors if they
#    appear.
