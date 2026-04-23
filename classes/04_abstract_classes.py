"""
Lesson 4: Abstract Classes and Polymorphism
===========================================
An abstract class defines a contract: it declares methods that subclasses
MUST implement. You cannot instantiate an abstract class directly.

This is where mypy really shines — it catches missing implementations at
type-check time, before you even run the code.

Run:  uv run python classes/04_abstract_classes.py
Check: uv run mypy classes/04_abstract_classes.py
"""

from abc import ABC, abstractmethod


class Shape(ABC):
    """
    Abstract base class. Any subclass MUST implement `area` and `perimeter`.
    If it doesn't, both Python (at runtime) and mypy (at check time) will
    complain.
    """

    @abstractmethod
    def area(self) -> float: ...

    @abstractmethod
    def perimeter(self) -> float: ...

    # Concrete method — subclasses inherit this for free
    def summary(self) -> str:
        return (
            f"{self.__class__.__name__}: "
            f"area={self.area():.2f}, perimeter={self.perimeter():.2f}"
        )


class Circle(Shape):
    PI: float = 3.14159265

    def __init__(self, radius: float) -> None:
        self.radius: float = radius

    def area(self) -> float:
        return self.PI * self.radius**2

    def perimeter(self) -> float:
        return 2 * self.PI * self.radius


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        self.width: float = width
        self.height: float = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


# --- Polymorphism in action ---
# We can treat all shapes the same way, without knowing the concrete type.

def print_shapes(shapes: list[Shape]) -> None:
    for shape in shapes:
        print(shape.summary())


shapes: list[Shape] = [
    Circle(5.0),
    Rectangle(4.0, 6.0),
    Circle(1.0),
]

print_shapes(shapes)

# This would raise TypeError at runtime:
# s = Shape()  # Can't instantiate abstract class Shape


# ---------------------------------------------------------------------------
# EXERCISES
# ---------------------------------------------------------------------------
# 1. Create a `Triangle` class that implements Shape. It should take three
#    side lengths and use Heron's formula for the area.
#
# 2. Create a broken class `BadShape(Shape)` that does NOT implement
#    `perimeter`. Run mypy — what error do you get? Then try to instantiate
#    it — what happens at runtime?
#
# 3. Add an abstract method `__str__` to Shape. Update all subclasses.
