class Shape:
    def __init__(self, color):
        self.color = color

    def get_color(self):
        return self.color

class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius

    def get_area(self):
        return 3.14 * self.radius ** 2

    def get_perimeter(self):
        return 2 * 3.14 * self.radius

class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)

class Triangle(Shape):
    def __init__(self, color, side1, side2, side3):
        super().__init__(color)
        self.side1 = side1
        self.side2 = side2
        self.side3 = side3

    def get_perimeter(self):
        return self.side1 + self.side2 + self.side3

    def get_area(self):
        s = (self.side1 + self.side2 + self.side3) / 2
        return (s * (s - self.side1) * (s - self.side2) * (s - self.side3)) ** 0.5

class Ellipse(Shape):
    def __init__(self, color, a, b):
        super().__init__(color)
        self.a = a
        self.b = b

    def get_area(self):
        return 3.14 * self.a * self.b

    def get_perimeter(self):
        h = ((self.a - self.b) ** 2) / ((self.a + self.b) ** 2)
        return 3.14 * (self.a + self.b) * (1 + (3 * h) / (10 + (4 - 3 * h) ** 0.5))

class Square(Rectangle):
    def __init__(self, color, side):
        super().__init__(color, side, side)

class Rhombus(Shape):
    def __init__(self, color, side1, side2):
        super().__init__(color)
        self.side1 = side1
        self.side2 = side2

    def get_area(self):
        return self.side1 * self.side2 / 2

    def get_perimeter(self):
        return 4 * self.side1

class Polygon(Shape):
    def __init__(self, color, sides):
        super().__init__(color)
        self.sides = sides

    def get_perimeter(self):
        return sum(self.sides)

def main():
    circle = Circle("red", 5)
    print(circle.get_color())
    print(circle.get_area())
    print(circle.get_perimeter())

    rectangle = Rectangle("blue", 3, 4)
    print(rectangle.get_color())
    print(rectangle.get_area())
    print(rectangle.get_perimeter())

    triangle = Triangle("green", 3, 4, 5)
    print(triangle.get_color())
    print(triangle.get_area())
    print(triangle.get_perimeter())

    ellipse = Ellipse("yellow", 2, 3)
    print(ellipse.get_color())
    print(ellipse.get_area())
    print(ellipse.get_perimeter())

    square = Square("black", 4)
    print(square.get_color())
    print(square.get_area())
    print(square.get_perimeter())

    rhombus = Rhombus("purple", 3, 4)
    print(rhombus.get_color())
    print(rhombus.get_area())
    print(rhombus.get_perimeter())

    polygon = Polygon("orange", [1, 2, 3, 4, 5])
    print(polygon.get_color())
    print(polygon.get_perimeter())

if __name__ == "__main__":
    main()