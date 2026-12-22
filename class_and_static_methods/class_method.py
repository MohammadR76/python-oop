from datetime import datetime


class Person:
    population = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.population += 1

    # ClassMethod - Access to Class
    @classmethod
    def get_population(cls):
        return f"Population: {cls.population} persons"

    @classmethod
    def set_default_population(cls, count):
        cls.population = count

    @classmethod
    def from_birth_year(cls, name, birth_year):
        current_year = datetime.now().year
        age = current_year - birth_year
        return cls(name, age)

    @classmethod
    def from_string(cls, person_str):
        """String format: Sara,11"""
        name, age = person_str.split(",")
        return cls(name, age)

    def __str__(self):
        return f"{self.name} ({self.age} years old)"


# Persons
person1 = Person("ali", 23)
person2 = Person.from_birth_year("reza", 1375)
person3 = Person.from_string("Sara,11")
print(Person.population)


Person.set_default_population(100)
print(Person.population)
