'''
Wraping data/variables and methods into a single unit is called encapsulation.

'''
# Accceess Specifiers:
# public : can be accessed from anywhere
# private : can be accessed within the class Only
# protected :can be accessed within the class and its subclasses


# Accessing Protected 
class Demo:
    def __init__(self,a,b):
        self.__a = a # private variable
        self._b = b # protected variable
class Test(Demo):
    def display(self):
        print(self._b)
d = Test(10,20)
d.display()

# Accessing Private : private variables are accessible only with in the class
class Demo:
    def __init__(self,a):
        self.__pri = a # private
        print(self.__pri)
d = Demo(20)


