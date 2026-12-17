from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, age, weight, height):
        self.name = name
        self.age = age
        self.weight = weight
        self.height = height

    @abstractmethod
    def calculate_bmi(self):
        pass

    @abstractmethod
    def get_bmi_category(self):
        pass

    def print_info(self):
        print("\n---Person Information---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Weight:", self.weight, "kg")
        print("Height:", self.height, "m")
        print("BMI:", round(self.calculate_bmi(), 2))
        print("Category:", self.get_bmi_category())


class Adult(Person):

    def calculate_bmi(self):
        return self.weight / (self.height ** 2)

    def get_bmi_category(self):
        bmi = self.calculate_bmi()

        if bmi < 18.5:
            return "Underweight"
        elif bmi < 24.9:
            return "Normal weight"
        elif bmi < 29.9:
            return "Overweight"
        else:
            return "Obese"


class Child(Person):

    def calculate_bmi(self):
        return (self.weight / (self.height ** 2)) * 1.3

    def get_bmi_category(self):
        bmi = self.calculate_bmi()

        if bmi < 14:
            return "Underweight"
        elif bmi < 18:
            return "Normal weight"
        elif bmi < 24:
            return "Overweight"
        else:
            return "Obese"


name = input("Enter your name")
age = int(input("Enter your age :"))
weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (m): "))

if age >= 18:
    person = Adult(name, age, weight, height)
else:
    person = Child(name, age, weight, height)

person.print_info()
