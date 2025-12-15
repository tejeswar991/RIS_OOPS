# Default Constructor
class Example:
    def __init__(self):   # no parameters
        pass

# Parameterized Constructor
class Student:
    def __init__(self, name):   # parameterized constructor
        self.name = name

    def __s__(self):   # special method (NOT a constructor)
        return self.name

s1 = Student("Teja")
print(s1)   # Teja


# Class Atributes & Instances
class Employee:
    collage ="Saveetha University"
    def __init__(self,emp_id,name):
        self.emp_id =emp_id
        self.name =name

e1 = Employee(192111202,"Yaswanth")
e2 = Employee(192111204,"Lokesh")
print(e1.name,e1.emp_id,e1.collage)
print(e2.name,e2.emp_id,e2.collage)


# Precedence
class Student:
    college = "Saveetha University"
    name = "Anonymous"
    age =23
    def __init__(self, name):   # parameterized constructor
        self.name = name # obj attribute > class Attribute
s1 = Student("Teja")

print(s1.name,s1.college,s1.age)
