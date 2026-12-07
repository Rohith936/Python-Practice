#thing is we will init constructor only return "None", so instead of print we use __str__ for return the function call
#init constructor is called when just object is created
class Person:
    def __init__(self,name,age):
        self.name,self.age=name,age
    def __str__(self):
        return f'{self.name} ({self.age})'
print(Person('Asha',24))

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
p=Person('Asha',24)
print(p.name,p.age)
