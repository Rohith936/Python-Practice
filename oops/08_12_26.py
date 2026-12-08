#practice oops
class Person:
    def __init__(self,name,age):
        self.name,self.age=name,age
    def __str__(self):
        return f'{self.name} is {self.age}'
print(type(str(Person('Uday',30))))
print(type(Person('Uday',30)))
print(Person('Uday',30))

class Point:
    def __init__(self,x,y):
        self.x,self.y=x,y
    def __repr__(self):
        return f'Point(x={self.x},y={self.y})'
print(repr(Point(2,3)))

class Rectangle:
    def __init__(self,x,y):
        self.x,self.y=x,y
    def area(self):
        return self.x*self.y
print(Rectangle(5,76).area())

class Account:
    def __init__(self,bal):
        self.bal=bal
a,b=Account(100),Account(250)
print(a.bal,b.bal)

class BankAccount:
    def __init__(self,owner,balance=0):
        if balance<0:
            raise ValueError('balance cannot be negative')
        self.owner,self.balance=owner,balance
try:
    BankAccount('X',-100)
except ValueError as e:
    print('rejected',e)
else:
    print('accepted')
finally:
    print('excecuted')
#raise of error is when when condition is wrong according to program raising an error

class Server:
    def __init__(self,host='localhost', port='8000'):
        self.host,self.port=host,port
s=Server(port='9000')
print(s.host,s.port)

class Total:
    def __init__(self,*values):
        self.values=values
        self.total=sum(values)
print(Total(1,2,3,4,5).total)
