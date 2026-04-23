# Migracode Sprint 5 — Python Classes

Learn how to use classes in Python through progressive, hands-on lessons.

## Setup

Make sure you have [uv](https://docs.astral.sh/uv/) installed, then:

```bash
uv sync
```

This creates the virtual environment and installs dependencies (mypy).

## Usage

Run a lesson:

```bash
uv run python classes/01_basics.py
```

Type-check your code:

```bash
uv run mypy classes/
```

## Lessons

1. `01_basics.py` — Classes, instances, attributes and methods
2. `02_encapsulation.py` — Private attributes and `@property`
3. `03_inheritance.py` — Inheritance, `super()` and MRO
4. `04_abstract_classes.py` — Abstract classes and polymorphism
5. `05_dataclasses.py` — Dataclasses and special methods
6. `06_protocols.py` — Protocols and structural typing
7. `07_generics.py` — Generic types and type parameters
8. `08_typing_exercise.py` — Exercise: add type annotations to untyped code