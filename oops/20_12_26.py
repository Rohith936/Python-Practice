#Aggregation -> Aggregation and composition both are HAS-A relationships, but their objects lifetimes are different
#ex -> a college has a students
#even if the college closes, students can still exist
'''
class Student:
    def __init__(self,name):
        self.name=name
class College:
    def __init__(self,student):
        self.student=student
s=Student('Rohith')
c=College(s)

print(c.student.name)

class Room:
    def __init__(self,name):
        self.name=name
class House:
    def __init__(self):
        self.room=Room('Bedroom')
h=House()
print(h.room.name)
'''
#Delegation -> delegation means one object gives a task to onother object instead of performing that task itself
#inner classes -> an inner class means a class defined inside another class
'''
class Bank:
    class Branch:
        def display(self):
            print('Bank branch')
obj=Bank().Branch()
obj.display()
'''
#class attributes -> a variable directly inside the class, outside methos
#instance attributes -> A variable belonging to an individual object, usually created using self inside __init__().
'''
class Act:
    history=[]
a=Act()
b=Act()
a.history.append('Deposit')
print(b.history)
'''
#this happens becz history belongs to the class, it is not for individual object

#classmethod and staticmethod
'''
class BankAccount:
    def __init__(self,balance=0):
        self.balance=balance
    def deposit(self,amt):
        self.balance+=amt
    def withdraw(self,amt):
        if amt>self.balance:
            raise ValueError('insufficiant funds')
        self.balance-=amt
acc=BankAccount(100); acc.deposit(50); acc.withdraw(30)
print(acc.balance)
'''
#classmethod
#it is a method that operates on the class itself rather than on individual objects
#it takes class as its first parameter
#it uses the @classmethod decorator
#it can access and modify class level varaibles
'''
class vehicle:
    var='hiii'
    m=9
    def __init__(self):
        self.k=30
    def show(self):
        print(self.k)
    @classmethod
    def display(cls):
        cls.m+=8
        print(cls.var,cls.m)
vehicle.display()
'''
#staticmethod ->it cant access either classes or objects, it is uesd for specific operation
#it doesn't take self,cls
#IT IS A NORMAL INDEPENDENT FUNCTION
#it acn be called using cls name or obj name
#It's just a utility or a helper fun
'''
class Calc:
    #k=70
    @staticmethod
    def add(a,b):
        return a+b#+k
res=Calc.add(10,20)
print(res)
'''
