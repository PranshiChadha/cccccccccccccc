# 1) Import ABC tools
from abc import ABC, abstractmethod

# 2) Create abstract base class
class Animal(ABC):
    
    @abstractmethod
    def move(self):
        pass

# 3) Create child classes
class Dog(Animal):
    def move(self):
        print("Dog runs on four legs")

class Bird(Animal):
    def move(self):
        print("Bird flies in the sky")

class Fish(Animal):
    def move(self):
        print("Fish swims in water")

# 4) Create objects and call move()
dog = Dog()
bird = Bird()
fish = Fish()

dog.move()
bird.move()
fish.move()