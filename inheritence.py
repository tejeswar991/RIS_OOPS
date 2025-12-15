# let one class acquires the all properties and behaviours((methods and atributes) from another class

# Basic Syntax
class Animal:
    def eat(self):
        print("I can Eat..")
class Dog(Animal):
    def sound(self):
        print("I can bark")

dog1 =Dog()
dog1.eat()
dog1.sound()

'''
Single Inheritance :
Multilevel Inheritence :
Multiple Inheritence :
Heirarchical Inheritence :

'''

# # Single Inheritence
class Parent:
    def output(self):
        print("I am parent")
class Child(Parent):
    def display(self):
        print("I am Child")
c = Child()
c.output()
c.display()


# # MultiLevel Inheritence :
class GrandFather:
    def gf(self):
        print("I am Grandfather")
class Father(GrandFather):
    def f(self):
        print("I am Father")
class Son(Father):
    def s(self):
        print("I am Son")
c = Son()
c.gf()
c.f()
c.s()

# # Multiple Inheritence :
class Father:
    def f(self):
        print("I am Father")
class Mother:
    def m(self):
        print("I am Mother")
class Son(Father,Mother):
    def s(self):
        print("I am Son")
c = Son()
c.f()
c.m()
c.s()

# Heirarchiacal Inheritence :
class Parent:
    def p(self):
        print("I am Parent")
class Child1(Parent):
    def c1(self):
        print("I am Child1")
class Child2(Parent):
    def c2(self):
        print("I am Child2")
s = Child1()
d = Child2()
s.p()
s.c1()
d.p()
d.c2()



