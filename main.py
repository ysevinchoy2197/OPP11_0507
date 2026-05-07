# 11
class Animal:
    def __init__(self, name, age):
        self.name = name
        self._age = age

    def eat(self):
        print("Eating...")

    def sleep(self):
        print("Sleeping...")


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self._breed = breed

    def bark(self):
        print("Woof")

    def info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self._age}")
        print(f"Breed: {self._breed}")
        self.eat()
        self.bark()


dog = Dog("Rex", 5, "Ovchi")
dog.info()

