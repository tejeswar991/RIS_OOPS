# Methods that don't use the Parameter(Work at the class Level)
# 🔹 What is a Static Method?
# A static method is a method inside a class that:
# Does not use self (object data).
# Does not use cls (class data).
# Works just like a normal function, but is placed inside a class for organization.

# 👉 It is created using @staticmethod decorator.
class Student:
    college_name = "Saveetha University"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    @staticmethod
    def college_info():
        print("This is Saveetha University, ranked among the top colleges.")

# Using class name (no object needed)
Student.college_info()

# Using object (still works, but not required)
s1 = Student("Teja", 90)
s1.college_info()
