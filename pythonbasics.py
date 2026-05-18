# printing
first_name="Tony"
last_name="Stark"
Age=51
print("Tony's age is",Age,"years old.")
print(first_name,"is a genius.")

#input from user
num=int(input("Enter a number: "))
print("You entered:",num)

# concatenation
print("hello"+first_name)

name=input(first_name +" what is your superhero name? ")
print(first_name+"'s superhero name is",name)

#find
print("the index of'o' in "+first_name+" is",first_name.find('o'))
print(last_name.find('r'))
#if string is not found it will return -1
print(first_name.find('x'))

#replace
print(first_name.replace('o','a'))
print(last_name.replace('Stark','Ironman'))

#to find whwether a string or character is present in input string or not
print('o' in first_name)
print('T' in first_name)
# returns true if present and false if not present
print('Stark' in last_name)

#arithmetic operators + for addition, - for subtraction, * for multiplication, / for division, // for floor division, ** for exponentiation(power), % for modulus(remainder)
#follows BODMAS rule while calculating a expression
print(2+3*4) # 14
a=3+5
print(a)

#comments make code understandable and readable, they are ignored by the interpreter(no errors)

#comparison operators: == for equal to, != for not equal to, > for greater than, < for less than, >= for greater than or equal to, <= for less than or equal to
print(5==5) # true
print(5!=5) # false
print(5>3) # true
print(5<3) # false
print(5>=5) # true
print(5<=5) # true

#logical operators: and, or, not
#and returns true if both conditions are true, or returns true if at least one condition is true, not returns the opposite of the condition
print(5>3 and 5<10) # true
print(5>3 or 5<2) # true
print(not(5>3)) # false 

#if else statement
age=int(input("Enter your age: "))
if age>=18:
    print("You are an adult.")
else:   
    print("You are a minor.")
    
#range
num=range(5)
print(num)

# looops
#while
i=1
while i<=5:
    print(i)
    i=i+1
#for
for i in range(5):
    print(i)
    
#triangle pattern using while
i=1
while i<=5:
    print(i*'*')
    i=i+1
#reverse triangle pattern 
i=5
while i>=0:
    print(i*'*')
    i=i-1
    
#LIST
marks=[88,92,90,79]
print(marks[1])#using index

for i in marks:#using for loop
    print(i)

#append
marks.append(99)
print(marks)
#insert used to insert a element at particular index
marks.insert(3,100)
print(marks)
#using while loop
i=0
while i<len(marks):
    print(marks[i])
    i+=1
#to clear the list
marks.clear()
print(marks)

#BREAK AND CONTINUE
students=['bhavani','sindhu','shruthika','jagan','bhanu']
for student in students:
    if student=='shruthika':
        break
    print(student)
#break used to break the loop at some point
#continue is used to continue the loop by ignoring the particular condition


#TUPLE
#is same as list but it is immutabe and represented by ()
#we can't modify the tuple(like insert,append and etc..)

#count in tuple
data=(10,20,30,20,40,20)
print(data.count(20))
#index
print(data.index(20))#first index of 20 will we returned

dataentry="bhavani","sindhu","jagan"#by default takes as a tuple

#SETS(represented by {})#unorderd
data={10,20,30,20}
print(data)#prints 20 only once because sets won't accept duplicates
# return nothing beacuse sets won't accept indexing
#using loops we access sets
for score in data:
    print(score)
    
#DICTIONARY(key value pair)
marks={"telugu":89,"hindi":98}
print(marks)
print(marks["hindi"])#to access marks
marks["mathematics"]=99;#to append the data
print(marks)

#FUNCTION
#inbuilt functions like int() str() and etc..

#module functions:
 #we import modules by using import
 #example: import math or from math import * // to import all functions
 # from math import sqrt // to import specific function from a module
 
#User defined functions
  #syntax:def function_name(parameters)

def sum(a,b):
    print(a+b)
sum(2,3)

#join and split
fruits=["orange","apple","banana","strawberry"]
res=" ".join(fruits)
print(res)

text= "i am a decent girl "
res1=text.split()
print(res1,type(res1))

    




