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
