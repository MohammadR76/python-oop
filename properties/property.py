class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age

    # Get : Read
    @property
    def name(self):
        return self._name

    @property
    def age(self):
        return self._age

    @property
    def is_adult(self):
        if self.age > 18:
            return "is adult"
        else:
            return "not adult"

    # Set : Write
    @name.setter
    def name(self, value):
        if len(value) < 2:
            raise ValueError("at least 2 Character")
        self._name = value

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age must be Positive (age > 0)")
        self._age = value

    # Delete
    @name.deleter
    def name(self):
        print("name is deleted")
        del self._name

    @age.deleter
    def age(self):
        print("age is deleted")
        del self._age


person = Person("A", 25)

# Read
print(person.age)
print(person.name)

# Write
person.name = "Ali"
person.age = 12

# Read
print(person.age)
print(person.name)
print(person.is_adult)

del person.name
del person.age
