# Overriding Method

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Voice"


class Dog(Animal):
    def speak(self):  # Override
        return f"{self.name}: Vagh Vagh "


class Cat(Animal):
    def speak(self):
        return f"{self.name}: Mio Mio"


# Polymorphism
animals = [
    Dog("TOOLE"),
    Cat("PISHI")
]

for animal in animals:
    print(animal.speak())


# ________________________________________________________________
# Duck Typing

class Duck:
    def swim(self):
        return "Duck is Swimming"

    def fly(self):
        return "Duck is Flying"


class Penguin:
    def swim(self):
        return "Penguin is Swimming"

    def fly(self):
        return "Penguin can't fly"


class Airplane:
    def fly(self):
        return "Airplane is flying"


def let_it_swim(creature):
    try:
        print(creature.swim())
    except AttributeError:
        print(f"{creature.__class__.__name__} Can't Swim")


def let_it_fly(thing):
    print(thing.fly())


duck = Duck()
penguin = Penguin()
plane = Airplane()

let_it_swim(duck)
let_it_swim(penguin)
let_it_swim(plane)

let_it_fly(duck)
let_it_fly(penguin)
let_it_fly(plane)
