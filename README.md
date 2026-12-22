# Python OOP

Explore object-oriented programming in Python through 16 examples, from creating a product class to modeling payment gateways. Each example uses only the Python standard library.

## Repository structure

Start with **Classes and objects** and follow the folders in learning order, or select any filename to open its source.

- **[classes_and_objects/](./classes_and_objects/)** — Classes and objects
  - [`class_basics.py`](./classes_and_objects/class_basics.py) — Create a product and customize its printed representation with `__str__`.
  - [`class_attributes.py`](./classes_and_objects/class_attributes.py) — Read a shared tax rate through both the class and an instance.
- **[encapsulation/](./encapsulation/)** — Encapsulation
  - [`public.py`](./encapsulation/public.py) — Read and update a public attribute.
  - [`protected.py`](./encapsulation/protected.py) — Use a single underscore to mark an attribute as internal by convention.
  - [`private.py`](./encapsulation/private.py) — Validate deposits before updating a bank account balance.
  - [`name_mangling.py`](./encapsulation/name_mangling.py) — See how Python transforms double-underscore attribute names.
  - [`password_management.py`](./encapsulation/password_management.py) — Combine public methods and internal validation in a toy user account.
- **[inheritance/](./inheritance/)** — Inheritance
  - [`inheritance.py`](./inheritance/inheritance.py) — Extend `Customer` with a `Reseller` subclass and initialize it with `super()`.
- **[polymorphism/](./polymorphism/)** — Polymorphism
  - [`method_overriding_and_duck_typing.py`](./polymorphism/method_overriding_and_duck_typing.py) — Compare method overriding with duck typing across unrelated classes.
  - [`payment_methods.py`](./polymorphism/payment_methods.py) — Compare payment subclasses and see what happens when `process()` is not overridden.
- **[abstraction/](./abstraction/)** — Abstraction
  - [`abstract_shapes.py`](./abstraction/abstract_shapes.py) — Define a common interface for calculating the area and perimeter of shapes.
  - [`payment_gateway.py`](./abstraction/payment_gateway.py) — Use two simulated payment gateways with shared transaction logging.
- **[properties/](./properties/)** — Properties
  - [`property.py`](./properties/property.py) — Read, validate, and delete attributes with `@property`, setters, and deleters.
- **[class_and_static_methods/](./class_and_static_methods/)** — Class and static methods
  - [`class_method.py`](./class_and_static_methods/class_method.py) — Track a population count and build objects with alternative constructors.
  - [`database_configuration.py`](./class_and_static_methods/database_configuration.py) — Load and reset shared database settings using class methods.
  - [`static_method.py`](./class_and_static_methods/static_method.py) — Group string validation, formatting, and math utilities with `@staticmethod`.
- [`.gitignore`](./.gitignore) — Files and directories excluded from Git.
- [`LICENSE`](./LICENSE) — License terms.
- [`README.md`](./README.md) — This guide.

## Run an example

With Python 3 and Git installed, clone the repository and run a script from the project root:

```bash
git clone https://github.com/MohammadR76/python-oop.git
cd python-oop
python3 abstraction/abstract_shapes.py
```

On Windows, use `py` instead of `python3` if needed. No third-party packages are required.

> **Note:** The password, database, and payment examples illustrate OOP concepts only. Use fictional credentials and never commit real secrets.
