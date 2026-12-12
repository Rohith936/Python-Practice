#inheritance -> one calss gets properties & methods from another class
#single inheritance: one parent -> one child
'''
class basecar:
    def basic(self):
        return 'basic model'
class car(basecar):
    def maincar(self):
        return 'black car'
    def main(self):
        return f'{self.basic()} {self.maincar()}'
print(car().main())

class basecar:
    def basic(self):
        print('basic model')
class car(basecar):
    def maincar(self):
        print('black car')
    def main(self):
        return f'{self.basic()} {self.maincar()}'
car().main()
'''
#multiple inheritance -> mutiple parent -> one child
'''
class A:
    def aa(self):
        print('class A')
class B:
    def bb(self):
        print('class B')
class C(A,B):
    print('Hi')
    def cc(self):
        print('class C')
C().cc()
C().bb(); C().cc()
'''
#multilevel inheritance -> c1 ->c11 ->c12
'''
class A:
    def aa(self):
        print('class A')
class B(A):
    def bb(self):
        print('class B')
class C(B):
    def cc(self):
        print('class C')
C().cc()
C().bb()
C().aa()
'''
#Hirarchical Inheritance
'''
class A:
    def aa(self):
        print('class A')
class B(A):
    def bb(self):
        print('class B')
class C(A):
    def cc(self):
        print('class C')
C().aa()
C().cc()
B().aa()
B().bb()
'''
# super() key word in Inheritance-----
# even though we are passing the parent class name into the child class , when the
#child class contains constructor , it will only print it's own attributes and
#properties & couldn't access the data from parent class 
'''
class Car:
    def __init__(self,name):
        self.name=name
        
class red_c(Car):
    def __init__(self,name,color):
        super().__init__(name)
        self.color=color
c=red_c('Rohith','White')
print(c.color,c.name)
'''
#Abstraction --- it is the process of showing only necessary things & hiding unnecessary features
#Example -- Car steering, break, gear and the engine working
# using abstract method the things in the class which was attached by abstractmethod should not be called with any object
#abstract method forces the child classes to write the same methods which are inside the parent class
# abc - abstract base class == ABC, abstract method
