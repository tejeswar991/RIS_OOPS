# Class is the blueprint of Objects
# Instance of Class is Called Object.

# # creating class
# class Student:
#     n= "Teja"
# # # creating Object
# t = Student()
# print(t.n)

# or

# class Student:
#     def __init__(self,name,age):
#         self.name =name
#         self.age = age
#     def __str__(self):
#         return f"I am {self.name},and I am {self.age} Years Old."
# s1 = Student("Teja",21)
# s2 = Student("Harsha",20)
# print(s1)
# print(s2)


class Employee:
    def str_s(self,name,course):
        self.name = name
        self.course =course
        return f" I am {name}, and I teach {course} subject to BE 2nd Year students."
E1 = Employee()
E2 = Employee()

print(E1.str_s("Vishnu","Python"))
print(E2.str_s("Uday","Java"))





# self =any string we can use.




# class Students:
#     def details(self, name, rollno, age):
#         self.name = name
#         self.rollno = rollno
#         self.age = age
#         print(self.name, self.rollno, self.age)


# s1 = Students()
# s2 = Students()
# s3 = Students()   # Object Creation
# s4 = Students()

# s1.details("Teja", 192, 21) # function Call with Assigning values
# s2.details("Sai", 193, 20)
# s3.details("Harsha", 194, 22)
# s4.details("uday",195,23)



class Student:
    def set_details(self, name, rollno):   # self = current object
        self.name = name
        self.rollno = rollno

    def show(self):
        print("Name:", self.name, "Roll No:", self.rollno)


s1 = Student()
s2 = Student()

s1.set_details("Teja", 192)   # self = s1
s2.set_details("Sai", 193)    # self = s2

s1.show()   # Name: Teja Roll No: 192
s2.show()   # Name: Sai Roll No: 193




class Mobile:
    def __init__(self,model,camera):
        self.model = model   # Properties - Atributes
        self.camera = camera
    
    def make_call(self,number):  # methods - Action
        print("calling...{}".format(number))

mobile_obj = Mobile("One plus","64 MP")
print(mobile_obj)


# Instance Method 
class Mobile:
    def __init__(self,model,camera):
        self.model = model   # Properties - Atributes
        self.camera = camera
    
    def make_call(self,number):  # methods - Action
        print("calling...{}".format(number))

mobile_obj = Mobile("One plus","64 MP")
mobile_obj.make_call(9578567865)


# updating Attributes
class Mobile:
    def __init__(self,model,camera):
        self.model = model
        self.camera =camera
    def make_call(self,number):
        print("Calling....{}".format(number))
    def get_model(self):
        print(self.model)
    def update_model(self,model):
        self.model = model
mobile_obj = Mobile("Galaxy S24","64 MP")
mobile_obj.make_call(9582758957)
mobile_obj.get_model()
mobile_obj.update_model("Galaxy M31")
mobile_obj.get_model()



