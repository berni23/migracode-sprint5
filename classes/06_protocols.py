"""
Lesson 6: Protocols (Structural Typing)
========================================
Protocols define "what an object can do" without requiring inheritance.
If an object has the right methods, it satisfies the protocol — this is
called structural typing (or "duck typing with type safety").

This is a more advanced topic, but very powerful with mypy.

Run:  uv run python classes/06_protocols.py
Check: uv run mypy classes/06_protocols.py
"""

from typing import Protocol


# --- Define a Protocol ---

class Printable(Protocol):
    """Any class with a `to_string() -> str` method satisfies this protocol."""

    def to_string(self) -> str: ...


# --- Classes that happen to match the protocol (no inheritance needed!) ---

class Invoice:
    def __init__(self, number: int, total: float) -> None:
        self.number = number
        self.total = total

    def to_string(self) -> str:
        return f"Invoice #{self.number}: ${self.total:.2f}"


class LogEntry:
    def __init__(self, level: str, message: str) -> None:
        self.level = level
        self.message = message

    def to_string(self) -> str:
        return f"[{self.level}] {self.message}"


# --- A function that accepts anything Printable ---

def print_all(items: list[Printable]) -> None:
    """
    This works with ANY object that has `to_string() -> str`.
    Neither Invoice nor LogEntry inherits from Printable — they just
    happen to have the right method signature. mypy verifies this.
    """
    for item in items:
        print(item.to_string())


# These satisfy the Printable protocol structurally
items: list[Printable] = [
    Invoice(1001, 250.00),
    LogEntry("ERROR", "Connection timeout"),
    Invoice(1002, 89.99),
    LogEntry("INFO", "Retry succeeded"),
]

print_all(items)


# --- This class does NOT satisfy the protocol ---

class Broken:
    def display(self) -> str:  # wrong method name!
        return "I don't have to_string"


# Uncomment the next line and run mypy to see the error:
# bad: Printable = Broken()


# ---------------------------------------------------------------------------
# EXERCISES
# ---------------------------------------------------------------------------
# 1. Create a `Measurable` Protocol with an `area() -> float` method.
#    Write a function `total_area(items: list[Measurable]) -> float`.
#    Reuse Circle and Rectangle from lesson 04 — do they satisfy it?
#
# 2. Create a `Serializable` Protocol with `to_dict() -> dict[str, object]`.
#    Make Invoice satisfy it. Write a function that serializes a list of
#    Serializable objects.
#
# 3. What's the difference between using a Protocol vs an ABC?
#    When would you choose one over the other?
