from abc import ABC, abstractmethod
import math

#инкапсуляция
class Person:
    def __init__(self):
        self._age = 0               #приватный (защищённый) атрибут

    def set_age(self, age):
        if age < 0:                 #проверка: возраст не может быть отрицательным
            print("Ошибка: возраст не может быть отрицательным!")
        else:
            self._age = age

    def get_age(self):
        return self._age


# ===== 2. Наследование =====

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal"


class Dog(Animal):
    def speak(self):                #переопределяем метод родителя
        return "Woof"


class Cat(Animal):
    def speak(self):
        return "Meow"


#полиморфизм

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


#Абстракция

class Shape(ABC):
    @abstractmethod
    def area(self):                 #метод без реализации - обязателен у наследников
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
        return round(math.pi * self.radius ** 2, 2)


#Проверка

print("1.Инкапсуляция")
p = Person()
p.set_age(25)
print(p.get_age())          #25
p.set_age(-5)               #предупреждение
print(p.get_age())          #25 — возраст не изменился

print("\n2.Наследование")
dog = Dog("Buddy")
cat = Cat("Kitty")
print(dog.name, dog.speak())    #buddy Woof
print(cat.name, cat.speak())    #kitty Meow

print("\n3.Полиморфизм")
car = Car()
bike = Bicycle()
print(move(car))            #car is driving
print(move(bike))           #bicycle is pedaling

print("\n4.Абстракция")
rect = Rectangle(10, 5)
circle = Circle(7)
print(rect.area())          #50
print(circle.area())        #153.94
