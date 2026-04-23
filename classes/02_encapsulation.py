"""
Lesson 2: Encapsulation and Properties
=======================================
Encapsulation means controlling access to an object's internal state.
Python uses naming conventions and @property to achieve this.

Run:  uv run python classes/02_encapsulation.py
Check: uv run mypy classes/02_encapsulation.py
"""


class BankAccount:
    """
    Convention:
      - _name  → "protected" — meant for internal use, but not enforced.
      - __name → "private" — Python mangles the name to make it harder
                  to access from outside (but it's still not truly private).
    """

    def __init__(self, owner: str, initial_balance: float = 0.0) -> None:
        self.owner: str = owner
        self.__balance: float = initial_balance  # "private" attribute

    # --- @property lets you expose __balance in a controlled way ---

    @property
    def balance(self) -> float:
        """Read the balance without allowing direct writes."""
        return self.__balance

    # --- Controlled mutations ---

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self.__balance:.2f})"


# --- Usage ---

account = BankAccount("Alice", 100.0)
print(account)  # BankAccount(owner='Alice', balance=100.00)
print(account.balance)  # 100.0  (via @property)

account.deposit(50)
print(account.balance)  # 150.0

account.withdraw(30)
print(account.balance)  # 120.0

# This would raise ValueError:
# account.withdraw(1000)

# You CANNOT do this (it creates a NEW attribute, doesn't touch __balance):
# account.__balance = 999999
# print(account.balance)  # still 120.0


# ---------------------------------------------------------------------------
# EXERCISES
# ---------------------------------------------------------------------------
# 1. Add a `transfer(self, other: "BankAccount", amount: float) -> None`
#    method that withdraws from self and deposits into other.
#
# 2. Add a @property called `is_overdrawn` that returns True if balance < 0.
#    (You'll need to allow negative balances first — add an `overdraft_limit`.)
#
# 3. Try accessing `account.__balance` directly. Then try
#    `account._BankAccount__balance`. What happens? Why?
