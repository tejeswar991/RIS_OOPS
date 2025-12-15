# Four pillers of Object Oriented Programming
# 1.Abstraction :
# Hiding the implementation details of a class and Only showing the essential features to user.
# class Car:
#     def __init__(self):
#         self.acc =False
#         self.brk =False
#         self.clutch =False

#     def start(self):
#         self.clutch =True
#         self.acc =True
#         print("Car is Started..!")
# c =Car()
# c.start()
class Account:
    def __init__(self,bal,acc):
        self.balance =bal
        self.account_no=acc
    # debit method
    def debit(self, amount):
        self.balance -=amount
        print("RS", amount, "Was Debited.")
        print("Total Balance : ", self.get_balance())
    # credit method
    def credit(self, amount):
        self.balance +=amount
        print("RS", amount, "Was Credited.")
        print("Total Balance : ", self.get_balance())

    def get_balance(self):
        return self.balance
     
acc1 =Account(10000,12345)
acc1.debit(1000)
acc1.credit(500)


# 2.Encapsulation :
# Wrapping data and functions into One unit(Object)

# 3.Polimorphism
# 4.Inheritence