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
