#1
class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
s1=Student('Rohith',6683,8.96)
s2=Student('Shiva',6697,7.50)
s3=Student('Renuka',6682,8.00)
print(s1.name,s1.roll_no,s1.marks)
print(s2.name,s2.roll_no,s2.marks)
print(s3.name,s3.roll_no,s3.marks)
#2
class Rectangle:
    def __init__(self,l,b):
        self.l=l
        self.b=b
    def area(self):
        return self.l*self.b
    def perimeter(self):
        return 2*(self.l+self.b)
length=int(input())
bredth=int(input())
obj=Rectangle(length,bredth)
print(obj.area())
print(obj.perimeter())
#3
'''
class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def deposit(self,d_amount):
        self.d_amount=d_amount
        self.balance+=d_amount
    def withdrawal(self,w_amount):
        self.w_amount=w_amount
        self.balance-=w_amount
    def final_balance(self):
        print(f'{self.balance}')

d=BankAccount('Rohith',30000)
d.deposit(10000)
d.withdrawal(2000)
d.final_balance()
'''
#4
'''
class Employee:
    def __init__(self,e_id,name,b_salary):
        self.e_id=e_id
        self.name=name
        self.b_salary=b_salary
    def annual_salary(self):
        a_sal=self.b_salary*12
        return f'{self.e_id}-{self.name} annual salary is {a_sal}'
obj=Employee(101,'Rohith',30000)
print(obj.annual_salary())
'''
#5
'''
class Mobile:
    def __init__(self,brand,model,price):
        self.brand=brand
        self.model=model
        self.price=price
obj1=Mobile('a','c',45678)
obj2=Mobile('b','g',876543)
obj3=Mobile('f','l',987654)
mobiles=[obj1,obj2,obj3]
expensive=max(mobiles, key=lambda m:m.price)
print(expensive.brand,expensive.model,expensive.price)
print(f'{max(obj1.price,obj2.price,obj3.price)}')
'''
#6
'''
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class Student(Person):
    def add(self,rollno,marks):
        self.rollno=rollno
        self.marks=marks
obj=Student('Rohith',19)
obj.add(101,9.03)
print(obj.name,obj.age,obj.rollno,obj.marks)
'''
#7
'''
class Person:
    def main(self,name,age):
        self.name=name
        self.age=age
class Employee(Person):
    def emp(self,empid,sal):
        self.empid=empid
        self.sal=sal
class Manager(Employee):
    def display(self):
        print(f'{self.empid}-{self.name} has salary of {self.sal}')

c=Manager()
c.main('Rohith',19)
c.emp(101,300000)
c.display()
'''
#8
'''
class Camera:
    def m1(self):
        print('Camera class')
        
class Phone:
    def m2(self):
        print('Phone class')
        
class SmartPhone(Camera,Phone):
    def m3(self):
        print('Smart phone class')
obj=SmartPhone()
obj.m3()
obj.m2()
obj.m1()
'''
#9
'''
class Vehcile:
    def __init__(self,name):
        self.name=name
class Car(Vehcile):
    def m1(self):
        return 'Hello from car'
class Bike(Vehcile):
    def m2(self):
        return 'Hello from bike'
class Bus(Vehcile):
    def m3(self):
        return 'Hello from bus'
print(Car('Breza').m1())
print(Bike('glamour').m2())
print(Bus('Ashok Leyland').m3())

#for vehcile in [Car('Alto'),Bike('Passion pro'),Bus('Royal enfeild')]:
#    print(f'{vehcile.name} says {vehcile.m()}')
'''
#10
'''
class Animal:
    def sound(self):
        print('I am animal')
class Dog(Animal):
    def sound(self):
        print('Barking...')
class Cat(Animal):
    def sound(self):
        print('Meowing....')
class Cow(Animal):
    def sound(self):
        print('ambaaa....')

obj1=Cow().sound()
obj2=Dog().sound()
obj3=Cat().sound()
obj4=Animal().sound()
'''
#11
'''
from abc import ABC,abstractmethod
class Vehcile(ABC):
    @abstractmethod
    def start(self):
        print('main class')
class Car(Vehcile):
    def start(self):
        print('Car class')
class Bike(Vehcile):
    def start(self):
        print('Bike class')
Bike().start()
Car().start()
Vehcile().start()
'''
#12
'''
from abc import ABC,abstractmethod
class Employee(ABC):
    def __init__(self,name):
        self.name=name
    @abstractmethod
    def calculate_salary(self,value):
        pass
class PermanentEmployee(Employee):
    def calculate_salary(self,leaves):
        self.leaves=leaves
        self.salary=30000
        print(f"{self.name}'s salary is {self.salary-(self.leaves*1000)}")
class ContactEmployee(Employee):
    def calculate_salary(self,working_days):
        self.working_days=working_days
        print(f"{self.name}'s salary is {self.working_days*700}")
PermanentEmployee('Rohith').calculate_salary(leaves=5)
ContactEmployee('Karthik').calculate_salary(working_days=53)
'''
#13
'''
from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass
class Circle(Shape):
    def calculate_area(self,r):
        self.r=r
        print(3.14*(self.r**2))
class Rectangle(Shape):
    def calculate_area(self,l,b):
        self.l=l
        self.b=b
        print(self.l*self.b)
class Triangle(Shape):
    def calculate_area(self,b,h):
        self.b=b
        self.h=h
        print(0.5*self.b*self.h)
Triangle().calculate_area(5,6)
Rectangle().calculate_area(5,6)
Circle().calculate_area(9)
'''
#14
'''
from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def process_payment(self,amount):
        pass
    @abstractmethod
    def refund(self,amount):
        pass
class UPI(Payment):
    def process_payment(self,amount):
        print('processed payment',amount)
    def refund(self,amount):
        print('refunded amount',amount)
class CreditCard(Payment):
    def process_payment(self,amount):
        print('processed payment',amount)
    def refund(self,amount):
        print('refunded amount',amount)
class DebitCard(Payment):
    def process_payment(self,amount):
        print('processed payment',amount)
    def refund(self,amount):
        print('refunded amount',amount)
obj=UPI()
obj.process_payment(10000)
obj.refund(4321)

obj=CreditCard()
obj.process_payment(100000)
obj.refund(54321)

obj=DebitCard()
obj.process_payment(1000000)
obj.refund(654321)
'''
#15
'''
from abc import ABC,abstractmethod
class Notification(ABC):
    @abstractmethod
    def send_notification(self):
        pass
class EmailNotification(Notification):
    def send_notification(self):
        print('Email notification sended')
class SMSNotification(Notification):
    def send_notification(self):
        print('SMS notification sended')
class PushNotification(Notification):
    def send_notification(self):
        print('pushed notification')
EmailNotification().send_notification()
SMSNotification().send_notification()
PushNotification().send_notification()
'''
#16
'''
class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        self.__balance+=amount
    def withdraw(self,amount):
        if amount>self.__balance:
            raise ValueError('amount exceeded balance')
        self.__balance-=amount
        return self.__balance
obj=BankAccount(100000)
obj.deposit(2000)
print(obj.withdraw(5000))

obj = BankAccount(10000)
print(obj.withdraw(-2000))
print(obj.withdraw(1000))
'''
#17
'''
class Student:
    def __init__(self,marks):
        if not 0<=marks<=100:
            raise ValueError('marks should be in range of 0 to 100')
        self.__marks=marks
    def get_marks(self):
        return self.__marks
    def set_marks(self,m):
        if not 0<=m<=100:
            raise ValueError('marks should be in range of 0 to 100')
        self.__marks=m
obj=Student(16)
print(obj.get_marks())
obj.set_marks(95)
print(obj.get_marks())
'''
#18
'''
class Employee:
    def __init__(self,salary):
        if salary<0:
            raise ValueError('Salary cant be negative')
        self.__salary=salary
    def get_sal(self):
        return self.__salary
    def set_sal(self,s):
        if s<0:
            raise ValueError('Salary cant be negative')
        self.__salary=s
        
obj=Employee(100000)
print(obj.get_sal())
obj.set_sal(110000)
print(obj.get_sal())
'''
#19
'''
class ATM:
    def __init__(self,pin,balance):
        self.__pin=pin
        if balance<0:
            raise ValueError('amount shoulsd be positive')
        self.__balance=balance
    def withdrawal(self,pin,amount):
        if self.__pin != pin:
            raise ValueError('Incorrect pin!!!')
        if amount>self.__balance or amount<=0:
            raise ValueError(f'{amount} -> This much of amount is not present in act (or) you may entered invalid amt')
        self.__balance-=amount
    def get_bal(self):
        return self.__balance
obj=ATM(2003,100000)
print(obj.get_bal())
obj.withdrawal(2003,2000)
print(obj.get_bal())
obj.withdrawal(2003,-2000)
'''
#20
'''
class Product:
    def __init__(self,price,quantity):
        self.__price=price
        self.__quantity=quantity
    def update(self,q):
        if self.__quantity + q < 0:
            raise ValueError('Stock not avilable')
        self.__quantity+=q
    def inventory_val(self):
        return self.__price*self.__quantity
obj=Product(200,500)
print(obj.inventory_val())
obj.update(-200)
print(obj.inventory_val())
'''
#21
'''
class Payment:
    def pay(self):
        print('Payment class')
class UPI(Payment):
    def pay(self):
        print('payment through UPI')
class CreditCard(Payment):
    def pay(self):
        print('payment through Credit card')
class NetBanking(Payment):
    def pay(self):
        print('payment through Net banking')
obj1=UPI()
obj2=CreditCard()
obj3=NetBanking()
obj1.pay()
obj2.pay()
obj3.pay()
Payment().pay()
'''
#22
'''
class Circle:
    def area(self,r):
        return 3.14*(r**2)
class Rectangle:
    def area(self,l,b):
        return l*b
class Triangle:
    def area(self,b,h):
        return 0.5*b*h
print(Circle().area(5),Rectangle().area(5,6),Triangle().area())
'''
#23
'''
class Distance:
    def __init__(self,meters):
        self.meters=meters
    def __add__(self,other):
        return self.meters+other.meters
obj1=Distance(100)
obj2=Distance(150)
print(obj1+obj2)
'''
#24
'''
class Calculator:
    def add(self,*args):
        return sum(args)
print(Calculator().add(2,3,4,5))
print(Calculator().add(6,5,4))
'''
#25
#ducktyping -> calling the objets trough the function
'''
class Car:
    def start(self):
        print('starting car')
class Bike:
    def start(self):
        print('starting bike')
class Airplane:
    def start(self):
        print('starting airplane')
def fun():
    Car().start()
    Bike().start()
    Airplane().start()
fun()

def fun(obj):
    obj.start()
fun(Car())
fun(Bike())
fun(Airplane())
'''
