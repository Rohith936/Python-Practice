'''
class car:
    def __init__(self,n,c):
        self.name=n
        self.color=c
        print('HI')
car1=car('belino','black')
car2=car('swift','red')
print(car1.name,car1.color)
print(car2.name,car2.color)
'''
'''
class Dog:
    def bark(self):
        return 'Woof!' #we need call the method through a object
d=Dog()
print(d.bark())

class Dog:
    def __init__(self):
        print('hello')  #we cant return anything by init method
d=Dog()

class Dog:
    species='Canis'
    def describe(self,n):
        return f'A dog is a {self.species}{n}'
print(Dog().describe(5),Dog.species)

class Greeter:
    def hello(self,name):
        return f"Hello {name}"
h=Greeter()
print(h.hello('Rohith'))

class Calculator:
    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
#c=Calculator(4,3)
print(Calculator().add(5,4),Calculator().sub(5,4))

class Point:
    pass
p=Point()
p.x,p.y=3,4
print(p.x,p.y)

class Box:
    pass
a,b=Box(),Box() #independent  objects
print(a is b, type(a).__name__)

class Geo:
    pi=3.14
    def circumference(self,r):
        return round(2*self.pi*r,2)
print(Geo().circumference(6))
'''
#3 ways of implementation
'''
class Lamp:
    def __init__(self):
        self.on=False
        print("Hello")
    def toggle(self):
        self.on=not self.on
        return self.on
l=Lamp()
print(l.toggle(),l.toggle())

class Lamp:
    on=False
    print("Hello")
    def toggle(self):
        self.on=not self.on
        return self.on
l=Lamp()
print(l.toggle(),l.toggle())

class Lamp:
    print("Hello")
    def toggle(self,on):
        on=not on
        return on
l=Lamp()
print(l.toggle(False),l.toggle(l.toggle(False)))

class Cat:
    pass
c=Cat()
print(type(c).__name__,isinstance(c,Cat))
class Widget:
    ''A simple reusable widget.''
    pass
print(Widget.__doc__)

class Tracked:
    count=0
    def __init__(self):
        Tracked.count+=1
Tracked()
Tracked()
Tracked()
print(Tracked.count)
'''
#self is used to represent object when it is called (or) simply it represents current object 
'''
class Builder:
    def __init__(self):
        self.parts=[]
    def add(self,p):
        self.parts.append(p)
        return self.parts
b=Builder()
print(b.add('a'))
print(b.add('b'))

class Builder:
    def __init__(self):
        self.parts = []
    def add(self, p):
        self.parts.append(p)
        return self
print(Builder().add('a').add('b').parts)

class Config:
    debug=False
c=Config()
c.debug=True #inside class lo ayite self vadatam it represents the same object 'c'
print(c.debug,Config.debug)
'''
