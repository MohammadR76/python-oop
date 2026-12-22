class Person:
    def __init__(self, name):
        self.name = name


person = Person("Ali")
print(person.name)
person.name = "Reza"
print(person.name)
