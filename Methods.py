# Methods
# Methods are functions that belong to Objects.

# class Student:
#     def __init__(self, name, marks):   # constructor
#         self.name = name
#         self.marks = marks

#     def get_details(self):             # method
#         return self.name, self.marks

# s1 = Student("Teja", 97)
# print(s1.get_details())   # Output: ('Teja', 97)


# __init__ → constructor, initializes name and marks.

# get_details → a method that belongs to the object, returns stored values.

# s1.get_details() → calls the method for object s1.


# class Student:
#     def __init__(self,name,marks):
#         self.name =name
#         self.marks =marks
#     def get_avg(self):
#         sum = 0
#         for i in self.marks:
#             sum +=i
#             avg =sum/len(self.marks)
#         return f"Hi I am {self.name},my Avg score is :{avg}"
# s1 = Student("teja",[92,87,94])
# print(s1.get_avg())




# Attributes :
# Instance Attributes :
# Attributes whose value can differ for each other instace of class are modeled as instance attributes.Attributes
    # items

# Class Attributes :
# Attributes whose values stay common for all the objects are modeled as Class Attributes.Attributes.Attributes
#     Minimum Cart Bill,
#     flat_discount,


# class cart:
#     flat_dis = 0
#     min_bill = 100
#     def __init__(self):
#         self.items ={}
#     def add_items(self,item_name,quantity):
#         self.items[item_name] = quantity
#     def display_items(self):
#         print(self.items)
# c = cart()
# c.add_items("book",3)
# c.display_items()
