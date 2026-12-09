'''
class Solution:
    def printNumbers(self, n: int) -> list[int]:
        # code here
        a=[]
        for i in range(1,n+1):
            if i==7:
                return a
            elif i%3 !=0:
                a.append(i)
        return a
'''
class Employee:
    # Code Here
    def __init__(self,id,salary):
        self.id=id
        self.salary=salary
        
        
class SalesEmployee(Employee):
    # Code Here
    def __init__(self,id,salary,sales):
        super().__init__(id,salary)
        self.sales=sales
        

id=int(input())
salary=int(input())
sales=int(input())

obj1=Employee(id, salary)
obj2=SalesEmployee(id, salary, sales)

print(f'{obj1.id} {obj1.salary}')
print(f'{obj1.id} {obj1.salary} {obj2.sales}')

#class properties
#@property decorator in py allows you to access method like a noraml variable
#it is mainly used for encapsulation
#@property converts method into an attribute linke interface, so we  access it without paranthesis
# '_' underscore is used for the variable is used for internal use. please dont modify it from the outside of class
class Circle:
    def __init__(self,r):
        self.r=r
    @property
    def area(self):
        return round(3.14159*self.r**2,2)
print(Circle(5).area)
