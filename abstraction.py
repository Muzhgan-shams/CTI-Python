from abc import ABC, abstractmethod
import math

# Abstract base class


class Shape(ABC):
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

    @abstractmethod
    def area(self):
        pass

# Rectangle subclass


class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

# Circle subclass


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

# Triangle subclass


class Triangle(Shape):
    def __init__(self, base, height):
        super().__init__("Triangle")
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# Example usage
shapes = [
    Rectangle(5, 10),
    Circle(3),
    Triangle(6, 4)
]

for shape in shapes:
    print(f"Area of {shape.get_name()}: {shape.area():.2f}")
