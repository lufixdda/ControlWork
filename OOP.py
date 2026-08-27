from abc import ABC, abstractmethod


class Person:
    def __init__(self, age):
        self.__age = 50

    @classmethod
    def get_age(cls):
        return cls.__age

    @classmethod
    def set_age(cls, new_age):
        if new_age <= 0:
            raise ValueError
        cls.__age = new_age

try:
    p1 = Person(50)
    p1.set_age(25)
    print(p1.get_age())   # Вывод: 25*
    p1.set_age(-5)   # Должна быть ошибка или предупреждение*
except:
    pass


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal"


class Dog(Animal):
    def speak(self):
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"


try:
    dog = Dog("Buddy")
    cat = Cat("Kitty")
    print(dog.name, dog.speak())  # Вывод: Buddy Woof
    print(cat.name, cat.speak())   # Вывод: Kitty Meow
except:
    pass


class Vehicle:
    def move(self):
        return "Vehicle is moving"


class Car(Vehicle):
    def move(self):
        return "Car is driving"


class Bicycle(Vehicle):
    def move(self):
        return "Bicycle is pedaling"


def move(vehicle):
    return vehicle.move()

try:
    car= Car()
    bike = Bicycle()
    print(move(car)) # Вывод: Car is driving*
    print(move(bike))  # Вывод: Bicycle is pedaling

except:
    pass




class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius**2

try:
    rect = Rectangle(10, 5)
    circle = Circle(7)
    print(rect.area())  # Вывод: 55*
    print(circle.area())  # Вывод: ~150*
except:
    pass