#Encapsulation means wrapping data and methods into a single unit and restricting direct access to data
#name = public var
#_name -> protected variable
#__name -> Private variable
'''
class Student:
    def __init__(self):
        self.name="Ram"
        self.age=80
s=Student()
print(s.name)
print(s.marks)

class Student:
    def __init__(self,age):
        self.__age=age

    def get_age(self):
        return self.__age

    def set_age(self,a):
        if a<0:
            raise ValueError('Age must be positive')
        self.__age=a
        
age=int(input('Enter age:\n'))        
obj=Student(age)
print(obj.get_age())
u_age=int(input('Enter age should be ubdated:\n'))
obj.set_age(u_age)
print(obj.get_age())

class Parent:
    def __init__(self):
        self.__id='Parent-id'
class Child(Parent):
    def __init__(self):
        super().__init__()
        self.__id='chils-id'
c=Child()
print(vars(c))

class Employee:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    @property
    def age(self):
        return self._age
    @age.setter
    def age(self,value):
        if not isinstance(value,int):
            raise TypeError('age must be a whole number')
        if not 18<=value<=70:
            raise ValueError('age must be b/w 18 and 70')
        self._age=value
e=Employee('Asha',30)
print(e.age)
e.age=31
e.age=-4
'''
#composition -> one class contains an object of another class without using inheritance
#HAS-A relationship -> self.engine = Engine() means the Car HAS an Engine
#difference b/w composition and inheritance -> both are used for connect the classes, but the relationship is different
#inheritance is a IS-A relationship
'''
class Engine:
    def start(self):
        print('Engine started')
class Car:
    def __init__(self):
        self.engine=Engine()
    def start_car(self):
        self.engine.start()
obj=Car()
Car().start_car()
'''
