from abc import ABC, abstractmethod


class Shape(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def area(self):
        """Compute Area"""

    pass

    @abstractmethod
    def perimeter(self):
        """Compute Perimeter"""
        pass

    def describe(self):
        return f"This is a {self.name}"


# It's Wrong
# shape = Shape("شکل")  : error

class Rectangle(Shape):

    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.height = height
        self.width = width

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.height + self.width)


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14 * self.radius


rec = Rectangle(3, 4)
cir = Circle(3)

# _______________________________________________________
print(rec.describe())
print(f"area: {rec.area()}")
print(f"perimeter: {rec.perimeter()}")

print(cir.describe())
print(f"area:{cir.area()}")
print(f"perimeter:{cir.perimeter()}")
