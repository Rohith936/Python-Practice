#local and global variables
'''
message="I am global"
def show():
    greeting="I am local"
    print(message)
    print(greeting)
show()
print(message)

count=0
def increment_wrong():
    count+=1
def increment_right():
    global count
    count=count+1
increment_right()
print(count)
'''
#29_11_2026
'''
x=5
big=100_000_000
negative=-42
huge=2**100
print(type(x))
pi=3.14159
print(int(pi))
sci=2.5e3
tiny=1.5e-4
print(type(pi))
print(tiny)
z=2+3j
print(z.real)
print(z.imag)
print(type(z))

s="rohith"
print(s[0])
print(s[-1])
print(s[0:3])
print(len(s))

first='Asha'
last='Rao'
print(first+' '+last)
print(first*3)
print('sha' in first)
print(first.upper())
print(first.lower())
print(' hi '.strip())
print(first.split())
print(list(first))
print(first.replace('s','a'))
a=list(map(int,input("enter numbers into list").split(',')))
print(a)
print(True==False)
print(bool)
print(bool(''))
print(bool([]))
def do_nothing():
    pass
print(do_nothing())
'''
#collection -> basics
'''
fruits=["apple","banana","cherry"]
print(fruits[0])
fruits.append("date")
print(type(fruits))

point=(10,20)
print(point[0])
print(type(point))

colors={'red','green','blue','red'}
print(colors)
print('red' in colors)
print(type(colors))

student={'name':'Asha','Age':20}
print(student['name'])
student['grade']='A'
print(type(student))

a=input()
b={}
for i in a:
    if i in b:
        b[i]+=1
    else:
        b[i]=1
print(b)

x=42
print(type(x))
print(type(x)==int)
print(isinstance(x,int))
print(isinstance(x,float))
print(isinstance(x,(int,float)))

#type conversion is used for convert the types
#implicit conversion means python automatically converts wjile doing operatons in it
result=5+2.0 #int +float
print(result) #float
'''
#NUMBERS AND STRINGS
'''
population=1_400_000_000
print(population)
hex_val=0x_FF
print(hex_val)
#octal -> 0o, binary -> 0b, hexadecimal -> 0x
b=0b1010
o=0o17
h=0xFF
print(b,o,h)

print(round(3.14159,2))
print(round(1890,-3))

#absolute value
a=0.1+0.2
print(a==0.3)
print(a)
print(abs(a-0.3)<1e-30)
print(abs(a-0.3)<1e-9)
print(abs(-7)<7)
print(1e-9<0)
print(int(float("42.5")))

print(bin(101))
print(hex(101))
print(oct(101))
print(int('101',2))
print(int('ff',16))
print(int('17',8))

raw = input("Enter your age: ")
try:
    age = int(raw)
    print(f"Double your age is {age * 2}")
except ValueError:
    print(f"'{raw}' is not a valid whole number.")

s='python'
print(s[0])
print(s[5])
print(s[-1])
print(s[-6])

s='programming'
print(s[-6:])
print(s[:-6])
print(s[-6:-2])
print(s[::2])
print(s[::-1])
msg='py'
msg+='thon'
print(msg)

#foramting
#1
name="rohith"
print(f"{name}")
#2
name,age='Asha',25
print('{} is {}'.format(name,age))
print('{0} is {1}. {0} studies well'.format(name,age))
print('{n} is {a}'.format(n=name,a=age))
#3
print('%s is %d'%(name,age))# % used for formatting
print("Pi is %.2f" % 3.14159)
#raw string

a='   Hello World   '
print(a.strip())
print(a.lower())
print(a.upper())
print('hello world'.title())
print(a.swapcase())
print('hello'.capitalize())

s='banana'
print(s.count('an'))
print(s.find('z'))  #if 'z' not there returns -1
print(s.rfind('a')) #checks from last
print(s.find('a'))  #checks from first
print(s.index('na'))  
print(s.startswith('bana'))
print('2024-01-15'.split('-'))
print('-'.join(['2024','01','15']))
print("Hello".replace("l", "L", 1)) 
print('42'.isdigit())
print('abc'.isalpha())
print('abc123'.isalnum())

age=int(input())
status='adult' if age>=18 else 'minor'
print(status)

a=[1,2]
b=[1,2]
c=a
print(a==b)
print(a is b) #false
print(a is c) #true
'''
#06_12_26.py ->operators, collections
'''
#Identity operators ->is, is not
a=[1,2]
b=[1,2]
c=a
print(a==b)
print(a is b)
print(c is a)
#membership operators -> in, not in
print(3 in [1,2,3])
print('x' in 'text')
print('a' not in 'xyz')

#lists
print(list(range(5)))
print([0]*5)
print([x*x for x in range(5)])
print([[0]*3]*3)
print([[0]*3 for _ in range(5)])
lst=[10,20,30]
lst.append(40)
lst.insert(1,5)
lst.extend([50,60])
lst+=[70]
print(lst)
print(lst.index(40))
print(lst.count(90))
lst[1:3]=[2,3,4] #replacing the lst
print(lst)
lst.remove(60)
x=lst.pop()  #removes last item and storing
y=lst.pop(3) #pop using index and storing 
del lst[0]  #deleting a item in list using index value
print(lst)
lst.clear()
print(lst)
#s[:] used for shallow copy
nums=[3,1,4,1,5,9,2]
nums.sort()
nums.reverse()
s=sorted(nums)
words=['banana','kiwi',"apple", "fig"]
words.sort(key=len)
words.sort(key=str.lower)
people = [("Asha", 30), ("Ravi", 25), ("Asha", 22)]
people.sort(key=lambda t:(t[0],t[1]))
print(people)
students= [("C", 85), ("A", 90), ("B", 85)]
students.sort(key=lambda s:(-s[-1],s[0]))
print(students)
labels=['even' if x%2==0 else 'odd' for x in range(5)]
paris=[(i,j) for i in range(2) for j in range(2)]
print(paris)
a=[1,2,3]
c=a.copy()
c.append(9)
print(a)
def add(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
print(add(1))
print(add(2))
'''
#09_12_26 -> tuples
'''
#tuples are immutable
#tuples are hashable
t=(1,2,3)
t1=1,2,3  #paranthesis are optional
empty=()
not_a_tuple=(5) #this is just int
single=(5,)
from_iter=tuple([1,2,3])
from_str=tuple('abc')

import keyword
print(keyword.kwlist) #total 35 keywords in python

point=3,4
x,y=point #unpack
print(x,y)
first,*middle,last=[1,2,4,5,7,9,8] #unpack
print(first,middle,last)
_,score=('Asha',20)
pairs=[('a',1),('b',2)]
for name,num in pairs:
    print(name,num)

t=(10,20,30,40,50)
print(t[1])
print(t[1:4])
print(t+(50,))
print(t*2)
print(20 in t)
print(t.count(20))
print(t.index(30))
print(t[:2]+(99,)+t[3:])

grid={}
grid[(0,0)]='start'
grid[(2,3)]='goal'
print(grid)
bad=(1,[2,3])
#hash(bad)
#immutable means thry can apply in any types
#tuples are applied in another types
seen=set()
print(seen)
seen.add((3,4))
print(seen)

from collections import namedtuple
Student=namedtuple('Student',['name','score','branch'])
s=Student('Asha',92,'CSE')
print(s.name)
print(s.score)
print(s[1])
print(s._asdict)
print(Student)
print(s)
s2=s._replace(score=95)
'''
#sets
#unordered,hashable and unique elements
#time complexity to access any element i s o(1) because when we want want to search we directly access to an element because it has no order and no indexing
'''
s={1,2,3}
s2=set()
s3={}
print(set([1,2,3]))
print(set('hello'))
not_a_set={}
print(type({}))
print(type(set()))

s={1,2,3}
s.add(4)
s.add(2)
s.update([5,6])
print(s)
s.remove(6)
s.discard(9909)
x=s.pop()
print(s)
s.clear()
print(s)

a={1,2,3,4}
b={3,4,5,6}
print(a|b) #union a.union(b)
print(a&b) #a.intersection(b)
print(a-b) #in a not in b
print(a^b) #not common elements in a and b
print({1,2}.issubset({1,2,3}))
print({1,2,3}.issuperset({1,2})) #super set
print({1,2}.isdisjoint({4,5}))

from collections import Counter
def is_anagram(a,b):
    print(Counter(a))
    print(Counter(b))
    return Counter(a)==Counter(b)
print(is_anagram('rohith','mohith'))
print(is_anagram('listen','silent'))
'''
#15_12_26.py -> sets, no indexes, no duplicates, we use discard to remove an elemennt and to add we use 'add'
'''
s={1,2,3}
s2=set([1,2,3,4,3])
s3=set('hello')
empty=set()
not_a_set={}
print(type({}))
print(type(set()))
print(s,s2,s3)

s={1,2,3}
s.add(4)
s.add(2)
s.update([5,6])
print(s)
s.remove(6)
s.discard(6)
x=s.pop()  #fifo
print(s)
s.clear()
print(s)

#frozenset -> immutable, hashable
fs=frozenset([1,2,3])
groups={frozenset({1,2}):'pair A',frozenset({3,4}):'pair B'}
print(groups)
'''
#dictionaries
'''
d={'name':'Asha','score':92}
e=dict(name='Asha',score=92)
f=dict([('a',1),('b',2)])
g=dict(zip(['a','b','c'],[1,2,3]))
h=dict.fromkeys(['a','b','c'],0)
comp={k:k*k for k in range(4)}
'''
#20_12_26.py ->dictionaries
'''
a=input()
dic={}
for i in a:
    if i in dic:
        dic[i]+=1
    else:
        dic[i]=1
print(dic)

d={'a':1}
d['b']=2
d['a']=99
print(d)
d.update({'c':3,'a':100})
print(d)
d.setdefault('d',4)
d.setdefault('a',0) #set default means adding elements into dic, the thing is we cant manipulated existed key's value
print(d)

#delete
d={'a':1,'b':2,'c':3}
del d['a']
v=d.pop('b') #here pop needs key to delete and returns values of it
k,v=d.popitem() #popitem() delets the last inserted pair 
print(k,v)
d.clear() #empty the dict

d={'a':1,'b':2,'c':3}
print(list(d.keys()))
print(sum(d.values()))
print(max(d, key=d.get))
for k in d:
    print(k)
for v in d.values():
    print(v)
for k,v in d.items():
    print(k, "->", v)
#lambda functions are used in the case of getting a thing through other thing taking a parameter

#dict comprehensions
squares={x:x*x for x in range(5)}
inverted={v:k for k,v in {'a':1,'b':2}.items()}
from_two={k:v for k,v in zip('abc',[1,2,3])}
filtered = {k: v for k, v in squares.items() if v % 2 == 0}

#Merging and nesting
a={'x':1,'y':10}
b={'y':9,'z':3}
merged={**a,**b}
print(merged)
print(a|b)
a|=b
print(a)
records={
    'Asha':{'math':92,'cs':88},
    'Ravi':{'math':75,'cs':95}
}
print(records['Asha']['cs'])
records['Ravi']['math']=80
print(records)

#defaultdict
#it automatically assigns a default value to a key when that key does not exist
from collections import defaultdict
d=defaultdict(int)
d['apple']=10
print(d['banana']) #it not gives error, it returns ZERO
#Because int() returns 0. So defaultdict(int) automatically assigns 0 to a new key.
d['tomato']='2'
print(d)

from collections import defaultdict
d=defaultdict(int)
d['a']+=1
d['b']+=1
d['a']+=1
print(d)

from collections import defaultdict
d=defaultdict(list)
print(d)
d['fruits'].append('apple')
d['fruits'].append('banana')
d['vegitables'].append('carrot')
print(d)

from collections import defaultdict
d=defaultdict(set)
d['a'].add(10)
d['a'].add(20)
d['a'].add(10)
d['b'].add(30)
d['c']
print(d)
#Counter as 'from collections import Counter'
'''
