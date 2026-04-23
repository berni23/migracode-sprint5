"""
Lesson 5: Dataclasses and Special Methods
==========================================
Dataclasses reduce boilerplate for classes that are mainly containers of data.
They auto-generate __init__, __repr__, __eq__, and more.

Run:  uv run python classes/05_dataclasses.py
Check: uv run mypy classes/05_dataclasses.py
"""

from dataclasses import dataclass, field


# --- The manual way (lots of boilerplate) ---

class PointManual:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"PointManual(x={self.x}, y={self.y})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PointManual):
            return NotImplemented
        return self.x == other.x and self.y == other.y


# --- The dataclass way (same result, less code) ---

@dataclass
class Point:
    x: float
    y: float

    def distance_to(self, other: "Point") -> float:
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5


p1 = Point(1.0, 2.0)
p2 = Point(4.0, 6.0)
print(p1)  # Point(x=1.0, y=2.0)  — auto __repr__
print(p1 == Point(1.0, 2.0))  # True — auto __eq__
print(p1.distance_to(p2))  # 5.0


# --- Frozen dataclass (immutable) ---

@dataclass(frozen=True)
class Color:
    red: int
    green: int
    blue: int

    def hex_code(self) -> str:
        return f"#{self.red:02x}{self.green:02x}{self.blue:02x}"


sky_blue = Color(135, 206, 235)
print(sky_blue.hex_code())  # #87ceeb

# This would raise FrozenInstanceError:
# sky_blue.red = 0


# --- Default values and field() ---

@dataclass
class Student:
    name: str
    grade: int
    subjects: list[str] = field(default_factory=list)  # mutable default!

    def enroll(self, subject: str) -> None:
        if subject not in self.subjects:
            self.subjects.append(subject)

    def summary(self) -> str:
        subs = ", ".join(self.subjects) if self.subjects else "none yet"
        return f"{self.name} (grade {self.grade}): {subs}"


s1 = Student("Carlos", 10)
s1.enroll("Math")
s1.enroll("Physics")

s2 = Student("Diana", 11, ["Biology"])
s2.enroll("Chemistry")

print(s1.summary())  # Carlos (grade 10): Math, Physics
print(s2.summary())  # Diana (grade 11): Biology, Chemistry

# IMPORTANT: each student has their OWN list (thanks to default_factory)
print(s1.subjects is s2.subjects)  # False


# ---------------------------------------------------------------------------
# EXERCISES
# ---------------------------------------------------------------------------
# 1. Create a `@dataclass(order=True)` called `Temperature` with a single
#    field `celsius: float`. The `order=True` will auto-generate <, >, etc.
#    Create a list of temperatures and sort them.
#
# 2. Add a `__post_init__` method to Student that raises ValueError if
#    grade is not between 1 and 12.
#
# 3. Why does `subjects` use `field(default_factory=list)` instead of
#    `subjects: list[str] = []`? Try the latter and see what happens.
