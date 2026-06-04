# INHERITANCE -> Parent Class
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def work(self):
        print(f"{self.name} is working")

    def take_break(self):
        print(f"{self.name} is taking a break")


# Child Class: Teacher
class Teacher(Employee):
    def teach(self):
        print(f"{self.name} is teaching")


# Child Class: Programmer
class Programmer(Employee):
    def code(self):
        print(f"{self.name} is coding")


# Child Class: Doctor
class Doctor(Employee):
    def treat_patient(self):
        print(f"{self.name} is treating a patient")


#  Objects
teacher = Teacher("Ali", 500)
programmer = Programmer("Sara", 1000)
doctor = Doctor("Ahmad", 1500)
teacher.work()
teacher.teach()
programmer.work()
programmer.code()
teacher.take_break()
programmer.take_break()
print(teacher.name)
print(programmer.salary)

doctor.work()
doctor.treat_patient()
doctor.take_break()
print(f"{doctor.name}'s salary is {doctor.salary}")
