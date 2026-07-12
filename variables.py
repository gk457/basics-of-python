                                                     
                                                     # python basics Test



                              # example of variables
#the left side of the assignment operator is called variable
#and the right side is called value.

a=10
b=20
c=30
sum=a+b+c
print(sum)
                       #  Another example of  variable & assignment
name="John"                #string variable
age=25                     #integer variable
school="govt high school"  #string variable
pi=3.14                    #float variable
class_= None                #None variable
#we can print this program with different ways
print(name, age, school)  
print("My name is", name, )
print("I am", age,"years old")
print("I study in", school)
print("The value of pi is", pi)
print("The value of class_ is", class_)

                     #reassigning the value of variable
age=26
age=age+1
print("My age is", age)
                    #Assingning the same value to multiple variables
x=y=z=50
hello=x,y,z
print(hello)

x=10
y=10
z=10
print("The value of x is", x)
print("The value of y is", y)
print("The value of z is", z)   
                    #modifying the value of variable
x=10
x=x+5
print("The value of x is", x)
x=y=z=[1,2,3]
print("The value of x is", x)
print("The value of y is", y)
print("The value of z is", z)
#                    #deleting the variable
# x=10
# del x
# print("The value of x is", x)
             # swapping the variable   
x=10
y=20
x,y=y,x
print("The value of x is", x)
print("The value of y is", y)
                      #case sensitivity of variable
name="John"
Name="Doe"
NAme="Smith"
print(name)
print(Name)
print(NAme)
                      # data types in python

name="Ahsan"                #string variable
age=25                     #integer variable
school="govt high school"  #string variable
pi=3.14                    #float variable
class_= None                #None variable
number=[1,2,3]              #list variable
fruits=("apple", "banana", "cherry")  #tuple variable
person={"name": "John", "age": 30, "city": "New York"}  #dictionary variable

                               # the type() function is used to check the data type of a variable
print(type(name))
print(type(age))
print(type(pi))
print(type(class_))
print(type(number))
print(type(fruits))
print(type(person))

                             #type keyword in python
import keyword
print(keyword.kwlist)  #this will print all the keywords in python  
                     # we can type keywords in column format using for loop 
for i in keyword.kwlist:
    print(i)
         # we can check the length of the keyword list using len() function 
print("The length of the keyword list is:", len(keyword.kwlist))

# difference between tuple and list in python
# 1. A list is mutable, meaning its elements can be changed, while a tuple 
# is immutable, meaning its elements cannot be changed after creation.

        # difference between set and list in python
        # 1. A list is ordered and allows duplicate elements, 
        # while a set is unordered and does not allow duplicates.

        # why we cannot use keywords as variable names in python
        # Keywords are reserved words in Python that have special meanings and cannot be used as identifiers (variable names, function names, etc.)

        # what is the purpose of python keywords
        # The purpose of Python keywords is to define the syntax and structure of the Python programming language.
        #  They are used to perform specific operations, control the flow of the program, and define data types and structures.
hello="Hello World"
print(hello)
