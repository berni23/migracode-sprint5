"""
Lesson 3: Inheritance
=====================
Inheritance lets a class (child) reuse and extend the behavior of another
class (parent). The child inherits all attributes and methods, and can
override or add new ones.

Run:  uv run python classes/03_inheritance.py
Check: uv run mypy classes/03_inheritance.py
"""


class Vehicle:
    """Base class for all vehicles."""

    def __init__(self, brand: str, year: int, fuel_type: str = "gasoline") -> None:
        self.brand: str = brand
        self.year: int = year
        self.fuel_type: str = fuel_type

    def start(self) -> str:
        return f"{self.brand} engine started"

    def describe(self) -> str:
        return f"{self.year} {self.brand} ({self.fuel_type})"


class Car(Vehicle):
    """Car extends Vehicle with a number of doors."""

    def __init__(
        self, brand: str, year: int, doors: int = 4, fuel_type: str = "gasoline"
    ) -> None:
        # super() calls the parent's __init__
        super().__init__(brand, year, fuel_type)
        self.doors: int = doors

    # Override the parent method
    def describe(self) -> str:
        base = super().describe()  # reuse the parent's version
        return f"{base}, {self.doors} doors"


class ElectricCar(Car):
    """ElectricCar extends Car — multi-level inheritance."""

    def __init__(
        self, brand: str, year: int, battery_kwh: float, doors: int = 4
    ) -> None:
        super().__init__(brand, year, doors, fuel_type="electric")
        self.battery_kwh: float = battery_kwh

    def describe(self) -> str:
        base = super().describe()
        return f"{base}, {self.battery_kwh} kWh battery"

    def start(self) -> str:
        return f"{self.brand} silently powers on"


# --- Usage ---

car = Car("Toyota", 2020, doors=4)
print(car.describe())  # 2020 Toyota (gasoline), 4 doors
print(car.start())  # Toyota engine started

tesla = ElectricCar("Tesla", 2024, battery_kwh=75.0)
print(tesla.describe())  # 2024 Tesla (electric), 4 doors, 75.0 kWh battery
print(tesla.start())  # Tesla silently powers on

# isinstance checks the full chain
print(isinstance(tesla, ElectricCar))  # True
print(isinstance(tesla, Car))  # True
print(isinstance(tesla, Vehicle))  # True

# Method Resolution Order — the lookup path Python follows
print(ElectricCar.__mro__)


# ---------------------------------------------------------------------------
# EXERCISES
# ---------------------------------------------------------------------------
# 1. Create a `Motorcycle(Vehicle)` class with an attribute `engine_cc: int`.
#    Override `describe` to include the engine size.
#
# 2. Create a `Truck(Vehicle)` class with a `payload_kg: float` attribute
#    and a `can_carry(weight: float) -> bool` method.
#
# 3. What happens if you remove the `start` method from ElectricCar?
#    Which `start` gets called? Trace it through the MRO.
