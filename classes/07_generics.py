"""
Lesson 7: Generic Types
=======================
Generics let you write classes and functions that work with any type,
while keeping full type safety. You define a placeholder type (T) that
gets filled in when the class or function is used.

Run:  uv run python classes/07_generics.py
Check: uv run mypy classes/07_generics.py
"""

from typing import TypeVar, Generic

T = TypeVar("T")


# --- A generic class ---

class Box(Generic[T]):
    """A container that holds one item of any type."""

    def __init__(self, item: T) -> None:
        self.item = item

    def get(self) -> T:
        return self.item

    def replace(self, new_item: T) -> T:
        """Swap the item and return the old one."""
        old = self.item
        self.item = new_item
        return old

    def __repr__(self) -> str:
        return f"Box({self.item!r})"


# mypy infers the type parameter from the argument
int_box = Box(42)  # Box[int]
str_box = Box("hello")  # Box[str]

print(int_box.get() + 1)  # 43 — mypy knows this is an int
print(str_box.get().upper())  # HELLO — mypy knows this is a str

old = int_box.replace(99)
print(f"Replaced {old} with {int_box.get()}")  # Replaced 42 with 99

# This would fail mypy (uncomment to check):
# int_box.replace("not a number")  # error: str is not int


# --- A generic function ---

def first_item(items: list[T]) -> T:
    """Return the first element — works with any list type."""
    if not items:
        raise ValueError("Empty list")
    return items[0]


print(first_item([10, 20, 30]))  # 10 — returns int
print(first_item(["a", "b"]))  # a — returns str


# --- Multiple type parameters ---

K = TypeVar("K")
V = TypeVar("V")


class Pair(Generic[K, V]):
    """A typed pair of two values, potentially of different types."""

    def __init__(self, key: K, value: V) -> None:
        self.key = key
        self.value = value

    def swap(self) -> "Pair[V, K]":
        return Pair(self.value, self.key)

    def __repr__(self) -> str:
        return f"Pair({self.key!r}, {self.value!r})"


entry = Pair("age", 25)  # Pair[str, int]
print(entry)  # Pair('age', 25)

swapped = entry.swap()  # Pair[int, str]
print(swapped)  # Pair(25, 'age')


# --- Bounded generics (restrict T to certain types) ---

from typing import SupportsFloat

N = TypeVar("N", bound=SupportsFloat)


def double(value: N) -> float:
    """Only accepts types that support conversion to float."""
    return float(value) * 2


print(double(5))  # 10.0
print(double(3.14))  # 6.28

# This would fail mypy (uncomment to check):
# double("nope")  # error: str doesn't support SupportsFloat


# ---------------------------------------------------------------------------
# EXERCISES
# ---------------------------------------------------------------------------
# 1. Create a generic `Stack(Generic[T])` class with `push(item: T)`,
#    `pop() -> T`, and `is_empty() -> bool` methods.
#
# 2. Create a generic function `last_item(items: list[T]) -> T` that
#    returns the last element.
#
# 3. Try creating a `Box[int]` and calling `box.replace("string")`.
#    Run mypy — what error do you get? Why is this useful?
