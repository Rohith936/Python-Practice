#polymorphism -> single method having many behaviors --single:many
#method overloading
'''
class vehicle:
    def start(self):
        print("I'm vehichle")
class car(vehicle):
    def start(self):
        print("I'm car")
v=vehicle()
v.start()
c=car()
c.start()
'''
#method overloading does not exixt in python becz it does not have compilation step
'''
class math:
    def add(self,a,b,c=0):
        print(a+b+c)
math().add(2,3,4)
'''
#example 1
#we can send name through the all classes , they are children of Animal
'''
class Animal:
    def __init__(self,name):
        self.name=name
    def speak(self):
        return '...'
class Dog(Animal):
    def speak(self):
        return 'Woof'
class Cat(Animal):
    def speak(self):
        return 'Meow'
class Cow(Animal):
    def speak(self):
        return 'Moo'
for animal in [Dog('Bruno'),Cat('Mishti'),Cow('Lakshmi')]:
    print(animal.name,'says',animal.speak())
'''
#operator overloading -> can we overcome by this
'''
class math:
    def add(self,a,b,c=0):
        print(a+b+c)
math().add(2,3,4)
'''
#rev
'''
a=0
for i in range(0,5): #0,1,2,3,4
    a+=i #a=a+i #0,#1,#3,#6,#10
print(a)

a=70
b=6
print(a/b)
print(a//b)

print('pyt' is 'python')
print('roh' is 'python')
'''
#operator overloading
#a.__repr__() or repr(a) used for printing as it is.
#a[i] -> a.__getitem__(i)
#str(a) -> a.__str__()
#len(a) -> a.__len__()
#a<b -> a.__lt__(b)
#a==b -> a.__eq__(b)
#a*b -> a.__mul__(b)
#a-b -> a.__sub__(b)
#a+b -> a.__add__(b)
'''
class Money:
    def __init__(self,amount,currency='INR'):
        self.amount=amount
        self.currency=currency
    def __add__(self,other):
        if self.currency != other.currency:
            raise ValueError('cannot add different currencies')
        return Money(self.amount+other.amount,self.currency)
    def __eq__(self,other):
        return self.amount==self.amount and self.currency==other.currency
    def __lt__(self,other):
        return self.amount<other.amount
    def __str__(self):
        return f'{self.currency} {self.amount}'
    def __repr__(self):
        return f'Money({self.amount},{self.amount})'
a=Money(1200.5)
b=Money(800)
print(a+b)
print(a>b)
print(a==Money(1200.5))
print(sorted([a,b]))
'''
#Encapsulation
'''
class Account:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance
a=Account('Asha',1000)
a.balance=-999999
a.balance='lots'
print(a.balance,a.owner)
'''
