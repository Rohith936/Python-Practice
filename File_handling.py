#file handling is an important part of any web application
#python has several functions for creating, reading, updating, and deleting files
#The key function for working with files in Python is the open() function.
#open function takes two parameters file name and mode
#hello from programhello from program#f=open('default.txt','r')
#print(f.read())
#f.close()
#f=open('D:\\a.txt')
#print(f.read())
'''
with open('default.txt','r') as f:
    print(f.read())
f=open('default.txt','r')
print(f.readline()) #returns first line of the file
f.close()
with open('default.txt','r') as f:
    print(f.read(7)) #index values 

with open('default.txt','r') as f:
    print(f.readline())
    print(f.readline())

with open('default.txt','r') as f:
    for x in f:
        print(x, end='   **   ')
'''
#a ->used for appending data to the file creates a new file if the specified file does not exist
#w ->used for writing data to the file creates a new file if the specified file does not exist
'''
with open('default.txt','a') as f:
    f.write('hello from program')

with open('app.txt','a') as f:
    f.write('hello from program')

with open('app.txt','w') as f:
    f.write('Woops! I have deleted the content!')
    #f.read() -> gives error, we opened file as writing
with open('app.txt') as f:
    print(f.read())

f=open('app.txt','w')
f.write('Woops! I have deleted the content again!')

with open('default.txt','w') as file:
    file.write('I am rohith vankayalapati')
'''
#To create a new file in Python, use the open() method, with one of the following parameters:
#"x" - Create - will create a file, returns an error if the file exists
#"a" - Append - will create a file if the specified file does not exists
#"w" - Write - will create a file if the specified file does not exists
# 'w' and 'a' for writing and deleting, 'x' is for creating and returns error if file exists
'''
f=open('myfile1.txt','x')
f.write('Helloooooooooooo')
f.close()

#deleting a file in python is done using the os module
import os
os.remove('myfile.txt')
import os
if os.path.exists('demofile.txt'):
    os.remove('demofile.txt')
else:
    print('The file does not exist')
import os
os.rmdir('hello') #rmdir() -> it is used for deleting folder
'''
#25_12_26.py
'''
with open('data.txt','w',encoding='utf-8') as f:
    f.write('Hello rohith chowdary ')

import time
time.sleep(7)
print('hello from program')

name=input()
with open('a1.txt','w',encoding='utf-8') as f:
    f.write(name)

#working with csv------------------------------
import csv
with open('students.csv','a',newline='') as file:
    write=csv.writer(file)
    write.writerow(['sai','40','cyber'])
    write.writerow(['krish','34','ds'])
#in csv module, we have two types of objects writer and reader
#they are used to write and read data from csv files
# writer object is used to write data to csv files
# reader object is used to read data from csv files
with open('students.csv','r') as file:
    print(csv.reader(file))
    print(file.read())

import csv
with open('example.csv','w',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(['rohith','35','python'])
    writer.writerow(['shiva','34','cs'])
#here we use writerow for writing into csv file, in the form of list and it is converted in csv

import json
student={
    'name':'ram',
    'age':20
}
with open('stud.json','w') as stud:
    json.dump(student,stud)
with open('stud.json','a') as stud:
    json.dump({'name':'rohith'},stud)
'''
#r	Read a file
#w	Write to a file (overwrites existing content)
#a	Append data at the end
#x	Create a new file; error if it exists
#r+	Read and write
#w+	Write and read (overwrites existing content)
#a+	Append and read
#rb	Read binary data
#wb	Write binary data
'''
with open('data.txt','r') as f:
    content=f.read()
    words=content.split()
    print(len(words))
with open('copy.txt','w') as f:
    f.write(content)

with open('data.txt','r') as f:
    content=f.read()
    words=content.split()
long=max(words,key=len)
print(long)
'''
#Why do we use encoding="utf-8"?
#Computers store text as bytes. UTF-8 tells Python how to convert between bytes and characters.
