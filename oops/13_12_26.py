#abstraction
#1. Abstraction means showing essential details and hiding internal implementation details.
#2. Python provides ABC and abstractmethod from the abc module.
#3. To create an abstract class, we inherit from ABC.
#4. We declare abstract methods using the @abstractmethod decorator.
#5. Every concrete child class must implement all inherited abstract methods.
#6. If a child class does not implement an abstract method, it also remains abstract.
#7. We cannot create an object of an abstract class while abstract methods remain unimplemented.
#8. We can create objects of child classes after implementing all abstract methods.
#9. Child objects can access both normal parent methods and implemented abstract methods.
#10. Abstract methods define what must be done, while child classes define how it must be done.
#11. we wiil import as 'from abc import ABC,abstractmethod' ABC -> class, abstractmethod ->method we write
'''from abc import ABC,abstractmethod
class Account(ABC):
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance

    @abstractmethod
    def monthly_fee(self):
        #Every account type must say what it charges
        return "hello"
class SavingsAccount(Account):
    def monthly_fee(self):
        return super().monthly_fee()
class CurrentAccount(Account):
    def monthly_fee(self):
        return 150
print(SavingsAccount('Rohith',1500).monthly_fee())
print(Account)
Account('Rohith')
'''
# when we are using super constructor we will write or call parent things into it inside the __init__ method in child class because __init__ cant access parent methods or varibles
#we use super in child class methods when method overriding occurs -> it means that methods having in the diff classes are same names . if we want parents method we use super. it is mainly used in abstraction
#method overloading does not support in python
'''
class Person:
    def m1(self,name):
        self.name=name
        return f'{self.name}'
    def m1(self):
        return 'hello'
    
print(Person().m1('Rohith'))
print(Person().m1())
'''
#polymorphism
