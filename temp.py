# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

"""
Function for checking the divisibility
Notice the indentation after function declaration 
and if and else statement 
"""

def checkDivisibility(a,b):
    if a % b == 0:
        print("a is divisible by b")
    else:
        print("a is not divisible by b")

# deriver program to test the above program 

# checkDivisibility(4, 3)
# # Assigning string to a variable 
# a = "This is string"
# print(a)

# b = 'This is string'
# print(b)

# c = '''This is string'''
# print(c)

# # declaring a list 
# L = [1, "a", "string", 1+2]
# print(L)

# # adding an element in the list
# L.append(6)

# print(L)

# L.append("h")

# print(L)

# L.append("Metehan gencer")
# print(L)

# List = [1, 2, "M", 20-9, "Metehan GENCER is an Embedded System Engineer"]

# print(List)

# List.append("Mete")

# print(List)

# tup = (1, "a", "string", 1+2)
# print(tup)
# print(tup[1])
# print(tup[2])
# print(tup[3])

# i = 1
# while (i <= 10):
#     print(i)
#     i += 1

# s = "hello world"

# for i in s:
#     print(i)


# m = "Metehan gencer"

# for i in m:
#     print(i)


# mete= "Bende özledim bende resmin var şu an elimde"

# for i in mete:
#     print(i)

# g = "Hatice am"
# for i in g:
#     print(i)

# name = "75856"

# for m in name:
#     print(m)
    
# iteration by for loop on list 

# L = [1, 2, 8, 9, 6, 3]

# for i in L:
#     print(i)
    
# L = [5,6,8,96,52]
# for i in L:
#     print(i)

# tup = (1, 2, 63, "a", 'Metehan')
# for i in tup:
#     print(i)

# for i in range(0,10):
#     print(i)
    
# for m in range(50,100):
#     print(m)

# for i in range(1000,10000):
#     print(i)

# # Create a new dectionary 
# d = dict() # or d = {}

# # Add a key - value pair to dictionary 
# d['xyz'] = 123
# d['abc'] = 345

# # print the whole dicitionary 
# print(d)

# # print only the keys 
# print(d.keys())

# # print only values 
# print(d.values())

# # iterate only dictionary 
# for i in d:
#     print("%s %d" %(i, d[i]))

# # another method of iteration 
# for index, key in enumerate(d):
#     print(index, key, d[key])
    
# # check if key exist 
# print('xyz' in d)

# # delete the key-value pair 
# del d['xyz']

# # check again 
# print('xyz' in d)

# Function to illustrate break in loop
# def breakTest(arr):
#     for i in arr:
#         if i == 5:
#             break
#         print(i)
#     # for new line
#     print("")
    
# # function to illustrate continue in loop
# def continueTest(arr):
#     for i in arr:
#         if i == 5:
#             continue
#         print(i)
    
#     # for new line 
#     print("")
    
# # Function to illustrate pass 
# def passTest(arr):
#     pass

# # deriver program to tast above function 
# arr = [1,3,4,5,6,7]

# # illustrate break 
# print("Break method output")
# breakTest(arr)

# # illustrate continue 
# print("continue method output")
# continueTest(arr)

# # illustrate pass - Does nothing 
# passTest(arr)

# python program to test map, filter and lambda

# items = [1, 2, 3, 4, 5]

# # using map function to map the lambda operation on items 
# cubes = list(map(lambda x: x**3, items))
# print(cubes)

# # print paranthesis contains a lambda form, that is 
# # a squaring function and second paranthesis represents 
# # calling lambda
# print((lambda x: x**2)(4))

# # make function of two argumens that return their product 
# print((lambda x, y: x * y)(5,5))

# # using filter function to filter all 
# # numbers less than 5 from a list 
# number_list = range(-10,10)
# lessThanFive = list(filter(lambda x: x < 4, number_list))
# print(lessThanFive)      

# -------------------------------------------------------------------------------------
      
# code without using map, filter and lambda 

# Find the number which are odd in the list 
# and multiply them by 5 and crete a new list 

# declare a new list 
# x = [2, 3, 4, 5, 6]

# # empty list for answer 
# y = []

# # perform the operations and print the answer 
# for v in x:
#     if v % 2:
#       y += [v * 5] 
      
# print(y)

# above code with map, filter and lambda

# declare a list 
# x = [2, 3, 4, 5, 6]

# # perform the same operation as in above post 
# y = list(map(lambda v: v * 5, filter(lambda u: u % 2, x)))
# # print
# amount = 10000

# if (amount > 2999):
#     print("You are aligible to purchase Dsa Paced")

# marks = 10000
 
# a = marks / 0 

# print(a)

"""
   Here a TypeError is raised as both the datatyps are different which are 
   being added
   """
# # example TypeError 
# x = 5 
# y = "Hello"

# try:
#     z = x + y
# except TypeError:
#     print("Error: cannot add an int and a str")

# print(z)

# a = [1,2,3]

# try:
#     print("Second element = %d" %(a[1]))  
#     print("Fourth element = %d" %(a[3]))
# except:
#     print("An error occured")
#     print("mete")

# def fun(a):
#     if a < 4:
#         b = a / (a - 3)
#     print("value of b = ", b)

# try:
#     # fun(3)
#     fun(5)
# except ZeroDivisionError:
#     print("ZeroDivisionError Occured and Handled")
# except NameError:
#     print("NameError and Handled")
    
# def AbyB(a,b):
#     try:
#         c = ((a + b) / (a - b))
#     except ZeroDivisionError():
#         print("a / b result in 0")
#     else:
#         print(c)
        
# AbyB(2.0, 3.0)
# AbyB(5.0, 3.0)
    
# print("hello")

# import sys
# print(sys.version)

# if(5 > 6):
#     print("fşve is greater than two")
#     x = 0
# else:
#     print("No")

# if 5 > 2:
#      print("five is greater than two")
#      print("five is greater than two")

# x = 5
# y = "Hello world"

# print(x)
# print(y)

# # This is a comment 
# print("metehan")        # This is a comment 

# # This is a comment 
# # written in 
# # more than just one line 

# """
#     this is a comment 
#     written in 
#     more than just one line 
# """

# print("ldmflkdsmv")

# x = 8           # x is of type int
# x = "dşvdededededededrflrfrofjeropfjıerofjrıeofjheırfjheröl"     # x is now of type string 
# print(x)

# x = str(10)  # x will be '3'
# y = int(3)  # y will be 3
# z = float(3)    # y will be 3.0

# x = 15.0
# y = "elöölf"

# print(type(x))
# print(type(y))

# x = "lfkjfıdjfd"
# # is the same as 
# x = 'ssxsxsxsxs'

# print(x)

# a = 5 
# A = 1

# # this will create two variables
# # python is a case-sensitive language 
# # A will not overwrite a

# print(a)
# print(A)

# myvar = "John"
# my_var = "John"
# _my_var = "John"
# myVar = "John"
# MYVAR = "John"
# myvar2 = "John"

# myvar = "John"
# my_varvar = "John"
# myvar = "John"

# myVariableName = "deffrofrfo"

# # Camel case
# print(myVariableName)

# x, y, z = "ddfdf", "dfrgrg", "yhy"

# print(x)
# print(y)
# print(z)

# z = y = z = "mkhtkhmkhmtykhyt25222"

# print(x)
# print(y)
# print(z)

# x = "python is awesome"
# print(x)

# x = "python"
# y = " is"
# z = " awesome"

# print(x,y,z)

# print(x + y + z)

# x = 7
# y = 4

# print(x + y)

# x = 3
# y = "dcdf"

# print(x, y)

# #------------------------------------------------------------------------------
# # x = "awesome4"

# # def myfunc():
# #     x = "fantastic4"
# #     print("python is " + x)
    
# # myfunc()
# # print("python is " + x)

# # def myfunc():
# #     global x
# #     x = "fantastic"                 # 
   
# #     print("dedede " + x)

# # myfunc()
# # print("python is " + x )

# # print("ddöeldöeldöeldöeldöel")

# # def myfunc():
# #     global x
# #     x = "mete"

# # myfunc()
# # print("me " + x)

# # x = "awesome"

# # def myfunc():
# #     global x
# #     x = "fantastic"
# #     x = "poo"
    
# # myfunc()
# # print("python is " + x)

# # x = 5
# # print(type(x))

# # y = 1.0
# # print(type(y))

# # z = "ddödcdc"
# print(type(z))
# """
#             these are python data type
# """


# x = "helllo"
# print(x)
# print(type(x))

# x = 20
# print(x)
# print(type(x))

# x = 20.55
# print(x)
# print(type(x))

# x = 1j
# print(x)
# print(type(x))

# x = ["apple", "banana", "chery"]    # list
# y = ["mete", "kdsf", "lfrlfmrl"]    # list
# z = ["mete", "çdşfçr", "çlöflrfölrförlförlförlfö"]  # list
# print(x)
# print(type(x))

# x = ("apple", "banana", "chery")   # tuple
# x = ("sws", "frfr", "lkıkkfjghbf") # tuple 
# x = ("fölförf", "şförlf", "çşrflrmg")   # tuple
# print(x)                           # tuple                 
# print(type(x))                     # tuple 

# x = range(1000) 
# print(x)
# print(type(x))

# x = {"name" : "john" , "age" : 52}  # dict
# y = {"name" : "mete" , "age" : 100} # dict 
# z = {"name" : "aslan" , "age" : 15, "surname" : "han"} # dict   
# print(x)
# print(type(x))
# print(y)
# print(type(y))
# print(z)
# print(type(z))

# x = {"apple", "banana", "chery"}   # set
# y = {"sldölsd", "lödlf", "ldcödlcm"}    #set 
# s = {"sercan", "selam", "dşcödlcd"}     # set

# print(x)
# print(type(x))
# print(y)
# print(type(y))

# x = frozenset({"apple", "banana", "chery"})   # frozenset
# print(x)
# print(type(x))

# y = frozenset({"mede", "lkfr", "lkfv"})       # frozenset
  
# print(y)
# print(type(y))

# x = True 
# print(x)
# print(type(x))

# y = False  
# print(y)
# print(type(y))

# x = b"hello"
# y = b"mete"
# print(x)
# print(type(x))
  
# print(y)
# print(type(y))

# x = b"metegabb"
# print(x)
# print(type(x))

# x = bytearray(9)
# print(x)
# print(type(x))

# y = bytearray(100)
# print(y)
# print(type(y))

# g = bytearray(2)
# print(g)
# print(type(g))


# x = memoryview(bytes(5))
# print(x)
# print(type(x))

# x = memoryview(bytes(10))
# print(x)
# print(type(x))

# x = None
# print(x)
# print(type(x))

# setting the specific data type

# x = str("hello")
# print(x)
# print(type(x))

# x = int(10)
# print(x)
# print(type(x))

# x = float(1.0)
# print(x)
# print(type(x))

# x = complex(5j)
# print(x)
# print(type(x)) 


# x = list(("apple", "banana", "cherru"))
# print(x)
# print(type(x))

# x = tuple(("apple", "banana", "cherry"))
# print(x)
# print(type(x))

# x = range(3)
# print(x)
# print(type(x))

# x = dict(name = "John", age = 52)
# print(x)
# print(type(x))

# x = set(("apple", "hello", "delammmm"))
# print(x)
# print(type(x))

# x = frozenset(("apple", "banana", "128526"))
# print(x)
# print(type(x))


# x = bool(0)
# print(x)
# print(type(x))


# x = bytearray(5)
# print(x)
# print(type(x))
 


# x = memoryview(bytes(5))
# print(x)
# print(type(x))

# x = 1    # int
# y = 2.5  # float
# z = 1j   # complex

# print(type(x))
# print(type(y))
# # print(type(z))

# # x = 1
# # y = 25165165151515161516151
# # z = -3256855

# # print(type(x))
# # print(type(y))
# # print(type(z))

# # x = 1.10
# # y = 1.0 
# # z = -35.59

# # print(type(x))
# # print(type(y))
# # print(type(z))



# # print(type(x))
# # print(type(y))
# # print(type(z)) 

# # x =  3 + 5j

# # y = 5j
# # z = -5j
# # print(type(x))
# # print(type(y))
# # print(type(z))

# # tr = 15 - 58j
# # print(tr)
# # print(type(tr))

# x = 1           # int
# y = 2.8         # float
# z = 1j          # complex    
# t = 2           # int        

# # convert from int from float 
# a = float(x)

# # convert from float to int
# b = int(y)

# # convert from int to complex
# c = complex(x)

# # convert from int to complex
# d = complex(t)          # 2 + 0j

# # # convert from complex to int 
# # e = int(z)


# print(a)
# print(b)
# print(c)
# print(d)

# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))

# import random 
# print(random.randrange(1,10000))
# print(random.randrange(2,9000))
# print(random.randrange(300,15000))
# print(random.randrange(500,9823))
# print(random.randrange(150,12000))
# print(random.randrange(152,98632))
# print(random.randrange(856,789654))
# print(random.randrange(789,56685))
# print(random.randrange(589,5262332))
# print(random.randrange(10,125))


# # typecasting 

# x = int(1)
# y = int(2.8)
# z = int("3")

# print(x)
# print(y)
# print(z)

# x = float(1)                    
# y = float(2.8)
# z = float("3")
# w = float("4.2")

# print(x)
# print(y)
# print(z)
# print(w)

# x = str("s1")
# y = str(2)
# z = str(3.0)

# print(x)
# print(y)
# print(z)

# # "hello" is the same as 'hello'

# print("mete")
# print("fgt")

# print("it is alright")
# print("he is called 'mete'")
# print('he is called "aslan"')

# a = "hello "
# print(a)

# a = """Lorem ipsum dolor sit amet,
# consectetur adipiscing elit,
# sed do eiusmod tempor incididunt
# ut labore et dolore magna aliqua."""
       
# print(a)

# mete = """Metehan
# GENCER
# is 
# an 
# Embedded 
# System 
# Engineer."""

# print(mete)

# a = '''Lorem ipsum dolor sit amet,
# consectetur adipiscing elit,
# sed do eiusmod tempor incididunt
# ut labore et dolore magna aliqua.'''

# print(a)

# a = "Hello, World"
# print(a[0])
# print(a[1])
# print(a[2])
# print(a[3])
# print(a[4])
# print(a[5])
# print(a[6])
# print(a[7])
# print(a[8])
# print(a[9])
# print(a[10])
# print(a[11])

# for x in "banana":
#     print(x)

# for m in "Mete":
#     print(m)

# for te in "MEE":
#     print(te)

# for tr in "METEHAN gencer is an embedded system engineer":
#     print(tr)
#     print("mete")
#     print("weee")

# a = "hello world"
# print(len(a))

# m = "metehan gençer is an embedded system engineer"
# print(len(m))

# t = len(m)
# print(t)

# r = "mer"
# print(len(r))

# txt = "The best things in life are free!"
# print("freee" in txt)
# print(" " in txt)
# print("best" in txt)
# print("fdlfdf" in txt)

# txt = "The best things in life are free"

# if "expensive" not in txt:
#     print("No, 'expensive' is NOT present")

# message = "MEtehan GENCER is an Embedded System Engineer"

# if "iss" not in message:
#     print("your message is:", message)
#     print("your test is not present in the message")
# else:
#     print("YOUR MESSAGE IS: ", message)
#     print("your text is present in the message")

# b = "hello, world"
# print(b[0:12])

# print(b[:5])
# print(b[:4])
# print(b[5:])
# print(b[-5:-2])

# a = "Hello, World"
# print(a.upper())

# A = "METEHAN GENCER"
# print(A.lower())

# # a = "                         Hello, World"
# print(a.strip())        # returns "hello, world"
# print(a)

# print(a.replace("H", "J"))

# text = "Metehan GENCER"
# print(text.replace("M", "l"))
# print(text.replace("E", "p"))
# print(text)

# message = "Metehan GENCER is an Embedded System Engineer"
# print(message.replace("i", "K"))
# print(message.replace("e", "ĞĞ"))

# a = "Hello, World"
# print(a.split(","))

# textMessage = "Metehan, gencer,is, an, embedded, system, engineer"
# print(textMessage.split(","))

# textMessage = "Meteha - gencer - is - an - embedded - sytem - engineer"
# print(textMessage.split("-"))

# # String Concatenation 
# a = "Hello"
# b = "world"
# c = a + b
# print(c)

# name = "Metehan"
# surname = " GENCER"

# stringConcatenation = name + surname
# print(stringConcatenation)

# sensor1 = "ready"
# sensor2 = "All right"

# totalValue = sensor1 + sensor2
# print(totalValue)

# a = "Hello"
# b = "world"

# c = a + "                " + b
 
# print(c)

# name = "nevar la"
# sur = "kelalaşa"

# nam = name + " " + sur 

# print(nam)

# """ f-string 
#     To specify a string as an f-string, simply put an 
#     f in front of the string literal, an add curly brackets 
#     {} as placeholder for variable and other operations
# """

# age = 46
# txt = f"My Name is Metehan, I am {age}"
# print(txt)

# year = 100
# txt = f"Metehan is the best Engineer in the {year} world"
# print(txt)

# number1 = 125
# number2 = 100

# text = f"my name is mete {number1} {number2}"  
# print(text)

# """
#     Placeholder can contain vareiablesi operators, functions, and modifiers to format teh value
# """

# price = 552
# txt = f"the price is {price} dollars"
# print(txt)

# newValue = 15
# message = f"the new value is {newValue}"
# print(message)

# price = 59
# txt = f"The price is {price:.2f} dollars"
# print(txt)

# newPrice = 1000
# newText = f"The new Price is {newPrice:.4f} dollars"
# print(newText)

# txt = f"The price is {20 * 59} dollars"
# print(txt)

# print( 20 * 59 )

# newValue = f"The new values added {100 + 110} the new values here"


# print(newValue)

# txt = "We are the so-called  \"Vikings\"  from the north"
# print(txt)

# new = "We are love Python \"and a new languages\" from new software area"
# print(new)

# txt = "It\'s alright"
# print(txt)

# new = "Metehan\'s new software language"
# print(new)

# txt = "Ahmet\'s apple"
# print(txt)

# # This is an escaspe character "\"

# variable = "The woman\'s new skirt"
# print(variable)

# txt = "This will insert one \\ (backslash)."
# print(txt)

# newMEssage = "This will become so good practice \\"
# print(newMEssage)

# newMessageForPractice = " \\ \\ \\ \\ \\"
# print(newMessageForPractice)

# txt = "Hello\nMetehan"
# print(txt)

# # new = "MEtehan\nGENCER\nis\nan\nEmbedded\nsystem\nEngineer"
# # print(new)


# # txt = "Hello\rWorld"
# # print(txt)

# print("Metehan\r GENCERSelam")

# txt = "Hello\t\t\t\t\t\t\t\tWorld"
# print(txt)


# # This example erases one character (backspace):
# txt = "Hello \b\b\b\bWorld"
# print(txt)

# # A backslash followed by three integers will result in a octal value
# txt = "\110\145\154\154\110"
# print(txt)

# # A backslash followed by an 'x' and a number represents a hex value 
# txt = "\x48\x65\x6c\x6c\x6f"
# print(txt)

# txt = "hello, and welcome to my world"
# x = txt.capitalize()
# print(x)

# new = "my name is metehan"
# v = new.capitalize()
# print(v)

# txt = "python is fun"
# x = txt.capitalize()
# print(x)

# txt = "36 is my age"
# x = txt.capitalize()
# print(x)

# txt = "Hello, And Welcome Tp My World"
# x = txt.casefold()

# print(x)

# txt = "banana"
# x = txt.center(40)
# print(x)

# x = txt.center(20, "T")
# print(x)

# myNew = "metehan"
# x = myNew.center(20, "S")
# print(x)

# txt = "apple I loappleve appappleles,apple apple are my favorite fruit"
# x = txt.count("apple")
# print(x)

# txt = "metehan metehan, metehan, metehan, metehan"
# x = txt.count("metehan")
# print(x)

# txt = "I love apples, apple are mt favorite fruit"
# x = txt.count("apple", 6, 24)
# print(x)


# # x = txt.encode()
# # print(x)

# # print(txt.encode(encoding="ascii",errors="backslashreplace"))
# # print(txt.encode(encoding="ascii",errors="ignore"))
# # print(txt.encode(encoding="ascii",errors="namereplace"))
# # print(txt.encode(encoding="ascii",errors="replace"))
# # print(txt.encode(encoding="ascii",errors="xmlcharrefreplace"))
 
# txt = "My name is Ståle"

# print(txt.encode(encoding="ascii",errors="backslashreplace"))
# print(txt.encode(encoding="ascii",errors="ignore"))

# txt = "Hello, welcome to my world?"
# x = txt.endswith(".")
# print(x)




# txt = "Hello, welcome to my world."

# # x = txt.endswith("my world.")
# # y = txt.endswith("welcome to my world.")
# # print(x)
# # print(y)

# # x = txt.endswith("Hello", 0, 5)
# # print(x)

# # txt = "H\te\tl\tl\to"
# # x = txt.expandtabs(5)
# # print(x)

# x = txt.find("mete")
# print(x)

# x = txt.find("o")
# print(x*5)

# x = txt.find("o", 0, 10)
# print(x)

# print(txt.find("q"))
# # print(txt.index("q"))

# txt = "For only {price:.2f} dollars"
# print(txt.format(price = 49))

# message = "My name is Metehan GENCER {special:.2f} loves python and coding"
# print(message.format(special = 100))

# messageNew = "My name is mete and I love money, I want to earn a lot of money My goal is {price:.3f} billion dollars"
# print(messageNew.format(price = 150))

# newText = "I love money, And I love {price:.5f} billion dollars"
# print(newText.format(price = 200))

# # named indexes:
# txt1 = "my name is {fname}, I'm {age}".format(fname = "Mete", age = 31)

# # numbered indexes: 
# txt2 = "My name is {0}, I'm {1}".format("Mete", "31")

# # empty placeholders:
# txt3 = "My name is {}, I'm {}".format("Mete", 31)

# print(txt1)
# print(txt2)
# print(txt3)

# # To demonstrate, we insert the number 8 to set the available space for the 
# # value to 8 characters

# # Use "<" to left-align the value:
# # Use "^" to center-align the value:

# txt = "We have {:^8} chickens"
# print(txt.format(49))

# # Use "=" to place the plus/minus sign at the left most position:
# txt = "The temperature is {:=8} degrees celsius"
# print(txt.format(-5))

# txt = "The temperature is between {:+} and {:+} degrees celsius"
# print(txt.format(-3,7))

# txt = "My height is between {:+} and {:+} values"
# print(txt.format(-100,200) )


# x = "Metehan GENCER"
# print(len(x))

# print(10 > 9)
# print(10 == 9)
# print(10 < 9)

# a = 20
# b = 33

# if b > a:
#     print("b is greater than a")
# else:
#     print("b is not greater than a")

# c = 100
# d = 220

# if c < d:
#     print("c is not greater than d")
# else:
#     print("c is greater than d")

# print(bool("Hello"))
# print(bool(15))
# print(bool(0))


# x = "hello"
# y = 0

# print(bool(x))
# print(bool(y))

# print(bool("abc"))
# print(bool(123))
# print(bool(["apple", "cherry", "banana"]))
# print(bool(False))
# print(bool(None))
# print(bool(0))
# print(bool(""))
# print(bool(()))
# print(bool([]))
# print(bool({}))

# class myclass():
#     def __len__(self):
#         return 0

# myobj = myclass()
# print(bool(myobj))

# def myFunction():
#     return False

# print(myFunction())

# def myFunction():
#     return True

# if myFunction():
#     print("yes")
# else:
#     print("nooooo")

# def myFunctionNew():
#     return False 

# if myFunctionNew():
#     print("MEte")
# else:
#     print("gencer")

# x =  1.0 
# print(isinstance(x, float))

# floatValue = 2.8
# print(isinstance(floatValue, float))

# intValue = 100
# print(isinstance(intValue, int))

# strValue = "Metehan GENCER is an Embedded System Engineer"
# print(isinstance(strValue, str))

# floatValue = 10.0
# print(isinstance(floatValue, int))

# intValue = 100
# print(isinstance(intValue, float))

# strValue = "Hello Python"
# print(isinstance(strValue, int))

# print(10 + 5)

# x = 25
# y = 10

# print(x % y)

# # exponential 
# x = 2 
# y = 5 
# print(x ** y)   # same as 2*2*2*2*2

# x = 10
# y = 2
# print(y ** x)

# x = 15
# y = 2 
# print(x // y)   # floor division
 
# # The floor division // rounds the result down to the nearest whole number 
# x = 100
# y = 30
# print(x // y)

# x = 1600
# y = 800
# print(x // y)

# m = 5
# print(m)

# print(x := 450)

# x = 5
# print(not(x > 3 or x < 10))

# # returns false because not is used to reverse the result 

# x = ["apple", "banana"]
# y = ["apple", "banana"]

# z = x

# print(x is not z)

# # Returns False because z is the same object as x

# print(x is not y)

# # returns True because x is not the same object as y, even if they have the same content

# print(x != y)

# # To demonstrate the difference between "is not" and "!=": this comparision returns False because x is equal to y 

# x = ["apple", "banan"]
# print("banana" in x)

# # returns True because a sequence with the value "banana" is in the list 

# x = ["apple", "banana"]
    
# print("mete" not in x)

# # returns true because a sequence w,th the value "pineapple" is not in the list  

# values = ["metehan", "gencer"]
# print("me" not in values)

# print(8 >> 2)


# paranthesis have the highest precedence, and need to be evaluated first
# Exponentiation has higher precedence than subtraction, and needs to be evaluated first 
# Bitwise NOT has higher precedence than addition, and needs to be evaluated first
# Multiplication has higher precedence than addition, and needs to be evaluated first
# Subtraction has a lower precedence than multiplication, and we need to calculate the multiplication first
# Bitwise right shift has a lower precedence than subraction, and we need to calculate the subtraction first 

# print(8 >> 4 - 2)
# # print(100 - 5 * 3)
# # print(100 + 5 * 3)
# # print(100 + ~3)
# print(100 - 3 ** 3)
# print(100 + 5 * 3)

# Bitwise AND has a lower precedence than addition, and we need to calculate the addition first
# Bitwise XOR has a lower precedence than addition,  and we need to calculate the addition first

# print(6 | 2 + 1)
# print(6 & 2 + 1)
# print(5 == 4 + 1)
# print(not (5 == 5))
# print(not (5 !=  5))

# print(1 or 0 and 0)
# # the and operator has a higher precedence than or, and we need to calculate the and expression first

# print(4 or 5 + 20 or 8)
# # the or operator has a lower precedence than addition, and wee need to calculate the addition first 
# print(True and True)

# print(5+4-7+3)

# mylist = ["apple", "banana", "cherry"]
# print(mylist)

# thisList = ["apple", "banana", "cherry", "apple", "cherry"]
# print(thisList)

# thisListNew = ["apple", "banana", "cherry"]
# print(len(thisListNew))
# print(len(thisList))

# list1 = ["apple", "banana", "cherry"]
# list2 = [1, 5, 7, 9, 8]
# list3 = [True, False, True]

# print(list1)
# print(list2)
# print(list3)

# list4 = ["Metehan", "gencer", "embedded system engineer"]
# print(list4)
# print(len(list4))

# list1 = ["abc", 34, True, 40, "male"]
# print(list1)
# print(len(list1))

# print(type(list1))

# thislist = list(("apple", "banana", "cherry"))      # note the double round-crackets
# print(thislist)

# thisMyNewList = list(("metehan", "gencer"))
# print(thisMyNewList)
# print(len(thisMyNewList))

# thisList = ["apple", "banana", "cherry"]
# print(thisList[-1])
# print(thisList[-3])
# print(thisList[-2])

# thisList = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
# print(thisList[2:5])
# print(thisList[4:6])
# # print(thisList[:5])
# print(thisList[2:])
# print(thisList[3:])
# print(thisList[-7:-4])

# if "apple" in thisList:
# print("Yes, 'apple' is in the fruits list")

# if "banana" in thisList:
#     print("yes, 'banana' is in the fruits list")

# if "cherry" in thisList:
#     print("Yes, 'cherry' is in the fruits list")


thisList = ["apple", "banana", "cherry"]

# if "orange" in thisList:
#     print("yes, orange is in the fruits list")
# else:
#     print("No, orange is not in the fruits lists")

# thisList[1] = "blackcurrant"
# print(thisList)
# thisList[0] = "Mete"
# print(thisList)

# thisList = ["apple", "banana", "cherry", "orange", "kivi", "mango"]

# thisList[1:3] = [ "blackcurrant", "watermelon" ]
# print(thisList)

# thisList[0:2] = ["metehan", "gencer"]
# print(thisList)

# thisList = ["apple", "banana", "cherry"]
# thisList[1:3] = ["watermelon", "mete"]
# print(thisList)

# thisList = ["apple", "banana", "cherry"]
# thisList.insert(2, "watermelon")
# print(thisList)
# thisList.insert(3, "mete")
# print(thisList)
# thisList.insert(0, "orange")
# print(thisList)

# thisList = ["apple", "banana", "cherry"]

# thisList.append("orange")
# print(thisList)
# thisList.append("Mete")
# thisList.append("gencer")
# thisList.append("Heelo")
# print(thisList)
 
# thisList.insert(1, "orange")
# print(thisList)
# thisList.insert(0, "mete")
# print(thisList)

# thisList = ["apple", "banana", "cherry"]
# tropical = ["mango", "pineapple", "papaya"]
# thisList.extend(tropical)
# print(thisList)

# myname = ["metehan", "genecer", "hello", "I have been learning Python"]
# thisList.extend(myname)

# print(thisList)

# thisList = ["apple", "banana", "cherry"]
# thistuple = ("kiwi", "arange")
# thisList.extend(thistuple)

# print(thisList)

# thisList = ["apple", "banana", "cherry"]
# thisList.remove("banana")
# print(thisList)
# thisList.remove("cherry")
# print(thisList)

# thisList = ["apple", "banana", "cherry", "banana", "kiwi"]
# thisList.remove("banana")
# print(thisList)
# thisList.remove("apple")
# print(thisList)

# thisList = ["apple", "banama", "cherry"]
# thisList.pop(1) 
# print(thisList)
# thisList.pop(0)
# print(thisList)
# thisList.pop()
# # print(thisList)

# thisList = ["apple", "banama", "cherry"]
# # thisList.pop()
# # print(thisList)

# del thisList[0]
# print(thisList)

# del thisList[1]
# print(thisList)

# del thisList[0]
# print(thisList)

# thisList = ["apple", "banana", "cherry", "mete", "gencer"]
# del thisList
# # print(thisList)  # This will cause an error because you have succesfully deleted thislist

# thisListMy = ["mete", "gencer"]
# del thisListMy 
 
# thislist = ["apple", "banana", "cherry"]
# print(thislist)
# thislist.clear()
# print(thislist)

# # print all item in the list, one by one
# thisList = ["apple", "banana", "cherry"]
# for x in thisList:
#     print(x)

# thisIsMyList = ["metehan", "gencer", "engineer"]
# for x in thisIsMyList:
#     print(x)



# newlist = [ "apple", "bananam", "hangry"]
# for m in newlist:
#     print(m)

# thisList = ["apple", "banana", "cherry"]
# for i in range(len(thisList)):
#     print(thisList[i])

# thisismylist = ["my name is Metehan", "here are good practices", 100, 100.85]
# for i in range(len(thisismylist)):
#     print(thisismylist[i])

# nreList = ["banana", "apple", "metehan", "gencer", 100, 100.856, "Metehan", "I love cofing"]
# for i in range(len(nreList)):
#     print(nreList[i])


# mylis = ["apple", "banana", "mete"]
# for i in range(len(mylis)):
#     print(mylis[i])

# thisList = ["apple", "banana", "cherry"]
# i = 0
# while i < len(thisList):
#     print(thisList[i])
#     i = i + 1

# mylist = ["apple", "banana", "cherry"]
# m = 0 
# while m < len(mylist):
#     print(mylist[m])
#     m += 1

# my = ["metehan", "gencer"]
# t = 0
# while t < len(my):
#     print(my[t])
#     t += 1

# thisList = ["apple", "banana", "cherry"]
# [print(x) for x in thisList]

# mtlist = ["metehan", "gencer", "hello"]
# [print(x) for x in mtlist]

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
# newlist = []

# for x in fruits:
#     if "a" in x:
#         newlist.append(x)
        
# print(newlist)

# names = ["ahmet", "mehmet", "mete", "aslı"]
# newlist = []

# # for i in names:
# #     if "a" in i:
# #         newlist.append(i)

# # print(newlist)

# for i in names:
#     if "m" in i:
#         newlist.append(i)

# # print(newlist)

# thislist = ["apple", "banana", "mete", "han"]
# # newlist = []

# # for i in thislist:
# #     if "h" in i:
# #         newlist.append(i)
        
# # print(newlist)

# myEmptyList = []
# for i in thislist:
#     if "a" in i:
#         myEmptyList.append(i)
        
# print(myEmptyList)

# softwareLanguagesThatIKnow =  ["C / C++", "Python", "C#", "TCL"]
# softwareLanguagesThatIWantToLearn = ["ADA", "JavaScript", "Java"]
# HDLsThatIWantToLearn = ["VHDL", "Verilog", "sytemVerilog"]

# emptyListToKnow = []
# emptyListTolearn =[]
# emptyListToHDL = []

# for i in softwareLanguagesThatIKnow:
#     if "C" in i:
#         emptyListToKnow.append(i)

# for i in softwareLanguagesThatIWantToLearn:
#     if "J" in i:
#         emptyListTolearn.append(i)
        
# for i in HDLsThatIWantToLearn:
#     if "t" in i:
#         emptyListToHDL.append(i)

# print(emptyListToKnow)
# print(emptyListToHDL)
# print(emptyListTolearn)

# softwareLanguagesInTheWorld = ["C / C++", "python", "C#", "JavaScript", "Java"]

# emptyListForLanguages = []

# print(100 - 3**3)
# print(3**3)

# print(100 + ~3)
# print(~3)
# print(10 - ~3) 

# print(8 >> 4 - 2)

# print(5 == 4 + 1)


# The logical NOT operator has a lower precedence than "like" comparision, and
# we need to calculate the comparision first 



# print(not (5 == 5))
# print(not (5 != 5))
# print(1 or 2  and 3)
# print(4 or 5 + 10 or 8)
# print(4 or 15 or 8)
# print(5 + 4  - 7  + 3)

# newlist = []

# for x in fruits:
#     if "e" in x:
#         newlist.append(x)
        
# # print(newlist)

# newlist = [x for x in fruits if "a" in x]
# print(newlist)

# newlist = [x for x in fruits if x != "kiwi"]
# print(newlist)

# newlist = [x for x in fruits]

# print(newlist)

# newlist = [x for x in range(10)]
# print(newlist)

# newlist_Mete = [x+1 for x in range(100)]
# print(newlist_Mete)

# newlist = [x for x in range(100) if x < 50]
# print(newlist)


# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]    # list
# # newlist = [x.lower() for x in fruits]
# # print(newlist)

# # mete = ["mete", "han", "nasılsın"]
# # newlist = [x.upper() for x in mete]
# # print(mete)
# # print(newlist)

# newlist = [x if x != "banana" else "orange" for x in fruits]
# newNewlist = [x if x != "kiwi" else "metehan" for x in fruits]
# print(newlist)
# print(newNewlist)

# thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
# thislist.sort()
# print(thislist)

# thislist = ["b", "t", "a", "d", "c"]
# thislist.sort()
# print(thislist)

# thisList = [100, 50, 65, 82, 23]
# thisList.sort()
# print(thisList)

# thisList = [9,8,7,6,5,4,3,2,1]
# thisList.sort()
# print(thisList)

# thisList = ["orange", "mango", "kiwi", "pineapple", "banana"]
# thisList.sort(reverse = True)
# print(thisList)

# thisList = [1,2,3,4,5,6,7,8,9,10]
# thisList.sort(reverse= True)
# print(thisList)

# thisList = ["a", "b", "c", "d", "e", "f"]
# thisList.sort(reverse= True)
# print(thisList)

# thisList = [100, 500, 155, 5214, 1253]
# thisList.sort()
# # thisList.sort(reverse= True)
# print(thisList)


# sort the list based on how close the number is to 50
# def myFunction(n):
#     return abs(n - 50)

# thisList = [100, 50, 65, 82, 23]
# thisList.sort(key = myFunction)
# print(thisList)

# thisList = ["banana", "orange", "kivi", "cherry"]
# thisList.sort()
# print(thisList)

# thisList = ["banana", "Orange", "Kiwi", "cherry"]
 
# thisList.reverse()

# print(thisList)

# thisList = ["apple", "banana", "cherry"]
# mylist = thisList.copy()
# print(mylist)

# thisList = ["mete", "motor", "loor"]
# mylist = thisList.copy()
# print(mylist)

# thisIsList = ["Metehan",    "gender", "örtm"]
# myNewList = thisIsList.copy()
# print(myNewList)

# thisIsList = ["apple", "banana", "cherry"]
# mylist = list(thisIsList)
# print(mylist)

# mete = ["mete", "han", "gencer"]
# mt = list(mete)
# print(mt)

# thisList = ["apple", "banana", "cherry"]
# mylist = thisList[:]
# print(mylist)

# mtlis = ["kell", "mell", "poli"]
# mylist = mtlis[:]
# print(mylist)

# list1 = ["a", "b", "c"]
# list2 = [1, 2, 3]

# for x in list2:
#     list1.append(x)
    
# print(list1)


# # list3 = list1 + list2

# # print(list3)

# # me = ["d", "e", "l", "i"]
# # te = [10, 20, 30, 40]

# # han = me + te
# # print(han)

# mete = ["Me", "te", "han", "gencer"]
# han = [10, 20, 30, 40, 50]

# for x in han:
#     mete.append(x)

# print(mete)

# list1 = ["a", "b", "c"]
# list2 = [1, 2, 3]

# list1.extend(list2)

# print(list1)

# mr = ["10", "20","30", "metehan"]
# te = ["lan olumlan", "10", "52", 15, 85,41]

# mr.extend(te)

# print(mr)

# fruits =  ["apple", "banana", "cherry"]
# fruits.append("orange")
# fruits.append("mete")
# print(fruits)

# a = ["apple", "banana", "cherry"]
# b = ["ford", "bmw", "volvo"]
# a.append(b)

# print(a)

# x = ["10","52"]
# y = ["mete", "han"]

# x.append(y)
# print(x)

# y.append(x)
# print(y)

# fruits = ["apple", "banana", "cherry", "orange"]
# fruits.clear()
# print(fruits)

# mete = ["öm","jıu"]
# print(mete)

# mete.clear()
# print(mete)

# fruits = ["apple", "banana", "cherry", "orange"]
# x = fruits.copy()
# print(x)

# x = fruits.count("apple")
# print(x)

# points = [1,4,2,9,7,8,9,3,1,99999]
# x = points.count(9)
# print(x)

# fruits = ["banana", "apple", "cherry"]
# points = (1,4,5,9)
# fruits.extend(points)
# print(fruits)

# # cars = ["ford", "bmw", "volvo"]
# # fruits.extend(cars)
# # print(fruits)

# cars = ["volvo", "TOGG", "mustsng"]
# points = (15,85,96,79,100)
# cars.extend(points)
# print(cars)

# fruits = ["apple", "banana", "cherry"]
# cars = ['ford', 'bmw', 'volvo']
# fruits.extend(cars)
# print(fruits)

# fruits = ["apple", "banana", "cherry", "mete"]

# for x in fruits:
#     print(fruits.index(x))

# fruits = [4, 55, 64, 32, 16, 32]
# x = fruits.index(32)
# print(x)

# # NOTE: index() method only returns the first occurrence of the valeu

# fruits.insert(1, "orange")
# print(fruits)
# fruits.insert(0, "mete")
# print(fruits)
# fruits.pop(1)
# print(fruits)

# fruits = ["apple", "banana", "cherry"]

#x = fruits.pop(1)
#print(x)

# fruits.remove("banana")
# print(fruits)
# fruits.remove("apple")          
# print(fruits)

# fruits.reverse()
# print(fruits)

# cars = ["ford", "bmw", "volvo","aam"]
# cars.sort()
# print(cars)


# cars.sort(reverse= True)
# print(cars)

# # A function that returns the lenght of the value:
# def myFunc(e):
#     return len(e)

# cars = ["ford", "mitsubishi", "bmw", "vw"]
# cars.sort(key= myFunc)
# print(cars)

# def myFunction(e):
#     return len(e)

# cars = ["mete", "han", "gencer", "hrmm", "seşa"]
# cars.sort(key=myFunction)
# print(cars)

# A function that returns the 'year' value:
# def myFunction(e):
#     return e['year']

# cars = [
#    {'car': 'Ford', 'year': 2005},
#    {'car': 'Mitsubishi', 'year': 2000},
#    {'car': 'BMW', 'year': 2019},
#    {'car': 'VW', 'year': 2001}
# ]

# cars.sort(key = myFunction)
# print(cars)


# # A function that the lenght of the value
# def myFunc(e):
#     return len(e)

# cars = ["z", "zz", "zzz", "zzzz"]
# cars.sort(reverse= False, key= myFunc)
# print(cars)

# mytuple = ("apple", "banana", "cherry")
# print(mytuple)

# thistuple = ("apple", "banana", "cherry", "apple", "cherry")
# print(thistuple)

# thistuple = ("apple", "banana", "cherry","d")
# print(len(thistuple))

# thistuple = ("apple",)  # This as a tuple
# print(thistuple)

# # NOT a tuple
# thistuple = ("apple")   # This is a str
# print(type(thistuple))

# tuple1 = ("apple", "banana", "cherry")
# tuple2 = (1, 5, 8, 9)
# tuple3 = (True, False, False)

# print(tuple1)
# print(tuple2)
# print(tuple3)

# tuple1 = ("abc", 34, True, 40, "male")
# print(tuple1)

# print(type(tuple1))

# mytuple = ("apple", "banana", "cherry")
# print(type(mytuple))

# thistuple = tuple(("apple", "banana", "cherry"))
# print(thistuple)

# mytuple = tuple(("mete", "han", "gencer", "ldcfdl"))
# print(mytuple)

# thistuple = ("apple", "banana", "cherry")
# print(thistuple[-1])

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango") 
# print(thistuple[-4:-1])

# thistuple = ("applgfe", "banana", "cherry")
# if "apple" in thistuple:
#     print("yes, apple is in the fruit tıple")
# else:
#     print("no")

# x = ("apple", "banana", "cherry")
# y = list(x)
# y[1] = "mete"
# y[2] = "Mete"
# y[0] = "mete"
# x = tuple(y)
# print(x)

# thistuple = ("apple", "banana", "cherry")
# print(thistuple)
# y = list(thistuple)
# y.append("Metehan")
# thistuple = tuple(y)
# print(thistuple)

# y = list(thistuple)
# y.append("selam")
# thistuple = tuple(y)
# print(thistuple)


# thistuple = ("apple", "banana", "cherry")
# y = ("orange",)
# thistuple += y
# print(thistuple)
# y = ("mete",)
# thistuple += y
# print(thistuple)
# print(type(y))

# thisTuple = ("apple", "banana", "cherry")
# y = list(thisTuple)
# y.remove("apple")
# thisTuple = tuple(y)
# print(thisTuple)

# thisTuple = ("apple", "banana", "cherry")
# del thisTuple
# # print(thisTuple)   # this will raise an error because the tuple no longer exists

# thisIsMyTuple = ("Mete",)
# del thisIsMyTuple
# print(thisIsMyTuple)

# fruits = ("apple", "banana", "cherry")
# print(fruits)

# # Unpacking a tuple
# fruits = ("apple", "banana", "cherry", "mete")

# (green, yellow, red, mete) = fruits

# print(green)
# print(yellow)
# print(red)
# print(mete)

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[-4:-1])

# thisIsList = ("apple", "banana", "cherry")
# if "apple " in thisIsList:
#     print("yes, apple is in the fruit tuple")
# else:
#     print("no")


# x = ("apple", "banana", "cherry")
# y = list(x)
# y[1] = "mete"
# x = tuple(y)
# print(x)

# thistuple = ("apple", "banana", "cherry")
# y = list(thistuple)
# y.append("metehan gencer selam nasılsın")
# thistuple = tuple(y)
# print(thistuple) 

# thisMyNewTuple = ("apple", "banana", "cherry", "metehan gençcer")

# y = list(thisMyNewTuple)

# y.append("lan nevar")

# thisMyNewTuple = tuple(y)
# print(thisMyNewTuple)

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[-4:-1])

# thistuple = ("aepple", "banana", "cherry")
# if "apple" in thistuple:
#     print("yes")
# else:
#     print("no")

# thisMyNewTuple = ("mete", "han", "gencer")
# if "metehan" in thisMyNewTuple:
#     print("yes mete is in the tuple")
# else:
#     print("no, mete is not in the tuple")

# x = ("apple", "banana", "cherry")  # tuple example 

# y = list(x)

# y[1] = "kiwi and metehan"

# x = tuple(y)

# print(x)

# y = list(x)
# y[0] = "Metehan loves Coding!!"
# x = tuple(y)
# print(x)

# y = list(x)
# y[2] = "C / C++ and Python and i love coding"
# x = tuple(y)
# print(x)

# newTuple = ("C", "C++", "I love coding")
# var = list(newTuple)
# var[2] = "Oh my god"
# newTuple = tuple(var)
# print(newTuple)

# thisTuple = ("apple", "banana", "cherry")
# y = list(thisTuple)
# y.append("Methan gencer loves Coding")
# thisTuple = tuple(y)
# print(thisTuple)

# nowThisNewTuple = ("mercedes", "audi", "bmw")
# y = list(nowThisNewTuple)
# y.append("This is cars name which are sales in thi list")
# nowThisNewTuple = tuple(y)
# # print(nowThisNewTuple)

# thisTuple = ("orange", "banana", "cherry")
# y = list(thisTuple)
# y.append("hello world how are you")
# thisTuple = tuple(y)
# print(thisTuple)

# thisTuple = ("orange", "banana", "cherry")
# y = ("orange", "sugar")
# thisTuple += y
# print(thisTuple)

# this_my_tuple = ("hello", "this is mete")
# y = ("my name is mete",)
# this_my_tuple += y
# print(this_my_tuple)

# thisTuple = ("apple", "banana", "cherry")
# y = list(thisTuple)
# y.remove("apple")
# thisTuple = tuple(y)
# print(thisTuple)

# y = list(thisTuple)
# y.remove("banana")
# thisTuple = tuple(y)
# print(thisTuple)

# thisIsMyNewTuple = ("metehan", "gencer", "hello", "nasılsın", "selam")
# y = list(thisIsMyNewTuple)
# y.remove("metehan")
# thisIsMyNewTuple = tuple(y)
# print(thisIsMyNewTuple)

# y = list(thisIsMyNewTuple)
# y.append("metehan")
# y.append("hello world")
# thisIsMyNewTuple = tuple(y)
# print(thisIsMyNewTuple)

# print("mete")
# # print("metehan gencer")

# thisTuple = ("apple", "banana","cherry")
# del thisTuple
# print(thisTuple) # This will raise an error because the tuple no longer exists

"""
    packing a Tuple
"""

# thisTuple = ("apple", "banana", "cherry")

# fruits = ("apple", "banana", )

# thistuple = ("apple", "banana", "cherry")
# for x in thistuple:
#     print(x)

# myTuple = ("bmw", "volvo", "togg")
# for m in myTuple:
#     print(m)

# thisTuple = ("apple", "banana", "cherry")
# for i in range(len(thisTuple)):
#     print(thisTuple[i])

# thisTuple = ("cars", "volvo", "metehan", "1125", 5245)
# for m in range(len(thisTuple)):
#     print(thisTuple[m])

# thisTuple = ("papaya", "house", "true", "myCat", "I love coding")
# for t in range(len(thisTuple)):
#     print(thisTuple[t])

# soThisMyTuple = ("one", "two", "theree", "fpur")
# for x in range(len(soThisMyTuple)):
#     print(soThisMyTuple[x])

# myTuple = ("apple", "banana", "cherry")
# for x in range(len(myTuple)):
#     print(myTuple[x])

# thistuple = ("apple", "bananna", "cherry")
# i = 0
# while i < len(thistuple):
#     print(thistuple[i])
#     i = i + 1

# thistuple = ("apple", "banana", "cherry")
# m = 0
# while m < len(thistuple):
#     print(thistuple[m])
#     m = m + 1 
    
# thistuple = ("apple", "banana", "cherry", "cars", "volvo", "bow", "FPGA")
# for i in range(len(thistuple)):
#     print(thistuple[i])

# thistuple = ("cars", "bananas", "fpga", "vhdl")
# i = 0 
# while i < len(thistuple):
#     print(thistuple[i])
#     i = i +1 

# tuple2 = ("a", "b", "c")
# tuple1 = (1, 2, 3)

# tuple3 = tuple1 + tuple2
# print(tuple3)

# myTuple = ("apple", "banana", "cherry")
# yourTuple = ("1", "2", "3")

# ownTuple = myTuple + yourTuple 

# print(ownTuple)

# # Join two tuple

# mete = "mete"
# han = "han"

# tuple1 = ("1", "2", "3")
# tuple2 = (mete, han)

# tuple3 =  tuple1 + tuple2
# print(tuple3)

# Multiply the fruits tuple by 2:

    
# fruits = ("apple", "banana", "cherry")
# # myTuple = fruits * 10000
# # print(myTuple)

# print(len(fruits))

# myset = {"apple", "banana", "cherry", "apple"}
# print(myset)

"""
  Set items are unchangeable, but you can remove items and add new items 
  """
# thisset = {"apple", "banana", "cherry", True, 1, 2}  
# print(thisset)

# thisset = {"apple", "banana", "cherry", False, True, 0}
# print(thisset)

# thisset = {"apple", "banana", "cherry"}
# print(len(thisset))

# value = len(thisset)
# print("Value =", value)

# set1 = {"apple", "banana", "cherry"}
# set2 = {1, 5, 6, 8, 42, 5}
# set3 = {True, False, False}
# print(set1)
# print(set2)
# print(set3)

# ## A set can contain different data types
# set1 = {"abc", 34, True, 40, "male"}
# print(set1)
# print(type(set1))

# myset = {"apple", "banana", "cherry"}
# print(type(myset))

# # using the set() constructor to make a set
# thisset = set(("apple", "banana", "cherry"))        # Note that double round-brackets
# print(thisset)

# myNewSet = {"apple", "banana", "cherry", 2, 40, True, False, 0, 1}
# print(myNewSet)
# print(type(myNewSet))

# myNewSet = set(("apple", "mete", "han"))
# print(myNewSet)

# thisset = {"apple", "banana", "cherry"}
# for x in thisset:
#     print(x)

# myset = {"mete", "han", "gencer"}
# for i in myset:
#     print(i)

# myset = set(("meteHan", "han", "gencer"))
# for i in myset:
#     print(i)

# thisset = {"apple", "bananna", "cherry"}
# print("apples" in thisset)

# print("banana" in thisset)

# thisset = {"apple", "banana", "cherry", "meteja"}
# print("meteja" in thisset)

# thisset = {"apple", "banana", "cherry"}    
# print("banana" not in thisset)

# thisSet = {"mete", "han", "gncer"}
# print("dlfmdf0" not in thisSet)

# thisset = {"apple", "banana", "cherry"}
# thisset.add("orange")
# thisset.add("mete")
# print(thisset)

# thisset = {"apple", "banana", "cherry"}
# tropical = {"pineapple", "mango", "papaya"}
# thisset.update(tropical)
# print(thisset)

# set1 = {"mete", "han", "gencer"}
# set2 = {"Loves", "coding"}
# set1.update(set2)
# print(set1)

# thisSet = {"apple", "banana", "cherry"}
# mylist = ["kiwi", "orange"]
# thisset.update(mylist)
# print(thisset)

# thisset = {"apple", "banana", "cheery"}
# thisset.remove("apple")
# print(thisset)

# thisSet = {"apple", "banana", "cherry"}
# thisSet.discard("banana")
# print(thisSet)

# thisset = {"apple", "banana", "cheery"}
# x = thisset.pop()

# print(x)
# print(thisset)

# myset = {"cars", "more", "love", "Everything is OK"}
# x = myset.pop()
# print(x)

# thisset = {"apple", "banana", "cherry"}
# thisset.clear()
# print(thisset)

# thisSet = {"mete", "han"}
# thisSet.clear()
# print(thisSet)

# # thisSet = {"applre", "banana", "cheery"}
# # del thisSet
# # print(thisSet)

# thisset = {"apple", "banana", "cherry"}
# for x in thisset:
#     print(x)

# thisMySet = {"metehan", "gencer", "slam", "VHDL", "POOL"}
# for x in thisMySet:
#     print(x)

# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}

# set3 = set1.union(set2)
# print(set3)

# set1 = {"MEtehan", "gencer"}
# set2 = {"lovers", "coding"}

# set3 = set1.union(set2)
# print(set3)

# set1 = {1, 2, 54}
# set2 = {5, 85, 96}
# set3 = set1.union(set2)
# print(set3)

# set3 = set1 | set2 
# print(set3)

# set1 = {"metehan", "gencer"}
# set2 ={"lover", "Codes"}
# set3 = set1 | set2
# print(set3)

# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}
# set3 = {"john", "elena"}
# set4 = {"apple", "banana", "cherrt"}

# mySet = set1.union(set2 | set3 | set4)
# print(mySet)

# set1 = {"ac", "bc", "cc"}
# set2 = {12, 22, 32}
# set3 = {"johssn", "esslena"}
# set4 = {"asspple", "bssanana", "chessrrt"}

# mySet = set1.union(set2 | set3 | set4)
# print(mySet)

# x = {"a", "b", "c"}     # Set
# y = (1, 2, 3)           # Tuple

# z = x.union(y)
# print(z)

# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}
# set1.update(set2)
# print(set1)

# set_mete = {"This", "is", "mete"}
# set_new = {"ok", "how are you"}
# set_mete.update(set_new)

# print(set_mete)

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1.intersection(set2)
# print(set3)

# set1 = {"mete", "linkedin", "instagram"}
# set2 = {"mete", "sdöf", "öfglög"}

# set3 = set1.intersection(set2)
# print(set3)

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}
# set3 = set1 & set2
# print(set3)

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}
# set1.intersection_update(set2)
# print(set1)

# set1 = {"apple", 1, "banana", 0, "cherry"}
# set2 = {False, "google", 1, "apple", 2, True, "banana"}
# set3 = set1.intersection(set2)
# print(set3)

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1.difference(set2)
# print(set3)

# set1 = {"apple", "banana", "cheery"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1 - set2
# print(set3)

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}
# set1.difference_update(set2
                       
#         )

# print(set1)

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}
# set3 = set1.symmetric_difference(set2)
# print(set3)

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}
# set3 = set1 ^ set2 
# print(set3)

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}
# set1.symmetric_difference_update(set2)
# print(set1)

# fruits = {"apple", "banana", "cherry"}
# x = fruits.copy()
# print(x)

# cars = {"bmw", "volvo", "togg"}
# mte = cars.copy()
# print(mte)

# x = {"apple", "banana", "cherry"}
# y = {"google", "microsoft", "facebook", "apple"}
# z = x.isdisjoint(y)

# print(z)

# x = {"apple", "banana", "cherry"}
# y = {"google", "microsoft", "apple"}
# z = x.isdisjoint(y)
# print(z)

# x = {"a", "b", "c"}
# y = {"f", "e", "d", "c", "b", "a"}
# z = x.issubset(y)
# print(z)

# x = {"a", "b", "c"}
# y = {"f", "e", "d", "c", "b"}
# z = x.issubset(y)
# print(z)

# x = {"f", "e", "d", "c", "b", "a"}
# y = {"a", "b", "c"}
# z = x.issuperset(y)
# print(z)

# fruits = {"apple", "banana", "cherry"}
# fruits.remove("apple")
# print(fruits)
# fruits.discard("bavvnana")
# print(fruits)

# thisdict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 1696
#     }

# print(thisdict["brand"])
# print(thisdict["model"])
# print(thisdict["year"])

# # Dictionary 
# thisdict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 1699
# }

# print(thisdict["brand"])
# print(thisdict["model"])
# print(thisdict["year"])

# thisNewDict = {
#     "Name": "Metehan",
#     "Surname": "GENCER",
#     "Born": "Kayseri",
#     "Univercity": "Erciyes Uni",
#     "Year": 1990
#     }

# print(thisNewDict)

# print(thisNewDict["Name"])
# print(thisNewDict["Surname"])
# print(thisNewDict["Born"])
# print(thisNewDict["Univercity"])
# print(thisNewDict["Year"])

# thisdict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 1964
#     }

# print(thisdict)

# print(len(thisdict))
# print(len(thisNewDict))

# thisNewDict = {
#     "brand": "TOGG",
#     "model": "T10x",
#     "electric": False,
#     "year": 1964,
#     "colors": ["red", "white", "blue"]  # list
#     }

# print(thisNewDict["colors"])
# print(type(thisNewDict))

# thisdict = dict(name = "Mete", age = 36, country = "Germany")
# print(thisdict)

# newDict = dict(name = "metehan", age = 36, country = "Türkiye")
# print(newDict)

# thisdict = {
#     "brand": "Ford",
#     "model": "metehann",
#     "year": 1964
#     }

# x = thisdict["model"]
# print(x)
# y = thisdict["brand"]
# z = thisdict["year"]
# print(y)
# print(z)

# x = thisdict.get("model")
# print(x)

# y = thisdict.get("brand")
# print(y)

# # Get a list of the keys
# x = thisdict.keys()
# print(x)

# cars = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 1964
# }

# x = cars.keys()

# print(x) # before the change

# cars["color"] = "white"

# print(x) # after the change

# cars["namesOfTheCArs"] = "TOOG"

# print(x)

# y = cars.keys()

# print(y)

# cars["kl"] = "sşdfmdg"

# print(y)

# d = cars["kl"]
# print(d)

# x = thisdict.values()
# print(x)
# y = cars.values()
# print(y)


# #------------------------------------------------------------------------------
# cars = {
#     "brand": "Ford",
#     "model": "Mustang", 
#     "year": 1964
# }

# x = cars.values()

# print(x)    # before change

# cars["year"] = 2020

# print(x)        # after the change

# cars["year"] = "Meteahn"

# print(x)

# print(cars.keys())

# cars["My name"] = "metehan"
# print(cars["My name"])

# cars["brand"] = "AnyBrand"
# print(cars)

# car = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 1964
# }

# x = car.values()

# print(x)    # Before the change

# car["color"] = "red"

# print(x)    # after the change
# c = car.keys()
# print("Keys: ", c)

# x = car.items()
# print(x)

# x = thisNewDict.items()
# print(x)

# #------------------------------------------------------------------------------

# car = {
# "brand": "Ford",
# "model": "Mustang",
# "year": 1964
# }

# x = car.items()

# print(x)    # Before the change

# car["year"] = 20201

# print(x)  # after the change 

# #------------------------------------------------------------------------------
# thisdict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 1694    
# }

# if "model" in thisdict:
#     print("Yes, 'model' is one of the keys in the thisdict dictionary")

# if "brand" in thisdict:
#     print("yes yes")
 
# thisdict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 1694
#     }

# thisdict["year"] = 2018

# print(thisdict.values())

# #------------------------------------------------------------------------------
# # thisdict = {
# #     "brand": "Ford",
# #     "model": "Mustang",
# #     "year": 1964
# #     }

# # thisdict.update({"year": 2020})
# # print(thisdict)
# # thisdict.update({"brand": "TOOG"})
# # print(thisdict)
# # thisdict.update({"BMW": "ref"})
# # print(thisdict)
# # thisdict.update({"model": "ANYMODEL"})
# # print(thisdict)

# # thisdict = {
# #    "brand": "Ford",
# #    "model": "Mustang",
# #    "year": 2020
# #    }

# # thisdict["color"] = "red"
# # print(thisdict)
# # thisdict["name"] = "metehan"
# # print(thisdict)

# thisdict = {
#     "brand": "ford",
#     "model": "mustang",
#     "year": 2020
#     }

# thisdict.update({"color": "blue"})
# print(thisdict)

# thisdict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 2020
#     }

# thisdict.pop("model")
# print(thisdict)
# thisdict.pop("brand")
# print(thisdict)
# thisdict.pop("year")
# print(thisdict)

# thisdict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 2020
#     }

# x = thisdict.popitem()
# print(x)
# print(thisdict)


# # The del keyword removes the item with the specified key name
# thisdict = {
#     "brand": "FOrd",
#     "model": "mustang",
#     "year": 2020
#     }

# del thisdict["model"]
# print(thisdict)
# del thisdict["year"]
# print(thisdict)
# del thisdict["brand"]
# print(thisdict)

# # del keyowrd can also delete the dictionary completely
# thisdict = {
#     "brand": "ford",
#     "model": "mustang",
#     "year": 2020 
#     }

# #del thisdict
# print(thisdict)     # this will cause an error becayse "thisdict" no longer exists
 
# # The clear() method empties the dictionary

# thisdict = {
#     "brand": "ford",
#     "model": "mustang",
#     "year": 2020
#     }

# thisdict.clear()
# print(thisdict)

# fpgaINFO = {
#     "Family": "Xilinx",
#     "Name": "XC1026",
#     "year": 2020
#     }

# # print(fpgaINFO)
# # fpgaINFO.clear()
# # print(fpgaINFO)

# # Print all key names in the dictionary, one by one 
# for x in fpgaINFO:
#     print(x)
    
# # print all values in the dictioanry, one by one 
# for x in fpgaINFO:
#     print(fpgaINFO[x])

# # You can also use the values() method to return values of a dictionary
# for x in fpgaINFO.values():
#     print(x)

# # You can use keys method to return the keys of a dictioanry
# for x in fpgaINFO.keys():
#     print(x)

# # Loop through both keys and values, by using the items() method
# for x, y in fpgaINFO.items():
#     print(x,y)

# thisdict = {
#     "Brand": "Ford",
#     "Model": "Mustang",
#     "year" : 2021
#     }

# for x, y in thisdict.items():
#     print(x, y)

# MeteName = {
#     "name": "Metehan",
#     "surname": "gencer",
#     "Born of date": 1990
#     }

# for x, y in MeteName.items():
#     print(x,y)

# # Make a copy of a dictionary with the copy method
# thisdict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 2020
#     }

# mydict = thisdict.copy()
# print(mydict)

# personInfo = {
#     "Name": "Metehan",
#     "Surname": "GENCER",
#     "Year": 1990
#     }

# mydict = personInfo.copy()
# print(mydict)

# for x , y in mydict.items():
#     print(x,y)

# # another way to make a copy is to use the built-in function dict()
# thisdict = {
#     "brand": "Ford",
#     "model": "Mustang",
#     "year": 2020
#     }

# mydict = dict(thisdict)
# print(mydict)

# # My name is metehan gencer i am 35 years old and I love Coding!!!
# thisdict = {
#     "NAme": "Metehan",
#     "surname": "hrcnert",
#     "yeaat": 2020
#     }

# mynew = dict(thisdict)

# print(thisdict)

# ## A dictionary can contain dictionaries, this called nested dictionaries:
# # Create a dictionary that contain three dictionaries

# myfamily = {
#     "child1" : {
#         "name": "emil",
#         "year": 2004
#         },
#     "child2" : {    
#         "nane": "Tobiaws",
#         "year": 2007
#         },
#     "child3" : {
#         "name": "metehan",
#         "year": 1990
#         }
# }

# print(myfamily)


# #-----------------------------------------------------------------------------------------------------------------------------------
# #------------------------------------------------------------------------------------------------------------------
# # Create three dictionaries, then create one dictionary that will contain the other three dictionaries -- NESTED DICTIONARY
# child1 = {
#     "name": "metehan",
#     "year": 2104
#     }
# child2 = {
#     "name": "Tobias",
#     "year": 2007
#     }
# child3 = {
#     "name": "Metehan",
#     "year": 1990
# }

# myfamily = {
#     "child1" : child1,
#     "child2" : child2,
#     "child3" : child3
#     }

# ## You can loop through a dictionary by using the items() method like this
# # Loop through the keys and values of all nested dictionaries 
# for x, obj in myfamily.items():
#     print(x)

#     for y in obj:
#         print(y + ':', obj[y])

# XilinxFPGA = {
#     "Brand" : "Xilinx",
#     "Name"  : "hgrt525"
#     }

# AlteraFPGA = {
#     "Brand" : "Altera",
#     "Name"  : "kluy485"
# }

# myFPGAs = {
#     "XilinxFPGA" : XilinxFPGA,
#     "AlteraFPGA" : AlteraFPGA
# }

# for x, obj in myFPGAs.items():
#     print(x)
    
#     for y in obj:
#         print(y + ':', obj[y])

# fatherINFO = {
#     "name": "Mustafa",
#     "year": 1658
#     }

# motherINFO = {
#     "name" : "Nuran",
#     "year" : 1969
#     }

# sisterINFO = {
#     "name" : "Cigdem",
#     "year" : 1563 
#     }

# myfamiliy = {
#     "fatherINFO" : fatherINFO,
#     "motherONFO" : motherINFO,
#     "sisterINFO" : sisterINFO
# }

# for x, obj in myfamiliy.items():
#     print(x)
    
#     for y in obj:
#         print(y + ':', obj[y])

# sister1 = {
#     "name" : "hale",
#     "year" : 1658
#     }

# sister2 = {
#     "name" : "gamze",
#     "year" : 2563
#     }

# mySisters = {
#     "sister1:" : sister1,
#     "sister2:" : sister2
#     }

# for x, obj in mySisters.items():
#     print(x)
    
#     for y in obj:
#         print(y + ':', obj[y])

# car = {
#        "brand" : "Ford",
#        "model" : "mustang",
#        "year"  : 1253
#        }

# x = car.copy()

# print(x)

# x = ('key1', 'key2', 'key3')

# thisdict = dict.fromkeys(x)

# print(thisdict)

# #-----------------------------------------------------------------------------
# # The fromkeys() method returns a dictionary with the specified keys and the specified value
# thisdict = {
#     "brand" : "ford",
#     "model" : "mustang",
#     "year"  : 2016
#     }

# x = ("mete", "gencer", "han")
# y = 10

# thisdict = dict.fromkeys(x, y)
# print(thisdict)

# #-----------------------------------------------------------------------------
# myFamily = {
#     "Mother" : "Nuran",
#     "Father" : "KEMAL",
#     "sister": "Cigdem"
# }
 
# x = myFamily.get("Mother")
# print(x)

# x = car.get("price", 15000)
# print(x)

# x = car.setdefault("color", "white")
# print(x)

# #----------------------------------------------------------------------------------------------------------
# # IF Statement

# a = 330
# b = 200

# if b > a:
#     print("b is greater than a")
# else:
#     print("b is not greater than a")


# ### The elif ketword is Python's way of saying "if the previous conditions were not true, then try this condition"
# a = 33
# b = 33

# if a > b:
#     print("b is greater than a")
# elif a == b:
#     print( "a and b are equal" )

# m = 100
# n = 200

# if m == n:
#     print("m and n are equal")
# elif m >= n:
#     print("m is greater than n")

# a = 200
# b = 33

# if b > a:
#     print("b is greater than a")
# elif a == b:
#     print("a and b are equal")
# else:
#     print("a is greater than b")
#     print("mete")

# a = 200
# b = 33

# if b > a:
#     print("b is greater than a")
# else:
#     print("b is not greater than a")

# if a > b: print("a is greater than b")

# a = 2
# b = 330

# print("A") if a > b else print("B")

# # one line if statement, with three conditions
# a = 430
# b = 730

# print("A") if a > b else print("=") if a == b else print("B")

# # The and keyword is a logical operator, and is used to combine conditional statements
# a = 200
# b = 33
# c = 500

# if a > b and c > a:
#     print("Both conditions are True")
# else:
#     print("Both conditions are not True")

# #-----------------------------------------------------------------------------------------------
# # OR keyword
# # The or keyword is a logical operator, and is used to combine conditional statement 

# a = 200
# b = 33
# c = 500

# if a > b or a > c:
#     print("At least one of the conditions is True")

# #------------------------------------------------------------------------------------------------
# # NOT keyword is a logical operator, and is used to reverse the result of the condition statement 

# a = 33
# b = 200

# if (not a > b):
#     print("a is NOT greater than b")

# #------------------------------------------------------------------------------------------------
# # Nested if 
# x = 11

# if x > 10:
#     print("Above ten,")
#     if x > 20:
#         print("and also above 20!")
#     else:
#         print("but not above 20.")
# else:
#     print("Meteeee")
# #-----------------------------------------------------------------------------------------------------
# a = 33
# b = 200

# if b > a:
#     pass
# else:
#     print("metejaaa")
# # --------------------------------------------------------------------------------------------------
# # Python While loop

# """
#      Python has two primitive loop commands:
   
#         while loop
#         for loop
        
#     -- The while loop
#         With the while loop we can execute a set of statements as long as condition is true
        
#     -- The for loop
#        A for loop is used for iterating over a sequence
# """

# # Print i as long as i is less than 6
# i = 1
# while i < 6:
#     print(i)
#     i += 1
    
# i = 0
# while (i <= 100):
#     print("i : ", i)
#     i += 50

# # Remember to increment i, or else the loop will continue forever
# i = 1 
# while i < 100:
#     print(i)
#     if i == 50:
#         break
#     i += 1

# ## Continue Statement: With the continue statement we can stop the current iteration, and continue with the next
# i = 0 

# while i < 100:
#     i += 1
#     if i == 10:
#         continue
#     print(i)

# # With the else statemnt we can run a block of code once when the conidition no longer is true

# i = 1
# while i < 6:
#     print(i)
#     i += 1
# else:
#     print("i is no longer less than 6")

# i = 100
# while i >= 0:
#     print(i)
#     i -= 1
# else: 
#     print("i is no longer greater than 100")

# #------------------------------------------------------------------------------
# # FOR loop
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#     print(x)

# cars = ["bmw", "ford", "TOGG", "Volvo"]
# for m in cars:
#     print(m)

# # Note: The for loop does not require an indexing variable to set beforehand

# # Loop thtough a string -- Loop through the letters şn the word "banana"
# for x in "banana":
#     print(x)

# for x in "metehan":
#     print(x)
# for x in "gencer":
#     print(x)

# ## The break statement - With the break statement we can stop the loop before it has looped through all the items 

# # exit the loop when x is "banana"
# # fruits = ["apple", "banana", "cherry"]   # list
# # for x in fruits:
# #     if x == "banana":
# #         break
# #     print(x)

# fruits = ["apple", "banana", "cherry"]   # list
# for x in fruits:
#     if x == "banana":
#         continue
#     print(x)

# # for x in range(6):
# #     print(x)

# # for x in range(100):
# #     print(x)

# # for x in range(20,31):
# #     print(x)

# for x in range(5, 31, 5):
#     print(x)

# for x in range(6):
#     print(x)
# else:
#     print("Finally finished")

# for x in range(0, 50, 5):
#     print(x)
#     if x == 25:
#         break
# else:
#     print("finally finished")

# # The else block will not be executed if the loop is stopped by a break statement 

# for x in range(6):
#     if x == 3:
#         break
#     print(x)
# else:
#     print("Finally finizhed")

# # nested loop
# # A nested loop is a loop inside a loop 
# # The inner loop will be executed one time for iteration of the outer loop

# # adj = ["red", "big", "tasty"]    # List
# # fruits = ["apple", "banana", "cherry"]


# # # this is a nested loop
# # for x in adj:
# #     for y in fruits:
# #         print(x ,y)

# adj = ["red", "blue", "white"]
# cars = ["bmw", "volvo", "ford", "TOGG"]

# for x in adj:
#     for y in cars:
#         print(x, y)

# numbers = [1, 2, 3, 4, 5]
# names = ["Metehan", "gencer"]

# for x in numbers:
#     for y in names:
#         print(x, y)

# for x in [0, 1, 2]:
#     pass
 
# """
#     A function is a clock of code which only runs when it is called
#     You can pass data, known as parameters, into a function
#     A function can return data as a result 
# """
 
# # in python a function is defined using the def keyword

# def my_function():
#     print("hello from a function")
# my_function()

# """
#     Information can be passed into function as argument 
#     Arguments are specified after the function name, inside the parenthesis.
#     You can add as many arguments as you want, just separate them eith a comma 
# """

# def my_func(fname):
#     print(fname + " GENCER")
    
# my_func("Metehan")
# my_func("Nuran")
# my_func("Kemal")

# # Arguments are often shortened to args in Python documents
# # So, fname is parameters and "Metehan" and "Nuran" vs. are an Arguments 

# """
#     Parameters or Arguments?
#     The terms parameters and arguments can be used for the same thing: information that are 
#     passed into a function 
    
#     From a function's perspective: 
#         A parameter is the variable listed inside the parenthesis in the function definition 
#         An argument is the value that is sent to the function when it is called 
# """

# def myFunc(fname, lname):
#     print(fname + " " + lname)
    
# myFunc("metehan", "gencer")

# def myFun(fname, lname):
#     print(fname + " " + lname)

# myFun("nuran", "gencer")

# # Arbitrary arguments

# # If the number of arguments is unknown, add a * before the parameter name 
# def myFunc(*kids):
#     print("the youngest child is " + kids[0])

# myFunc("mete", "tobias", "linus")

# # arbitrary arguments are aften shortened to *args in Ptyhon documents 

# # keyword arguments 
# def mtFunc(child3, child2, child1):
#     print("The youngest child is " + child3)

# mtFunc(child1 = "Emil", child2 = "Tobias", child3 = "linus")


# # # If the number of keyword arguments is unknown, add a double ** before the parameter name 
# # def myFunc(**kid):
# #     print("His last name is " + kid["lmane"])
# # myFunc(fname = "Mete", lname = "Gnecer")


# # default parameter value 
# def myFunc(country = "Türkiye"):
#     print("I am from " + country)
    
# myFunc("Sweeden")
# myFunc("India")
# myFunc()
# myFunc("Brazil")


# #--------------------------------------------------------------------------------------------
# def myFunc(food):
#     for x in food:
#         print(x)

# fruits = ["apple", "banana", "cherry"]

# myFunc(fruits)

# #-------------------------------------------------------------------------------------------
# def names(name):
#     for x in name:
#         print(x)

# name = ["metehan", "ahmet", "cüneyt"]

# names(name)

# #------------------------------------------------------------------------------------------
# # To let a function a return value, use return statement
# def myFunc(x):
#     return 5 * x

# print(myFunc(3))
# print(myFunc(5))
# print(myFunc(9))

# #←----------------------------------------------------------------------------
# # To let a function a return value, use return statement 

# def myfunction(x):
#     return x + 10 

# print(myfunction(10))

# print(myfunction(20))

# print(myfunction(30))

# print(myfunction(40))

# #---------------------------------------------------------------------------------
# def fuc():
#     pass

# fuc()
# #----------------------------------------------------------------------------------------

# def myfunc(x, /):
#     print(x)

# myfunc(3)

# #---------------------------------------------------------------------------------

# def myFunc(x):
#     print(x)

# myFunc(x = 3)
# #-------------------------------------------------------------------------------
# def myFunc(x):
#     print(x)

# myFunc(100)

# #-----------------------------------------------------------------------------
# def myFunc(a, b, /, *, c, d):
#     print(a + b + c + d)

# myFunc(5, 6, c = 7, d = 8)

# #------------------------------------------------------------------------------
# # Recursive Function

# def tri_recursion(k):
#     if(k > 0):
#         result = k + tri_recursion(k - 1)
#         print(result)
#     else:
#         result = 0
#     return result

# print("\n\nRecursion Example Results")
# tri_recursion(6)

# #-----------------------------------------------------------------------------
# ## Add 10 to argument a, and return the result 

# x = lambda a : a + 10
# print(x(1))

# y = lambda b : b * 10
# print(y(10))

# t = lambda y : y / 2.0
# print(t(10))

# ## Lambda functions can take any number of aruments
# x = lambda a, b : a * b
# print(x(5, 6))

# y = lambda a, b, c : a * b * c
# print(y(10, 10, 10))

# t = lambda a, b, c : a + b + c
# print(t(10, 10, 10))

# #------------------------------------------------------------------------------
# # Why use lambda functions
# def myFunc(n):
#     return lambda a : a * n    

# #------------------------------------------------------------------------------

# def myfunc(n):
#     return lambda a : a * n

# mydoubler = myfunc(3)

# print(mydoubler(11))

# #-----------------------------------------------------------------------------
# # Or, use the same function to make the both function, in the same program 
# # n is parameter in here, and 2 and 3 are arguments
# def myFunc(n):
#     return lambda a : a * n

# mydoubler = myFunc(2)
# mytripler = myFunc(3)

# print(mydoubler(11))
# print(mytripler(11))

# # Use lambda function when anonymous function is required for a short period of time 

# #------------------------------------
# # Arrays in Python

# # Arrays are used to store multiple values in one single variable - Create an array containing car names 
# cars = ["ford", "volvo", "bmw"]
# print(cars)

# x = cars[0]
# print(x)

# cars[0] = "Toyota"
# print(cars[0])

# x = len(cars)
# print(x)
# print(len(cars))

# for x in cars:
#     print(x)

# names = ["mete", "gencer", "hello Python"]
# for x in names:
#     print(x)

# # You can use the append() meyhod to add an element to an array 
# cars.append("Honda")
# cars.append("TOOG")
# for x in cars: 
#     print(x)

# # You can use the pop() method to remove an element frım the array
# cars.pop(0)
# for x in cars:
#     print(x)

# # You can also use the remove() method to remove an element from the array
# cars.remove("TOOG")
# for x in cars:
#     print(x)

# fruits = ["apple", "cherry", "banana", "cherry"]
# x = fruits.count("cherry")
# print(x)

# fruits = ["apple", "banana", "cherry"]
# # points = (1, 4, 5, 9)
# # fruits.extend(points)
# print(fruits)
# fruits.reverse()
# print(fruits)

# fruits.sort()
# print(fruits)

# #-----------------------------------------------------------------------------
# # OOP 
# # Python Classes and Objects
# # PYTHON IS AN OBJECT ORIENTED PROGRAMMING LANGUAGE

# # Create Class - Create a Class named MyClass, with a property named x
# class MyClass:
#     x = 5 
    
# print(MyClass())

# # Now we can use class named MyClass to create objects
# p1 = MyClass()
# print(  p1.x)

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
        
# p1 = Person("Mete", 36)

# print(p1.name)
# print(p1.age)

# # The __init__() function is called automatically every time the class is being 
# # used to create a new object

# # class Person:
# #     def __init__(self, name, age):
# #         self.name = name
# #         self.age = age
        
# # p1 = Person("Metehan", 110)

# # print(p1.name)
# # print(p1.age)

# # class Person:
# #     def __init__(self, name, age):
# #         self.name = name 
# #         self.age = age
        
# # p1 = Person("MEte", 110)

# # print(p1)

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
        
#     def __str__(self):
#         return f"{self.name}({self.age})"

# p1 = Person("Mete", 110)

# print(p1)

# #------------------------------------------------------------------------------
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
        
#     def myFunc(self):
#         print("Hello My name is " + self.name)
        
# p1 = Person("metehan gencer", 110)
# p1.myFunc()

# #------------------------------------------------------------------------------
# class Person:
#     def __init__(mysillyobject, name, age):
#         mysillyobject.name = name
#         mysillyobject.age = age
        
#     def myFunc(abcx):
#         print("Hello my name is " + abcx.name)
        
# p1 = Person("Metehan", 100)
# print(p1.age)
# p1.age = 40 
# print(p1.age)

# #-----------------------------------------------------------------------------
# # Modifiy object properties 
# # delete object Properties 

# #-----------------------------------------------------------------------------
# # Inheritance
# # Create a PArent Class 

# ## Create a class named Person, with firstname and lastname properties, and printname method

# class Person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname

#     def printname(self):
#         print(self.firstname, self.lastname)
        
# # Use the Person Class to create an object, and than execute the printname method 

# x = Person("MEte", 100)  # This is an Object
# x.printname()

# ## Create a child class 
# # To create a class that inherits the functionality from another class, send the parent class as a 
# # parameter when creating the child class

# # class Student(Person):
# #     pass

# # Now the student class has the same properties and methods as the Person class

# class Person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname
        
#     def printname(self):
#         print(self.firstname, self.lastname)
#         print("Hello World, My name is MEtehan")

#     def add(self, x, y):
#         print("The sum of two values: ", x + y)
                
# class Student(Person):
#     pass

# x = Student("MEtehan", "Gencer")
# x.printname()
# x.add(5, 5)

# #------------------------------------------------------------------------------
# class Person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname
        
#     def printname(self):
#         print(self.firstname, self.lastname)
        
# class Student(Person):
#     def __init__(self, fname, lname):
#         Person.__init__(self, fname, lname)
    
# x = Student("Metejam", "Gencer")
# x.printname()

# #------------------------------------------------------------------------------
# class Person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname
        
#     def printname(self):
#         print(self.firstname, self.lastname)

# class Student(Person):
#     def __init__(self, fname, lname):
#         super().__init__(fname, lname)

# x = Student("METEHAN", "GENCER")
# x.printname()

# #------------------------------------------------------------------------------
# class Person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname
        
#     def printname(self):
#         print(self.firstname, self.lastname)
        
# class Student(Person):
#     def __init__(self, fname, lname):
#         super().__init__(fname, lname)
#         self.graduationyear = 2019
        
# x = Student("MetehanGENCER", "Embedded")
# print(x.graduationyear)

# x.printname()

# #------------------------------------------------------------------------------
# class Person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname
        
#     def printname(self):
#         print(self.firstname, self.lastname)
        
# class Student(Person):
#     def __init__(self, fname, lname, year):
#         super().__init__(fname, lname)
#         self.graduationyear = year
        
# x = Student("Metehan", "gencer", 2020)
# print(x.graduationyear)        
# x.printname() 
        
# # Add a method called welcome to the Student class 
# class Person:
#     def __init__(self, fname, lname):
#         self.firstname = fname
#         self.lastname = lname
        
#     def printname(self):
#         print(self.firstname, self.lastname)
        
# class Student(Person):
#     def __init__(self, fname, lname, year):
#         super().__init__(fname, lname)
#         self.graduationyear = year
        
#     def welcome(self):
#         print("Welcome", self.firstname, self.lastname, "to the class of", self.graduationyear)

# x = Student("Metehan", "gencer", 2024)        
# x.welcome()
        
# #------------------------------------------------------------------------------
# mytuple = ("apple", "banana", "cherry")
# myit = iter(mytuple)
        
# print(next(myit))
# print(next(myit))        
# print(next(myit))        
        
# #------------------------------------------------------------------------------        
# mystr = "banana"
# myit = iter(mystr)        
        
# print(next(myit))
# print(next(myit))
# print(next(myit))
# print(next(myit))
# print(next(myit))
# print(next(myit))

# #------------------------------------------------------------------------------        
# # You can also use a for loop to iterate through as iterable object

# mytuple = ("apple", "banana", "cherry")

# for x in mytuple:
#     print(x)

# #------------------------------------------------------------------------------        
# # Iterate the characters of a string
# mystr = "banana"
# mystr_name = "metehan"

# for x in mystr:
#     print(x)

# for x in mystr_name:
#     print(x)

# #------------------------------------------------------------------------------        
# # class MyNumbers:
# #     def __iter__(self):
# #         self.a = 1
# #         return self
    
# #     def __next__(self):
# #         x = self.a
# #         self.a += 1
# #         return x

# # myclass = MyNumbers()
# # myiter = iter(myclass)

# # print(next(myiter))
# # print(next(myiter))
# # print(next(myiter))
# # print(next(myiter))
# # print(next(myiter))
  
# #------------------------------------------------------------------------------        
# class MyNumbers:
#     def __iter__(self):
#         self.a = 1
#         return self
    
#     def __next__(self):
#         if self.a <= 20:
#             x = self.a
#             self.a += 1
#             return x 
#         else:
#             raise StopIteration
            
# myclass = MyNumbers()
# myiter = iter(myclass)

# for x in myiter:
#     print(x)

# #------------------------------------------------------------------------------
# print("mete")

# # For string len() returns the number of characters
# x = "hesllo world"
# print(len(x))

# #------------------------------------------------------------------------------
# # For tuples len() returns the number of items in the tuple
# mytuple = ("apple", "banana", "cherry")
# print(len(mytuple))

# #------------------------------------------------------------------------------
# # For dictionaries len() returns the number of kry/value pairs in the dictionary
# thisdict = {
#     "brand": "ford",
#     "model": "Mustang",
#     "year": 1964
#     }

# print(len(thisdict))

# #------------------------------------------------------------------------------
# # Different classes with the same method

# class Car: 
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
        
#     def move(self):
#         print("Drive!")

# class Boat:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model 
        
#     def move(self):
#         print("Sail!")
        
# class Plane:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
    
#     def move(self):
#         print("Fly!")
    
# car1 = Car("Ford", "Mustang")           # Create a car class
# boat1 = Boat("Ibiza", "Touring 20")     # Create a Boat class
# plane1 = Plane("Boing", "747")          # Create a Plane class

# for x in (car1, boat1, plane1):
#     x.move()

# # Look at the for loop at the end. Because of polimorphism we can execute the same method for all three clesses
# # And this is Polimorphism

# #------------------------------------------------------------------------------
# # Create a Class called Vehicle and make Car, Boat, Plane child classes of Vehicle

# class Vehicle:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model,
        
#     def move(self):
#         print("Move")
        
# class Car(Vehicle):
#     pass

# class Boat(Vehicle):
#     def move(self):
#         print("Fly")
        
# class Plane(Vehicle):
#     def move(self):
#         print("Fly")

# car1 = Car("Ford", "Mustang")           # Create a Car object
# boat1 = Boat("Ibiza", "Touring 20")     # Creat a Boat object
# plane1 = Plane("Boing", "747")          # Create a Plane pbject

# for x in (car1, boat1, plane1):
#     print(x.brand)
#     print(x.model)
#     x.move()

# # Child Classes inherits the propert,es and methods from the parent class
# # In the example above you can see that the Car class is empty, but it inherits 
# # brand, model, and move() from Vehicle

# # The Boat and Plane classes also inherit brand, model, and move() from Vehicle
# # but they boyh override the move method()

# # Because of polymorphism we can execute the same method for all classes 

# #------------------------------------------------------------------------------
# # Python Scope 
# # A variable is only available from inside the region it is created. This is called scope

# # A variable created inside a function is available inside that function 
# def myfunc():
#     x = 300         # Now, x is a local variable and can anly be used inside this (myfunc()) function 
#     print(x)

# myfunc()

# #------------------------------------------------------------------------------
# # Function inside a Function 
# # As explained in the example above, the variable x is not available outside the function,
# # but it is available for any function inside the function 

# def myfunc():
#     x = 300
#     def myinnerfunc():
#         print(x)
#     myinnerfunc()

# myfunc()

# #------------------------------------------------------------------------------
# # Global Scope
# # A variable created in the main body of the python Code is a global variable and 
# # belongs to the global scope.

# x = 500     #♥ Global Variable

# def myfunc():
#     print(x)

# myfunc()
# print(x)

# #------------------------------------------------------------------------------
# x = 1000

# def myfunc():
#     x = 800
#     print(x)
    
# myfunc()
# print(x)

# #------------------------------------------------------------------------------
# def myfunc():
#     global x 
#     x = 50
    
# myfunc()
# print(x)

# #------------------------------------------------------------------------------
# # Also, use the global keyword if you want to make a change to a global variable inside a function 
# # To change the value of a global variable inside a functioni refer to the variable by using the global keyword

# x = 9500
# t = 450

# def myfunc():
#     global x
#     global t
#     x = 650
#     t = 90    
    
# myfunc()

# print(x)
# print(t)


# #------------------------------------------------------------------------------
# # The Nonlocal keyword is used to work with variables inside nested functions 
# # If you use the nonlocal keyword, the variable will belong to the outer function

# def myfunc1():
#     x = "Jane"
#     def myfunc2():
#         nonlocal x 
#         x = "hello"
#     myfunc2()
#     return x

# print(myfunc1())

# #------------------------------------------------------------------------------
# # What is a Module?

# # Consider a module to be the same as a code library
# # A file containing a set of functions you want to include in your application 
# import mymodule
# import carsname

# # mymodule.greeting("Metehan")
# # x = mymodule.calculator(100, 11)
# # print(x)

# # carsname.cars()

# #------------------------------------------------------------------------------
# #  When using a function from a module, use the syntax : modulu_name.function_name

# a = mymodule.person1["age"]
# print(a)
# print(mymodule.person1["name"])

# #------------------------------------------------------------------------------
# import mymodule as mx
# a = mx.person1["age"]
# print(a)
# print(mx.person1["name"])
# print(mx.person1["country"])

# #------------------------------------------------------------------------------
# # There are several built-in modules in Python, which you can import whenever you like:

# # import and use the platform module 

# import platform

# x = platform.system()
# print(x)

# #------------------------------------------------------------------------------
# # There is a built-in function to list all the function names (or variable names) in a module. 
# # The dir() function

# x = dir(platform)
# print(x)

# print(platform.sys)
# print(platform.release())

# print(dir(mymodule))
# print(dir(carsname))

# #------------------------------------------------------------------------------
# # The dir() function can be used on all modules, also the ones create yourself 

# #------------------------------------------------------------------------------

# # You can choose to import only parts from a module, by using the from keyword
# # The module named mymodule has one function one dictionary

# # Import only the person1 dictionary from the module 
# # from mymodule import greeting

# # print(person1["age"])
# # print(person1["name"])
# # print(dir(mymodule))

# # print(greeting("MetehanGENCER"))

# #------------------------------------------------------------------------------
# # import datetime

# # x = datetime.datetime.now()

# # print(x.year)
# # print(x.strftime("%A"))

# # x = datetime.datetime(2020, 5, 17)
# # print(x)

# import datetime

# x = datetime.datetime(2018, 10, 10)

# print(x.strftime("%V"))

# #------------------------------------------------------------------------------
# x = min(5,10,25)
# y = max(5, 10, 25)

# print(x)
# print(y)

# x = abs(-7.25)
# print(x)

# #------------------------------------------------------------------------------
# x = pow(4, 3)
# print(x)

# #------------------------------------------------------------------------------
# # import math

# # x = math.sqrt(64)
# # print(x)
# # print(dir(math))

# #------------------------------------------------------------------------------
# # import math

# # x = math.ceil(1.4)
# # y = math.floor(1.4)

# # print(x)
# # print(y)

# #------------------------------------------------------------------------------
# import math

# x = math.pi

# print(x)
# print(math.pi)

# #------------------------------------------------------------------------------
# #------------------------------------------------------------------------------

# # Python JSON

# # JSON is a syntax for storing and exchanging data
# # JSON is text, written with JavaScript object notation

# # Python has a built-in package called json, which can be used to work with JSON data

  
# # NOTE: The result will be a Python Dictionary

# #------------------------------------------------------------------------------

# # Convert from JSON to Python 

# import json 

# # some JSON:
# x = '{"name": "Mete", "age": 30, "city": "New York"}'

# # parse x:
# y = json.loads(x)

# # the result a Python Dictionary 
# print(y["age"])
# print(y["name"])
# print(y["city"])

# #------------------------------------------------------------------------------
# # Convert from Python to JSON
# # If you have a Python object, you can convert it into a JSON string by using the json.dumps() methos

# import json 

# # a Python object (dict)

# x = {
#      "name": "Mete",
#      "age": 100,
#      "city": "New York"
# }

# # convert into JSON 
# y = json.dumps(x)

# # the result is a JSON string
# print(y)


# #------------------------------------------------------------------------------

# # # Convert from Python to JSON using with dumps() method
# # import json 

# # print(json.dumps({"name": "Mete", "age": 30}))
# # print(json.dumps(["apple", "banana"]))
# # print(json.dumps(("apple", "banana")))
# # print(json.dumps("hello"))
# # print(json.dumps(42))
# # print(json.dumps(31.76))
# # print(json.dumps(True))
# # print(json.dumps(False))
# # print(json.dumps(None))

# # Convert a Python object containing all the legal data types

# import json

# # Format The result

# x = {
#     "name": "Mete",
#     "age": 100,
#     "married": True,
#     "divorced": False,
#     "children": ("Ann", "Billy"),
#     "pets": None,
#     "cars": [
#         {"model": "BMW 230", "mpg": 27.5},
#         {"model": "Ford Edge", "mpg": 24.1}
#     ]    
# }

# # use . and a space to separate objects, and a space, a = and a space to 
# # separate keys from their values  

# print(json.dumps(x, indent = 4, separators=(". ", " = ")))

# #------------------------------------------------------------------------------
# # The json.dumps() method has parameter to order the keys in the result

# import json

# # Format The result

# x = {
#     "name": "Mete",
#     "age": 100,
#     "married": True,
#     "divorced": False,
#     "children": ("Ann", "Billy"),
#     "pets": None,
#     "cars": [
#         {"model": "BMW 230", "mpg": 27.5},
#         {"model": "Ford Edge", "mpg": 24.1}
#     ]    
# }

# # sort the result alphabetically by keys

# print("-----------------------------------------------------------------------")
# print(json.dumps(x, indent = 4, sort_keys= True))

# #---------------------------------------------------------------------------------------------

# # A RegEx, or Regular Expression, is a sequence of characters that forms a search pattern.
# # RegEx can be used to check if a string contains the specified search pattern

# # Python has a built-in package called re, which can used to work with Regular Expressions

# # import the re module 

# import re
 
# # When you have imported the re modulei you can start using regular expression 
# # Search the string to see if it starts with "The" and ends with "Spain"

# # Check if the string starts with "The" and ends with "Spain"

# txt = "The rain in Spain"

# x = re.search("^The.*Spain$", txt)

# if x:
#     print("Yes, WE have a match")
# else:
#     print("No match")

# #---------------------------------------------------------------------------------------------
# # Metacharacters are characters with a special meaning 

# import re 

# txt = "The rain in Spain"

# # Find all lower case characters alphabetically between "a" and "m"

# x = re.findall("[a-m]", txt)
# print(x)

# #---------------------------------------------------------------------------------------------
# import re 
# string = "That will be 0059 dollars"

# # Find all digit characters

# x = re.findall("\d", string)
# print(x)

# #---------------------------------------------------------------------------------------------
# import re

# string = "hello planet"

# # Search for a sequence that starts with "he", followed by two (any) characters, and an "o"

# x = re.findall("he..o", string)
# print(x)

# #---------------------------------------------------------------------------------------------
# import re 
# string = "helldo planet"

# # Check if the string starts with 'hello'
# x = re.findall("^hello", string)

# if x:
#     print("Yes, the string starts with hello")
# else:
#     print("no match")

# #---------------------------------------------------------------------------------------------
# import re

# string = "hello planet"

# # Check if the string ends with 'planet'

# x = re.findall("planet$", string)
# if x:
#     print("yes, the stirng ends with planet")
# else:
#     print("no match")

# #---------------------------------------------------------------------------------------------

# import re
# string = "hello planet"

# # Search for a sequence that starts with "he", followed by 0 or more (any) characters, and an "o"

# x = re.findall("he.*o", string)
# print(x)

# if x: 
#     print("Yes")
# else:
#     print("no")

# #---------------------------------------------------------------------------------------------
# import re 

# string = "hello planet"

# # Search for a sequence that starts with "he", followed by 1 or more (any) characters, and an "o"

# x = re.findall("he.+o", string)
# print(x)

# #---------------------------------------------------------------------------------------------
# import re 

# string = "hello planet"

# # Search for a sequence that starts with "he", followed by 0 or 1 (any), characters, and an "o"

# x = re.findall("he.?o", string)

# print(x)

# # This time we got no match, because there were not zreo, not one, but two characters between "he" and the "o"

# #---------------------------------------------------------------------------------------------

# import re 
# string = "hello planet"

# # search for a sequence that starts with "he", followed exactly 2 (any) charactersi and an "o"

# x = re.findall("he.{2}o", string)
# print(x)

# #---------------------------------------------------------------------------------------------

# import re

# string = "The rain in Spain falls  stays mainly in the plain!"

# # Check if the string contains either "falls" or "stays"

# x = re.findall("falls|stays", string)

# print(x)

# if x:
#     print("Yes, there is at least one match !")
# else:
#     print("no match")

# #---------------------------------------------------------------------------------------------
# import re  
# string = "dgfda rain in Spain"

# # Check if the string starts with "The"

# x = re.findall("\Adgf", string)

# print(x)

# if x: 
#     print("Yes, there is a match")
# else:
#     print("no match")

# #---------------------------------------------------------------------------------------------
# import re 
# string = "The bain in Spain"

# # Check if "ain" is present at the beggining or a EORD

# x = re.findall(r"ain\b"	, string)

# print(x)

# if x:
#     print("Yes, there is at least one match")
# else:
#     print("no match")

# #---------------------------------------------------------------------------------------------
# import re 

# string = "The  rain  in  Spain"

# # Check if the string contains any digits (numbers from 0-9)

# x = re.findall("\D", string)

# print(x)

# if x:
#     print("Yes, there is at least one match")
# else:
#     print("no match")

# #---------------------------------------------------------------------------------------------
# import re

# string = "The rain in Spain"

# # Return a match at every white-space scaracters

# x = re.findall("\S", string)

# print(x)

# if x: 
#     print("Yes there is at least one match")
# else:
#     print("no match")

# #---------------------------------------------------------------------------------------------
# import re 
# string = "The rain in Spain"

# # Return a match at every eord character (characters from a to Z, digits from 0-9, and underscore _ character)

# x = re.findall("Spain\Z", string)

# print(x)

# if x: 
#     print("Yes, there is at least one match")
# else:
#     print("no match")

# #---------------------------------------------------------------------------------------------

# import re

# string = "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyayyyy"

# # Check if the string has any a, r, or n characters

# x = re.findall("[arn]", string)

# print(x)

# if x:
#     print("Yesi theere is at least one match")
# else:
#     print("No match")

# #---------------------------------------------------------------------------------------------
# import re

# string = "The rain in Spain"

# # Check if the string has any characters between a and n

# x = re.findall("[a-n]", string)

# print(x)

# if x:
#     print("yes, there is at least one match")
# else:
#     print("no match")

# #---------------------------------------------------------------------------------------------
# import re

# string = "8"

# # Check if the string has any characters from a to z lower case, and A to Z upper case
# x = re.findall("[a-zA-Z]", string)

# print(x)

# if x:
#     print("yes, there is at least one match")
# else:
#     print("no match")

# #---------------------------------------------------------------------------------------------
# import re 

# string = "8 times before+ 11:45 AM"

# # Chack if the string has any + characters

# x = re.findall("[+]", string)

# print(x)

# if x:
#     print("yes, there is at least one match")
# else:
#     print("no match")

# #---------------------------------------------------------------------------------------------
# # The findall() function returns a list containing all matches 

# import re

# # Return a list containig every occurrence of "ai"
# # The list contains the matches in the order they are found
# # If no matches are found, an empty list is returned 
# string = "The rain in Spain"

# x = re.findall("ai", string)

# print(x)

# # Return an empty list if no match is found

# import re

# string = "The rain in Spain"

# x = re.findall("Portugal", string)

# print(x)

# if x:
#     print("yes, there is at least one match")
# else:
#     print("No match ")

# #---------------------------------------------------------------------------------------------
# # The search() function
# # The search() function searches the string fo a match, and returns a Match object if there is a match
# # If there is more that one match, only the first occurrence of the match will returned 

# # Search for the first white-space characters in the string

# import re

# string = "Therain in Spain"

# x = re.search("\s", string)

# print("The first white-space characters is located in position:", x.start())

# # if no matches are found, the value none is returned 

# # Make a search that returns no match
# import re

# string = "The rain in Spain"

# x = re.search("Portugal", string)

# print(x)

# #--------------------------------------------------------------------------------------
# # The split() function returns a list where the strin has been split at each öatch
# # Split at each white-space character 

# import re

# string = "The rain in Spain"
# txt = "MEtehan GEncer is am Embedded System Engineer"
# x = re.split("\s", string)
# y = re.split("\s", txt)
# print(x)
# print(y)

# #---------------------------------------------------------------------------------------------
# # You can control the number of occurrence by specifying the maxsplit parameter 
# # Split the string only at the first occurrence 

# import re

# string = "The rain in Spain"

# x = re.split("\s", string, 3)
# print(x)

# #------------------------------------------------------------------------------
# # the Sub() Function 

# # The sub() function repalces the matches eith the taxt of your chooice 
# # Replace every white-space character with the number 9

# import re

# message = "The rain in Spain"

# x = re.sub("\s", "->>", message)

# print(x)

# # You can control the number of replacements by specifying the count paremeter 
# # Replace the first two occurrences

# import re 

# string = "The rain in Spain"

# x = re.sub("\s", "9", string, 2)
# print(x)

# #------------------------------------------------------------------------------
# # The match Object
# # A match object is an object containing information about the search and result 
# # NOTE: If three is no match, the value None will be returned, instead of match object

# # Do a search that will return a Match Object

# import re

# string = "The rain in Spain"

# a = re.search("ai", string)
# print(a)    # This will print an object

# # The match object has properties and methods used to retrieve information about the search, and the result

# # .span() returns a tuple containing the start-, and end position of the match
# # .string returns the string passed into the function 
# # .group() returns the part of the string where there was a match

# # Print the position (start- and end-position) of the first match occurrence 
# # The regular ecpression looks for any words that start with an uppercase "S"

# import re
# string = " hello planet"

# # Search for a sequence that starts with "he", followed by two (any) characters, and an "o"

# x = re.findall("he..o", string)
# print(x)

# # Print the string passed into the function 

# #-----------------------------------------------------------------------------
# import re

# # Search for an upper case "S" character in the beginning of a word, and print its position
# string = "The rain in Spain"
# x = re.search(r"\bS\w+", string)

# print(x.span())

# #-----------------------------------------------------------------------------
# import re 

# # The string property returns the search string 

# string = "The rain in Spain"

# x = re.search(r"\bS\w+", string)
# print(x.string)

# #-----------------------------------------------------------------------------
# # Print the part og the string where there was a match
# # The regular expression look for any words that with an upper case "S"

# import re 

# # Search for an upper case "S" characer in the beggining of the word, and print the word
# string = "khe rain in Tpain"

# x = re.search(r"\bT\w+", string)
# print(x.group())

#-----------------------------------------------------------------------------
# What is Package?

# A package contains all the files you need for a module 
# Modules are Python code libraries you can include in your project
# Once a Package is installed, it is ready to use
# Import the "camelcase" package into ypur project

# import camelcase
# c = camelcase.CamelCase()
# txt = "hello world"
# print(c.hump(txt))
# print("metehan ")

#-----------------------------------------------------------------------------
# The try block lets you test a block of code for errors
# the except block lets you handle the error 
# The else clock lets you execute code when there is no error 
# The finally block lets you execute code, regardless of the result of the try- and except blocks

# The try block will generate an error, because x is not defined

# NOTE: Since the try block raises an error, the exception blcok will be executed
# Without the try block, the program will crash and raise an error:
    
# try:
#     print(x)
# except:
#     print("An exception occured")

# This will raise an exceptioni because x is not defined 

# print(x)

# try:
#     print("Hello")
# except NameError:
#     print("Variable x is not defined")
# else:
#     print("Nothing went wrong")

# try:
#   print(x)
# except NameError:
#   print("Variable x is not defined")
# except:
#   print("Something else went wrong")

#------------------------------------------------------------------------------
# Finally block, if specified, will be executed regardless if the try block raises an error or not 
# This can be useful to close object and clean up recources 

# try:
#     print(x)
# except:
#     print("Something went wronh")
# finally:
#     print("The 'try except' is finished")

# # Try to open and write to a file that is no writable
# The try block will raise an error when trying to write to a read-only file 
# The Program can continue, without leaving the file object open  
# try:
#     f = open("demolife.txt")
#     try:
#         f.write("Lorum Ipsum")
#     except:
#         print("Something went wrong when writing to the file")
#     finally:
#         f.close()
# except:
#     print("Something went wrong when opening the file")

# #------------------------------------------------------------------------------
# # As a python developer you can choose to throw an exception is a condition occurs
# # To throw (or raise) an exception, use the raise keyword
# # Raise an error ans stop the program is x is lower than 0

# # x = -1

# # if x < 0:
# #    raise Exception("Sorry, no numbers below zero")

# # The raise keyword is used to raise an exception 
# # You can define ehat kind of error to raise, and the text to print to the user

# # Raise a TypeError if x is not an integer

# x = 10

# if not type(x) is int:
#     raise TypeError("Only integers are allowed")
# else:
#     print(x)

# y = "10"

# if not type(y) is str:
#     raise TypeError("Only strings are allowed")
    
# mete = 100

# if not type(mete) is int: 
#     raise TypeError("Only integers are allowed")
# else:
#     print("Everything is OK")
#     print(mete)
# #------------------------------------------------------------------------------

# # username = input("Enter username: ")
# # print("Username is: " + username)

# # username = input("Enter username: ")
# # print("USer name is: " + username)

# #- Python stops executing when it comes to the input() function, and continues when the user has given some input
# price = 15
# txt = f"The price is {price} dollars"
# print(txt)

# # Placeholder and Modifiers
# # {} is a placeholder

# # Add a placeholder for the price variable 
# price = 100
# txt = f"The price is {price} dollars"
# print(txt)

# #------------------------------------------------------------------------------
# price = 59.1
# txt = f"The price is {price:.3f} dollars"
# print(txt)


# #------------------------------------------------------------------------------
# txt = f"The price is {95:.2f} dollars"
# print(txt)

# message_is = f"The new price is {100:.2f} Turkish liras"
# print(message_is)

# txt = f"the price is {20 * 10} dollars"
# print(txt)

# price = 59
# tax = 0.25

# txt = f"The price is {price + (price * tax)} dellars"
# print(txt)

# price = 100 
# txt = f"It is very {'Expensive' if price > 50 else 'Cheap'}"
# print(txt)

# price = 100
# txt = f"it is very {'EXPENSIVE' if price > 100 else 'CHEAP'}"

# #------------------------------------------------------------------------------
# fruits = "apples"
# txt = f"I love {fruits.upper()}"
# print(txt)

# mete = "banana and apple"
# txt = f"I love {mete.upper()}"
# print(txt)

# metehan = "I LOVE APPLE AND BANANA"
# txt = f"I love {metehan.lower()}"
# print(txt)

# #-----------------------------------------------------------------------------
# def myconverter(x):
#     return x * 0.3048

# txt = f"The plane is flying at a {myconverter(30000)} meter altitude"
# print(txt)

# #------------------------------------------------------------------------------
# price = 59000
# txt = f"The price is {price:,} dollars"
# print(txt)

# #------------------------------------------------------------------------------
# # To demonstrate, we insert the number 8 to set the available space for the value to 8 characters

# # use "<" to left-align the value

# txt = f"We have {49:^8} chickens."
# print(txt)


# txt = f"The temperature is {-5:=8} degrees celsius."

# print(txt)
# txt = f"The temperature is between {-3:+} and {7:+} degrees celsius."

# print(txt)

# txt = f"The temperature is between {-3:-} and {7:-} degrees celsius."

# print(txt)
# txt = f"The temperature is between {-3: } and {7: } degrees celsius."

# print(txt)

# txt = f"The universe is {13800000000:,} years old."

# print(txt)

# txt = f"The universe is {13800000000:_} years old."

# print(txt)

# #------------------------------------------------------------------------------
# # Use "b" to convert the number ,nto binary format
# txt = f"The binary version of 1 is {3:b}"
# print(txt)

# #------------------------------------------------------------------------------
# txt = f"We have {5:E} chickens"
# print(txt)

# txt = f"The price is {45:.2f} dollars."
# print(txt)

# txt = f"The price is {45:f} dollars."
# print(txt)

# #------------------------------------------------------------------------------

# #Use "F" to convert a number into a fixed point number, but display inf and nan as INF and NAN:

# x = float('inf')

# txt = f"The price is {x:F} dollars."
# print(txt)

# #same example, but with a lower case f:

# txt = f"The price is {x:f} dollars."
# print(txt)

# #Use "o" to convert the number into octal format:

# txt = f"The octal version of 10 is {10:o}"

# print(txt)

# txt = f"The Hexadecimal version of 255 is {255:X}"

# print(txt)

# txt = f"You scored {0.25:%}"
# print(txt)

# #Or, without any decimals:

# txt = f"You scored {0.25:.0%}"
# print(txt)

# #-----------------------------------------------------------------------------
# price = 15

# txt = "The price is {:.2f} dollars"
# print(txt.format(price))

# #-----------------------------------------------------------------------------
# quantity = 3
# itemno = 564
# price = 49

# myorder = "I want {0} pices of item number {1} for {2:.2f} dollars"
# print(myorder.format(quantity, itemno, price))

# #-----------------------------------------------------------------------------
# age = 36
# name = "Mete"
# txt = "His name is {1}. {1} is {0} years old"
# print(txt.format(age, name))
# #-----------------------------------------------------------------------------

# myorder = "I have a {carname}, it is a {model}"
# print(myorder.format(carname = "Ford", model = "Mustang"))

# #------------------------------------------------------------------------------
# f = open("demofile.txt", "r")
# print(f.read())

# #------------------------------------------------------------------------------
# f = open("demofile.txt", "r")
# print(f.read(50))

#------------------------------------------------------------------------------
# f = open("demofile.txt", "r")
# print(f.readline())
# print(f.readline())
# print(f.readline())
# print(f.readline())
# print(f.readline())

# print(f.readline())

#------------------------------------------------------------------------------
# f = open("demofile.txt", "r")
# for x in f:
#     print(x)

#------------------------------------------------------------------------------
# f = open("demofile.txt", "r")
# # print(f.readline())

# for x in f:
#     print(x)
# f.close()

#------------------------------------------------------------------------------

# f = open("demofile2.txt", "a")
# f.write("Now the file has more content!")
# f.close()

# # Open and read the file arter the appending
# f = open("demofile2.txt", "r")
# print(f.read())

#------------------------------------------------------------------------------
# f = open("demofile3.txt", "w")
# f.write("Woops! I have deleted the content!")
# f.close()

# # Open and read thr file after the overwriting
# f = open("demofile3.txt", "r")
# print(f.read())

# f = open("demofile3.txt", "w")
# f.write("Metehan GENCER!")
# f.close()

# # Open and read thr file after the overwriting
# f = open("demofile3.txt", "r")
# print(f.read())

# f = open("demofile3.txt", "a")
# f.write("Metehan GENCER loves embedded system engineer!")
# f.close()

# f = open("demofile3.txt", "a")
# f.write("Now the file has more content")
# f.close()

# # open and read the fie after the appending
# f = open("demofile3.txt")
# print(f.read())

# f = open("demofile3.txt", "w")
# f.write("I have deleted the content")
# f.close()

# # open and read the file after the overwriting
# f = open("demofile3.txt", "r")
# print(f.read())

# f = open("demofile3.txt", "w")
# f.write("metehan gencer")
# f.close()

# # open and read the file after the overwriting
# f = open("demofile3.txt", "r")
# print(f.read())

#------------------------------------------------------------------------------
# delete a File 
# To delete a file, you must import the OS module, and run its os.remove() function 

# import os 

# # os.remove("demofile3.txt")

# if os.path.exists("demefile3.txt"):
#     os.remove("demofile3.txt")
# else:
#     print("the file does not exist")

# import os 

# if os.path.exists("demofile3.txt"):
#     os.remove("demofile3.txt")
# else:
#     print("The file does not exist")
#-----------------------------------------------------------------------------
# PYTHON MODULES

# NumPy Tutorial

"""
    NumPy is a Python library 
    NumPy is used fır working with arrays 
    NumPy is short for "Numerical Python"
"""

# import numpy

# arr = numpy.array([1, 2, 3, 4, 5])

# print(arr)

# import numpy as np

# arr = np.array([1,2,3,4,5])

# print(arr)

# #-----------------------------------------------------------------------------
# import numpy as np

# print(np.__version__)

# #-----------------------------------------------------------------------------
# NumPy is used to work with arrays. The array object in NumPy as called ndarray

# import numpy as np

# arr = np.array([1, 2, 3, 4, 5])

# print(type(arr))

# # #-----------------------------------------------------------------------------

# import numpy as np

# arr = np.array((1, 2 , 3 , 4 ,5 ))

# print(arr)

# #-----------------------------------------------------------------------------
# Create a 0-D array with value 42
# import numpy as np

# arr = np.array(42)

# print(arr)

#-----------------------------------------------------------------------------
# 1-D array
# import numpy as np

# arr = np.array([1, 2, 3, 4, 5])

# print(arr)

#-----------------------------------------------------------------------------
# 2-D arrays

# Create a 2-D array containing two arrays with the values 1,2,3 and 4,5;6

# import numpy as np

# arr = np.array([[1, 2, 3], [4, 5, 6]])
# print(arr)

#------------------------------------------------------------------------------
# import numpy as np

# arr = np.array([[[1 , 2, 3] , [4, 5 , 6]], [[1, 2, 3], [4, 5, 6]]])
# print(arr)

#-----------------------------------------------------------------------------
# Check how many dimensions the arrays have

# import numpy as np

# a = np.array(42)
# b = np.array([1,2,3,4,5])
# c = np.array([[1,2,3], [4,5,6]])
# d = np.array([[[1,2,3], [4,5,6]], [[1,2,3], [4,5,6]]])

# print(a.ndim)
# print(b.ndim)
# print(c.ndim)
# print(d.ndim)

# print(d)

#-----------------------------------------------------------------------------

# import numpy as np

# arr = np.array([1,2,3,4], ndmin = 15)

# print(arr)
# print("number of dimension : ", arr.ndim )

# import numpy as np 

# arr = np.array([4,5,6,7], ndmin = 4)

# print(arr)
# print("NUMBER OF DIMENSION: ", arr.ndim)

#-----------------------------------------------------------------------------
# NumPy array indexing
# Get the first element f"rom the following array 
# "import numpy as np 

# arr = np.array([1,2,30,40])

# print(arr[0])
# print(arr[1])
# print(arr[2])
# print(arr[3])

# print(arr[2] + arr[3])

# # Access the element on the first row, second column

# import numpy as np

# arr = np.array([[1,2,3,4,5],[6,7,8,9,10]])

# print("2nd element on 1st row: ", arr[1, 4])

# dF = np.array([[[1, 2, 3], [4, 5, 60]], [[10, 20, 30], [40, 50, 600]]])
# print(dF)

# print(dF[1, 1, 2])
# print(arr[1, -1])

# d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

#-----------------------------------------------------------------------------
# import numpy as np

# arr = np.array([1,2,3,4,5,6,7])
# print(arr[1:5])

# arrNew = np.array([10,20,30,40,50,60,70,80,90,100,150,620,1520])

# # The result includes the start index, but excludes rhe end index
# print(arrNew[4:11])

# # Slice elements from index 4 to the end of the array 
# print(arr[4:])

# #-----------------------------------------------------------------------------
# # Slice elements from rhe begining to index 4 (not included)

# print(arr[:4])
# print(arr[-3:-1])

# import numpy as np

# arr = np.array([1,2,3,4,5,6,7])

# print(arr[::2])

#-----------------------------------------------------------------------------
# import numpy as np

# arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])

# print(arr[0:2, 4])

#-----------------------------------------------------------------------------

# import numpy as np 

# arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])
# print(arr[0:2, 1:4])

# #-----------------------------------------------------------------------------
# import numpy as np

# arr = np.array([1,2,3,4])

# print(arr.dtype)

# a = ("apple", "banana")
# b = {"apple", "banana"}

# # This is the data type of the int64 

# # Get the data type pf an array containing strings

# import numpy as np

# arr = np.array(["apple", "banana", "cherry"])

# print(arr.dtype)

#-----------------------------------------------------------------------------

# import numpy as np

# arr = np.array([1,2,3,4], dtype = 'S')
# print(arr)
# print(arr.dtype)

# import numpy as np 

# arr = np.array([1,2,3,4], dtype = 'i4')

# print(arr)
# print(arr.dtype)

# import numpy as np 

# # A non integer string like 'a' can not be converted to integer (w,ll raise an error )
# try:
#     arr = np.array(['a', '2', '3'], dtype = 'i')
# except:
#     print("A non integer string can not be converted to integer -- will raise an error --> Please Check yourCode  ")

# # Converting data type on existing arrays 

# import numpy as np

# arr = np.array([1.1, 2.1, 3.1]) 

# print(arr)
# print(arr.dtype)

# newarr = arr.astype('i')

# print(newarr)
# print(newarr.dtype)

# # Change data tyoe from float to int by using as parameter value

# import numpy as np

# arr = np.array([1.1, 2.1, 3.1])

# newarr = arr.astype(int)

# print(newarr)
# print(newarr.dtype)

# # Change data type from integer to boolean 

# import numpy as np

# arr = np.array([1, 0, 3])

# newarr = arr.astype(bool)

# print(newarr)
# print(newarr.dtype)
# #-----------------------------------------------------------------------------

# # Make a copy, change the original array, and display the both array
# import numpy as np 

# arr = np.array([1,2,3,4,5])

# x = arr.copy()
# arr[0] = 42

# print(arr)
# print(x)

## The copy should not be affected by the changes made to the orginal array 

# Make a view, change the original array, and display the both arrays 

# import numpy as np 

# arr = np.array([1,2,3,4,5])
# x = arr.view()
# arr[0] = 42

# print(arr)
# print(x)

# # The view should be affected by the changes made to the original array
# # make a view, change the view, and display the both arrays 

# import numpy as np

# arr = np.array([1,2,3,4,5])
# x = arr.view()

# x[0] = 31 

# print(arr)
# print(x)

# the original array should be affected by the changes made to the view 

# Print the value of the base attribute to check if an array owns it's data or not

# import numpy as np 

# arr = np.array([1,2,3,4,5])

# x = arr.copy()
# y = arr.view()

# print(x.base)
# print(y.base)

# import numpy as np
# arr = np.array([[1,2,3,4,5,9],[5,6,7,8,10,1]])
# print(arr.shape)

# arr = np.array([1,2,3,4], ndmin = 5)

# print(arr)
# print("Shape of array : ", arr.shape)

# Convert the following 1-D array with 12 elements into a 2-D array
# The outrtmost dimension w,ll have 4 arrays, each with 3 elements 

# import numpy as np 

# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

# newarr = arr.reshape(4, 3)
# print(newarr)

# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15])

# newarr = arr.reshape(5, 3)
# print(newarr)

# import numpy as np 

# arr = np.array([1,2,3,4,5,6,7,8,9,10,11,12])

# newarr = arr.reshape(2, 3, 2)

# print(newarr)

# import numpy as np

# arr = np.array([1,2,3,4,5,6,7,8])


# try:
#     newarr = arr.reshape(3, 3)
#     print(newarr)
# except:
#     print("an error occurred")

# import numpy as np 

# arr = np.array([1,2,3,4,5,6,7,8])

# newarr = arr.reshape(2, 2, -1)

# print(newarr)

# Convert 1D array with 8 elements to 3D array w,th 2x2 elements 

# We can not pass -1 to more than one dimension

# Flattening array means converting a multidimensional array into a 1D array
# import numpy as np

# arr = np.array([[1,2,3], [4,5,6]])

# newarr = arr.reshape(-1)
# print(newarr)

# arr = np.array([[[1,2,3],[4,5,6]], [[7,8,9],[10,11,12]]])
# print(arr)

# newarr = arr.reshape(-1)

# print(newarr)
"""
        Iterating arrays : Iterating means going through elements one by one.
        As we deal with multi-dimensional arrays in numpy, we can do this using basic for loop of python
        If we iterate on a 1-D array it will go through each element ono by one 
"""

# import numpy as np

# arr = np.array([1, 2, 3])

# for x in arr:
#     print(x)

# arr = np.array([1,2,3,4,5,6,78,9,110])

# for i in arr:
#     print(i)

# import numpy as np

# arr = np.array([[1, 2, 3], [4, 5, 6]])

# for x in arr:
#     print(x)

# arrnew = np.array([[[1,2,3],[4,5,6]], [[7,8,9],[10,11,12]]])

# for x in arrnew:
#     print(x)

# import numpy as np

# arr = np.array([[1,2,3], [4,5,6]])

# Iterate on each scalar elements of the 2-D array 
# for x in arr:
#     for y in x:
#         print(y)

# arr = np.array([[[1,2,3,4,5],[6,7,8,9,10]], [[11,12,13,14,15],[16,17,18,19,20]]])

# for x in arr:
#     for y in x:
#         for z in y:
#             print(z)


# In a 3-D array it will go through all the 2-D arrays
# Iterate on the elements of the following 3-D array

# import numpy as np
# arr = np.array([[[1,2,3],[4,5,6]], [[7,8,9],[10,11,12]]])

# for x in arr:
#     print(x)

# To return the actual values, the scalars, we have to iterate the arrays in each dimension

# for x in arr:
#     for y in x:
#         for z in y:
#             print(z)

#------------------------------------------------------------------------------
# import numpy as np

# arr = np.array([[[1,2],[3,4]], [[5,6],[7,8]]])

# for x in np.nditer(arr):
#     print(x)

# new_arr = np.array([[[1, 2],[2,7]], [[85,96],[12,65]]])

# for x in np.nditer(new_arr):
#     print(x)

# Iterate through the array as a string
# import numpy as np

# arr = np.array([1,2,3])

# for x in np.nditer(arr, flags = ['buffered'], op_dtypes = ['S']):
#     print(x)

# import numpy as np 


# We can use filtering and followed by iteration 
# Iterate through every scalar element of the 2D array skipping 1 element

# arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])

# for c in np.nditer(arr[:, ::2]):
#     print(c)
    
#------------------------------------------------------------------------------
# Enumeration means mentioning sequence number of something one by one

# import numpy as np

# arr = np.array([1, 2, 3])   # 1-D Array

# for idx, x in np.ndenumerate(arr):
#     print(idx, x)


# newarr = np.array([[[1, 2, 3, 3,34,34],[4, 5, 6, 4,34,34]], [[7, 8, 9, 5,34,34], [10, 11, 12, 7,34,34]]])

# for idx, x in np.ndenumerate(newarr):
#     print(idx, x)

# import numpy as np

# arr = np.array([[1,2,3,4], [5,6,7,8]])

# for idx, x in np.ndenumerate(arr):
#     print(idx, x)
    
#------------------------------------------------------------------------------
"""
    Joining NumPy array 
    - Joining means putting contents of two or more arrays in a single array 
    - In SQL we join tables based on a key, whereas in NumPy we join arrays by axes.
    - 
"""
# import numpy as np 

# arr1 = np.array([1, 2, 3])

# arr2 = np.array([4, 5, 6])

# arr = np.concatenate((arr1, arr2))
    
# print(arr)
    
#------------------------------------------------------------------------------

# import numpy as np

# arr1 = np.array([[1, 2],[3, 4]])

# arr2 = np.array([[5, 6],[7, 8]])    
    
# arr = np.concatenate((arr1, arr2), axis = 1)

# print(arr)    
    
#------------------------------------------------------------------------------
# Joining Arrays Using Stack Function 

# Stacking is same as concatenation, the only difference is that stacking is done along a new axis. 

# import numpy as np

# arr1 = np.array([1, 2, 3])
 
# arr2 = np.array([4, 5, 6])

# arr = np.stack((arr1, arr2), axis = 1)
    
# # print(arr)

# #------------------------------------------------------------------------------

# import numpy as np

# arr1 = np.array([1, 2, 3])
# arr2 = np.array([4, 5, 6])
# arr3 = np.array([10, 20, 30])

# arr = np.hstack((arr1, arr2, arr3))

# print(arr)

"""
    NOTE: hstack() to stack along rows
          vstack() to stack along columns
          dstack() to stack along height, which is the same as depth
"""

# import numpy as np

# arr1 = np.array([1, 2, 3])
# arr2 = np.array([4, 5, 6])
# arr3 = np.array([10, 20, 30])

# arr = np.vstack((arr1, arr2, arr3))

# print(arr)

#------------------------------------------------------------------------------
# import numpy as np

# arr = np.array([1,2,3,4,5,6])

# newarr = np.array_split(arr, 3)
# print(newarr)

# # NOTE : The return value is a list containing three arrays 

# import numpy as np

# arr = np.array([1,2,3,4,5,6])

# newarr = np.array_split(arr, 4)
# print(newarr)

#------------------------------------------------------------------------------
# Split into arrays 

# import numpy as np

# arr = np.array([1,2,3,4,5,6])

# newarr = np.array_split(arr, 3)

# print(newarr[0])
# print(newarr[1])
# print(newarr[2])

#------------------------------------------------------------------------------

# import numpy as np

# # arr = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12]])

# # newarr = np.array_split(arr, 3)

# arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13,14,15], [16, 17, 18]])

# newarr = np.hsplit(arr, 3)

# print(newarr)

# print(newarr[0])
# print(newarr[1])
# print(newarr[2])

# #------------------------------------------------------------------------------
# # Find the indexes where the value is 4:

# import numpy as np

# arr = np.array([1, 2, 3, 4, 5, 4, 4])

# x = np.where(arr == 1)

# print(x)

# print(type(x))

# # The example above will return a tuple, which means that the value 4 is present
# # at index 3, 5, and 6

# # Find the indexes where the values are even:
    
# import numpy as np

# arr = np.array([1,2,3,4,5,6,7,8])

# x = np.where(arr % 2 == 1)

# print(x)

# #------------------------------------------------------------------------------

# # Find the indexes where the value 7 should be inserted

# import numpy as np

# arr = np.array([6, 7, 8, 9])

# x = np.searchsorted(arr, 9)

# print(x)

# # Find the indexes where the value 7 should be inserted, starting from right 

# import numpy as np

# arr = np.array([6, 7, 8, 9])

# x = np.searchsorted(arr, 7, side= 'right')

# print(x)
# #------------------------------------------------------------------------------

# import numpy as np

# arr = np.array([1, 3, 5, 7])

# x = np.searchsorted(arr, [2, 4, 6])

# print(x)

# #------------------------------------------------------------------------------
# # Sorting arrays 

# # Sorting means putting elements in an ordered sequence 

# import numpy as np

# arr = np.array([3, 2, 0, 1])

# print(np.sort(arr))

# # Note: This method returns a copy of the array, leaving the original array unchanged.

# #------------------------------------------------------------------------------

# # You can also sort arrays of strings, or any other data type 

# # Sort the array alphabetically 

# import numpy as np 

# arr = np.array(["banana", "cherry", "apple"])

# print(np.sort(arr))

# arr_new = np.array([True, False, True])

# print(np.sort(arr_new))

# arr = np.array([[3, 2, 4], [5, 0, 1]])

# print(np.sort(arr))

# #------------------------------------------------------------------------------
# # NumPy Filter Array

# # Create an array from the elements on index 0 and 2

# import numpy as np

# arr = np.array([41, 42, 43, 44])

# x = [False, False, False, False]

# newarr = arr[x]
# print(newarr)

# Create a filter array that will return only values higher than 42:
    
# import numpy as np

# arr = np.array([10, 10, 4, 4])

# # Create an empty list
# filter_arr = []

# # go through each element in array
# for element in arr:
#     # if the element is higher than 42, set the value is True, otherwise False
#     if element > 42:
#         filter_arr.append(True)
#     else:
#         filter_arr.append(False) 
        
# newarr = arr[filter_arr]

# print(filter_arr)
# print(newarr)


# arr_new = np.array([150, 200, 250, 300, 400])

# # Create an empty list 
# filter_arr = []

# # go through each element in arrat
# for element in arr_new:
#     # If the elements is higher than 200, set the value is True, otherwise False 
#     if element > 200:
#         filter_arr.append(True)
#     else: 
#         filter_arr.append(False)
        
# newarr = arr_new[filter_arr]

# print(filter_arr)
# print(newarr)

# #------------------------------------------------------------------------------
# # Create a filter array that will return only even elements from the original array:

# import numpy as np

# arr = np.array([1, 2, 3, 4, 5, 6, 7])

# # Create an empry list 
# filter_arr = []

# # go through each element in arr
# for element in arr:
#     # If the element is completely divisible by 2, set the value to True, otherwise False 
#     if element % 2 == 0:
#         filter_arr.append(True)
#     else:
#         filter_arr.append(False)

# newarr = arr[filter_arr]

# print(filter_arr)
# print(newarr)

# #------------------------------------------------------------------------------
# import numpy as np

# arr = np.array([1, 2, 3, 4, 5, 6, 7])

# # Create an empty list
# filter_arr = []

# # go through each element in arr
# for element in arr:
#   # if the element is completely divisble by 2, set the value to True, otherwise False
#   if element % 2 != 0:
#     filter_arr.append(True)
#   else:
#     filter_arr.append(False)

# print("The array is: ", arr)

# newarr = arr[filter_arr]

# print(filter_arr)
# print("The numbers are odd: ", newarr)

#------------------------------------------------------------------------------
# Generate a random integer from 0 to 100

# from numpy import random

# x = random.randint(100)

# print(x)

# i = 0

# while(i < 100):
#     x = random.randint(10000)
#     print(x)
#     i += 1

#------------------------------------------------------------------------------
# Pseude Random Numbers
# Generate Random Float

# The random module's rand() method returns a random float between 0 and 1
# from numpy import random 

# i = 0
# while(i < 100):
#     x = random.rand()
#     print(x)
#     i += 1 

#------------------------------------------------------------------------------
# In numpy we work with arrays, and you can use the two methods from the above examples to make random arrays 

# Integers : The randint() method takes a size parameter where you can specify the shape of an array

# Generate a 1D array containing 5 random integers from 0 to 100

# from numpy import random 

# x = random.randint(1000, size = (5))

# print(x)

# from numpy import random 

# y = random.randint(1000, size = (100))

# print(y)

#------------------------------------------------------------------------------
# Generate a 2D array with 3 rows, each row containing 5 random integers from 0 to 100

# from numpy import random 

# x = random.randint(100, size = (3, 5))

# print(x)

#------------------------------------------------------------------------------
# The rand() method also allows you to specify the shape of the array

# Generate a 1D array containing 5 random float 

# from numpy import random 

# x = random.rand(5)

# print(x)

# y = random.rand(100)
# print(y)

#------------------------------------------------------------------------------
# Generate a 2D array eith 3 rows, each row containing 5 random numbers

# from numpy import random 
# y = random.rand(3 ,5)
# print(y)
# z = random.rand(3, 6)
# print(z)

#------------------------------------------------------------------------------
# Generate Random number from array 

# Return one of the values in an array 

# from numpy import random 
# x = random.choice([3,5,7,9])
# print(x)
# x = random.choice([78,595,632,1000,12524])
# print(x)

#------------------------------------------------------------------------------
# The choice() method also allows you to return an array of values 
# Add a size parameter to specify the shape pf the array

# Generate a 2D array that consists of the values in the array parameter (3,5,7, and 9)

# from numpy import random 
# x =random.choice([30,50,70,90], size = (3, 5))
# print(x)

# #------------------------------------------------------------------------------
# from numpy import random 
# x = random.choice([3,5,7,9], p = [0.0, 0.0, 0.0, 1.0], size = (100))
# print(x)

# # The sum of all probability numbers should be 1
# from numpy import random 
# x = random.choice([3,5,7,9], p =[0.1, 0.3, 0.6, 0.0], size = (3,5))
# print(x)

#------------------------------------------------------------------------------
# Randomly suffle elements of following array

# from numpy import random
# import numpy as np

# arr = np.array([1, 2, 3, 4, 5])
# random.shuffle(arr) 
# print(arr)
# The shuffle() method makes changes to the original array
#------------------------------------------------------------------------------
# Generate a random permutation of elements of following array

# from numpy import random 
# import numpy as np

# arr = np.array([1,2,3,4,5])
# print(random.permutation(arr))

#------------------------------------------------------------------------------
# import matplotlib.pyplot as plt
# import seaborn as sns

# sns.distplot([0, 10, 20, 30, 40, 50])

# plt.show()

#------------------------------------------------------------------------------

# import matplotlib.pyplot as plt 
# import seaborn as sns 

# arr = [10, 20, 30, 40, 50, 60]
# sns.distplot(arr, hist = False)
# plt.show()

#------------------------------------------------------------------------------
# Generate a random normal distribution of size 2x3

# from numpy import random

# x = random.normal(size = (2, 3))

# print(x)

#------------------------------------------------------------------------------
# Generate a random normal distribution of size 2 x 3 with mean at 1 and standard deviation of 2

# from numpy import random

# x = random.normal(loc = 1, scale = 2, size = (2, 3))

# print(x)

#------------------------------------------------------------------------------

# from numpy import random 
# import matplotlib.pyplot as plt
# import seaborn as sns 

# sns.distplot(random.normal(size = 50), hist=False)
# plt.show()

#------------------------------------------------------------------------------
# Given 10 trials for coins toss generate 10 data points 

# from numpy import random 
# import matplotlib.pyplot as plt
# import seaborn as sns 
 
# sns.distplot(random.binomial(n = 10, p = 0.5, size = 2000), hist=True, kde=False)
# plt.show()

#------------------------------------------------------------------------------
# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns 

# sns.distplot(random.normal(loc = 50, scale = 5, size = 1000), hist=False, label='normal')
# sns.distplot(random.binomial(n = 100, p = 0.5, size = 1000), hist=False, label='binomial')
# plt.show()

#------------------------------------------------------------------------------
# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns

# sns.distplot(random.normal(loc=50, scale=5, size=1000), hist=False, label='normal')
# sns.distplot(random.binomial(n=100, p=0.5, size=1000), hist=False, label='binomial')
# plt.show()

#------------------------------------------------------------------------------
# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns 
 
# sns.distplot(random.poisson(lam=2, size=1000), kde=False)
# plt.show()

#------------------------------------------------------------------------------

# from numpy import random 
# import matplotlib.pyplot as plt 
# import seaborn as sns 

# sns.distplot(random.normal(loc = 50, scale = 7, size = 1000), hist = False, label='normal')
# sns.distplot(random.poisson(lam = 50, size = 1000), hist=False, label='poisson')
# plt.show()

#------------------------------------------------------------------------------

# from numpy import random 
# import matplotlib.pyplot as plt
# import seaborn as sns

# sns.distplot(random.binomial(n = 1000, p = 0.01, size = 1000), hist=False, label='binomial')
# sns.distplot(random.poisson(lam = 10, size = 1000), hist=False, label='poisson')
# plt.show()

#------------------------------------------------------------------------------

# from numpy import random 

# x = random.uniform(size=(2, 3))
# print(x)

# #------------------------------------------------------------------------------
# # Visualization of Uniform Distribution 

# from numpy import random 
# import matplotlib.pyplot as plt 
# import seaborn as sns 

# sns.distplot(random.uniform(size = 1000), hist = False)
# plt.show()

#------------------------------------------------------------------------------

# # Draw 2x3 samples from a logistic distribution with mean at 1 and stddev 2.0
# from numpy import random

# x = random.logistic(loc = 1, scale = 2, size =(2,3))
# print(x)

# Visualization of logistic distribution 

# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns 

# sns.distplot(random.logistic(size = 1000), hist= True)
# plt.show()

#------------------------------------------------------------------------------

# from numpy import random
# import matplotlib.pyplot as plt 
# import seaborn as sns 

# sns.distplot(random.normal(scale = 2, size = 1000), hist= True, label='normal')
# sns.distplot(random.logistic(size = 1000), hist= True, label='logistic')
# plt.show()

#------------------------------------------------------------------------------
# Draw out a sample for dice roll 

# from numpy import random 

# x = random.multinomial(n = 6, pvals = [1/6, 1/6, 1/6, 1/6, 1/6, 1/6])
# print(x)

# #------------------------------------------------------------------------------

# from numpy import random 

# x = random.exponential(scale = 2, size = (5, 5))
# print(x)

#------------------------------------------------------------------------------
# Visualization of Exponential Distribution 

# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns 

# sns.distplot(random.exponential(size = 1000), hist= True)
# plt.show()

#------------------------------------------------------------------------------

# I am in The Chi Square Distribution 

# Draw out a sample for chi squared distribution with digree of freedom 2 with size 2x3

# from numpy import random

# x = random.chisquare(df = 2, size = (2, 3))
# print(x)

# #------------------------------------------------------------------------------

# # Visualization of Chi Square Distribution 

# from numpy import random 
# import matplotlib.pyplot as plt
# import seaborn as sns 

# sns.distplot(random.chisquare(df = 1, size = 1), hist=False)
# plt.show()

#------------------------------------------------------------------------------

# Rayleigh distribution is used in signal processing 
# It has two parameters: -Scale: (Standart Deviation) decide how flat the distribution will be default 1.0
# Size : The shape of the returned array

# from numpy import random 
# import matplotlib.pyplot as plt 
# import seaborn as sns 
  
# sns.distplot(random.rayleigh(size = 1000), hist=True)
# plt.show()

#------------------------------------------------------------------------------
# Pareto Distribution 

# from numpy import random

# x = random.pareto(a =  2, size = (3, 3))
# print(x)

# Visualization of Pareto Distribution 

# from numpy import random
# import matplotlib.pyplot as plt 
# import seaborn as sns 

# sns.distplot(random.pareto(a=2, size=1000), kde=False)
# plt.show()

#------------------------------------------------------------------------------
# from numpy import random 

# x = random.zipf(a = 2, size = (3, 3))
# print(x)

#------------------------------------------------------------------------------
# # Sample 1000 points but plotting only ones with value < 10 for more meaningful chart

# from numpy import random 
# import matplotlib.pyplot as plt
# import seaborn as sns 

# x = random.zipf(a = 2, size = 10000)
# sns.distplot(x[x < 10], kde = False)
# plt.show()

#------------------------------------------------------------------------------
# Without ufunc, we can use Python's built-in zip() method:
    
# x = [10, 2, 3, 4]
# y = [4, 5, 6, 7]
# z = []

# for i, j in zip(x, y):
#     z.append(i + j)
# print(z)

# x = [10, 20, 30, 40]
# y = [100, 100, 100, 100]
# z = []

# for i, j in zip(x, y):
#     z.append(i + j)
# print(z)

# # Numpy has a ufunc for this, called add(x, y) that will produce the same result 

# import numpy as np

# x = [10, 2, 3, 4]
# y = [40, 5, 6, 7]
# z = np.add(x, y)
# print(z)

#------------------------------------------------------------------------------

# import numpy as np 

# def myadd(x, y):
#     return x + y

# myadd = np.frompyfunc(myadd, 2, 1)
# print(myadd([1, 2, 3, 4], [5, 6, 7, 8]))

# #------------------------------------------------------------------------------

# import numpy as np

# def myadd(a, b):
#     return a + b

# myadd = np.frompyfunc(myadd, 2, 1)
# print(myadd([10, 20, 30, 40], [50, 60, 70, 80]))

# #------------------------------------------------------------------------------

# import numpy as np

# print(type(np.add))

# #------------------------------------------------------------------------------

# import numpy as np
# print(type(np.concatenate))

# #------------------------------------------------------------------------------

# import numpy as np

# if type(np.add) == np.ufunc:
#     print('add is ufunc')
# else:
#     print('add is not ufunc')

# if type(np.concatenate) == np.ufunc:
#     print('concatenate is ufunc')
# else:
#     print("concatenate is not ufunc")

# #------------------------------------------------------------------------------
# import numpy as np

# arr1 = np.array([10, 11, 12, 13, 14, 15])
# arr2 = np.array([20, 21, 22, 23, 24, 25])

# newarr = np.add(arr1, arr2)
# print(newarr)

# #------------------------------------------------------------------------------

# import numpy as np

# arr1 = np.array([10, 20, 30, 40, 50, 60])
# arr2 = np.array([20, 21, 22, 23, 24, 25])

# newarr = np.subtract(arr1, arr2)
# print(newarr)

# #------------------------------------------------------------------------------

# import numpy as np

# arr1 = np.array([10, 20, 30, 40, 50, 60])
# arr2 = np.array([20, 21, 22, 23, 24, 25])
# newarr = np.multiply(arr1, arr2)
# print(newarr)

# #------------------------------------------------------------------------------

# import numpy as np 

# arr1 = np.array([10, 20, 30, 40, 50, 60])
# arr2 = np.array([3, 5, 10, 8, 2, 33])

# newarr = np.divide(arr1, arr2)
# print(newarr)

# #------------------------------------------------------------------------------

# import numpy as np

# arr1 = np.array([10, 20, 30, 40, 50, 60])
# arr2 = np.array([3, 5, 6, 8, 2, 33])
# newarr = np.power(arr1, arr2)
# print(newarr)

# #------------------------------------------------------------------------------

# import numpy as np 

# arr1 = np.array([10, 20, 30, 40, 50, 60])
# arr2 = np.array([3, 7, 9, 8, 2, 33])
# newarr = np.remainder(arr1, arr2)
# print(newarr)

# #------------------------------------------------------------------------------

# import numpy as np

# arr1 = np.array([10, 20, 30, 40, 50, 60])
# arr2 = np.array([3,7,9,8,2,33])

# newarr = np.divmod(arr1, arr2)
# print(newarr)

# #------------------------------------------------------------------------------
# # Absolute values 

# import numpy as np

# arr = np.array([-1, -2, 1, 2, 3, -4])
# newarr = np.absolute(arr)
# print(newarr)

# #------------------------------------------------------------------------------

# import numpy as np

# arr = np.fix([-3.1666, 3.6667])
# print(arr)

# #------------------------------------------------------------------------------

# import numpy as np

# arr = np.around(3.1666, 1)
# print(arr)

# #------------------------------------------------------------------------------

# import numpy as np

# arr = np.floor([-4.9, 3.6667])
# print(arr)

# #------------------------------------------------------------------------------
# import numpy as np

# arr = np.ceil([-3.1666, 3.6667])
# print(arr)

#------------------------------------------------------------------------------
# Log at Base 2

# import numpy as np

# arr = np.arange(1, 100)
# print(np.log2(arr))

#------------------------------------------------------------------------------
# Log at Base 10

# import numpy as np

# arr = np.arange(1, 1000)
# print(np.log10(arr))

# #------------------------------------------------------------------------------
# # Natural Log, or Log at Base e

# import numpy as np

# arr = np.arange(1, 10)
# print(np.log(arr))

# #------------------------------------------------------------------------------
# # Log at Any Base 

# from math import log
# import numpy as np

# nplog = np.frompyfunc(log, 2, 1)
# print(nplog(100, 15))

# #------------------------------------------------------------------------------
# import numpy as np

# arr1 = np.array([1,2,3])
# arr2 = np.array([1,2,3])

# newarr = np.add(arr1,arr2)
# print(newarr)

# #------------------------------------------------------------------------------

# import numpy as np 

# arr1 = np.array([1,2,3])
# arr2 = np.array([1,2,3])

# newarr = np.sum([arr1, arr2])
# print(newarr)

#------------------------------------------------------------------------------

# Summation over an Axis 

# import numpy as np

# arr1 = np.array([10,20,30])
# arr2 = np.array([1,2,3])

# newarr = np.sum([arr1, arr2], axis=1)
# print(newarr)

# #------------------------------------------------------------------------------
# # Cummulative Sum 

# import numpy as np

# arr = np.array([1,2,3])
# newarr = np.cumsum(arr)

# print(newarr)

# arrnew = np.array([1,2,3,4,5,6])
# newarr = np.cumsum(arrnew)
# print(newarr)

# #------------------------------------------------------------------------------

# import numpy as np

# arr = np.array([1,2,3,4,5])
# x = np.prod(arr)
# print(x)

# # 1*2*3*4 = 24

# # Find the product of the elements of two array 

# import numpy as np

# arr1 = np.array([1,2,3,4])
# arr2 = np.array([5,6,7,8])

# x = np.prod([arr1, arr2], axis=1)
# print(x)

# #------------------------------------------------------------------------------

# import numpy as np

# arr = np.array([5,6,7,8])

# newarr = np.cumprod(arr)
# print(newarr)

# #------------------------------------------------------------------------------

# import numpy as np

# arr = np.array([10, 15, 25, 5])

# newarr = np.diff(arr)
# print(newarr)

# #------------------------------------------------------------------------------
# import numpy as np

# arr = np.array([10, 15,25,5])
# newarr = np.diff(arr, n=2)
# print(newarr)

# #------------------------------------------------------------------------------
# # LCM (Lowest Common Multiple)

# import numpy as np

# num1 = 4
# num2 = 5

# x = np.lcm(num1, num2)
# print(x)

# #------------------------------------------------------------------------------
# # Finding LCM in Arrays

# import numpy as np

# arr = np.array([3,6,9])

# x = np.lcm.reduce(arr)
# print(x)

# #------------------------------------------------------------------------------

# # GCD (Greatest Common Denominator)

# import numpy as np

# num1 = 6
# num2 = 9

# x = np.gcd(num1, num2)
# print(x)

# #------------------------------------------------------------------------------
# import numpy as np

# arr = np.array([20, 8, 32, 36, 16])

# x = np.gcd.reduce(arr)
# print(x)

# #------------------------------------------------------------------------------
# # Trigonometric Functions 

# import numpy as np

# x = np.sin(np.pi/2)
# print(x)

# arr = np.array([np.pi/2, np.pi/3, np.pi/4, np.pi/5])

# x = np.sin(arr)
# print(x)

# print(np.pi)

# #------------------------------------------------------------------------------

# # Convert Degrees into radians

# import numpy as np

# arr = np.array([90, 180, 270, 360])
# x = np.deg2rad(arr)
# print(x)

# # Convert Degrees into radians 

# #------------------------------------------------------------------------------

# import numpy as np

# arr = np.array([np.pi/2, np.pi, 1.5*np.pi, 2*np.pi])
# x = np.rad2deg(arr)
# print(x)

# #------------------------------------------------------------------------------

# # Find the angle of 1.0

# import numpy as np 

# x = np.arcsin(1.0)
# print(x)

# #------------------------------------------------------------------------------
# x = np.rad2deg(1.0)
# print(x)
# #------------------------------------------------------------------------------
# # Angles of each value in arrays 

# import numpy as np

# arr = np.array([1, -1, 0.1])

# x = np.arcsin(arr)
# print(x)
# #------------------------------------------------------------------------------

# import numpy as np 

# base = 3 
# perp = 4

# x = np.hypot(base, perp)
# print(x)
# #------------------------------------------------------------------------------

# import numpy as np

# x = np.sinh(np.pi/2)
# print(x)

# #------------------------------------------------------------------------------
# # Find cosh values for all of the values in arr

# import numpy as np

# arr = np.array([np.pi/2, np.pi/3, np.pi/4, np.pi/5])
# x = np.cosh(arr)
# print(x)

# #------------------------------------------------------------------------------
 
# import numpy as np

# x = np.arcsinh(1.0) 
# print(x)

# #------------------------------------------------------------------------------
# # Find the Each Value in Array 

# import numpy as np

# arr = np.array([0.1, 0.2, 0.5])
# x = np.arctanh(arr)
# print(x)

# #------------------------------------------------------------------------------
# import numpy as np

# arr = np.array([1, 1, 1, 2, 3, 4, 5, 5, 6, 7])
# a = np.unique(arr)
# print(a)

# #------------------------------------------------------------------------------

# import numpy as np 

# arr1 = np.array([1,2,3,4])
# arr2 = np.array([3,4,5,6])

# newarr = np.union1d(arr1, arr2)
# print(newarr)

# #------------------------------------------------------------------------------
# # Finding Intersection 

# import numpy as np

# arr1 = np.array([1, 2, 3, 4])
# arr2 = np.array([3, 4, 5, 6])

# newarr = np.intersect1d(arr1, arr2, assume_unique=True)
# print(newarr)

# #------------------------------------------------------------------------------

# import numpy as np

# set1 = np.array([1,2,3,4])
# set2 = np.array([3,4,5,6])

# newarr = np.setdiff1d(set1, set2, assume_unique=True)
# print(newarr)

# #------------------------------------------------------------------------------
# import numpy as np 

# set1 = np.array([1,2,3,4])
# set2 = np.array([3,4,5,6])

# newarr = np.setxor1d(set1, set2, assume_unique=True)
# print(newarr)

#------------------------------------------------------------------------------
# NumPy Tutorial

# import numpy as np

# a = np.array([1, 2, 3], dtype = 'int32')
# print(a)
# b = np.array([[9.0, 8.0, 7.0],[6.0, 5.0, 4.0]])
# print(b)

# # Get dimension 
# print(a.ndim)  
# print(b.ndim)
# print(a.shape)
# print(b.shape)

# # Get Type 
# print(a.dtype)
# print(b.dtype)

# # Get size
# print(a.itemsize)  # 4 Bytes
# print(b.itemsize)  # 8 Bytes

# # Get total size 
# print(a.nbytes) 
# print(b.size)

# a = np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])

# print(a)

# # I could prove that
# print(a.shape)
    
# # Get a specific element [r, c]
# print(a[1,-1])

# # Get a specific row 
# print(a[0, :])    
# print(a[1, :])    

# # Get a specific column 
# print(a[:, 6])

# # Getting a little more fancy [startindex:endindex:stepsize]
# print(a[0, 1:-1:2])    

# a[0, 3] = 1000
# print(a)
 
# a[:,2] = 5   
# print(a)
# a[0:] = 100
# print(a)
# a[:,2] = 5   
# print(a)
# a[:,1] = 1   
# a[:,2] = 2   
# print(a)
# a[:,0] = 0   
# print(a)

# a[:,2] = [1,2]
# print(a)

# # 3D Example
# array_3D = np.array([[[1,2],[3,4]],[[5,6],[7,8]]]) 
# print(array_3D)

# # Get specific element (work outside in)

# print(array_3D[0,1,1])
# print(array_3D[0,0,0])
# print(array_3D[0,0,1])
# print(array_3D[0,1,0])
# print(array_3D[1,1,1])
# print(array_3D[1,0,1])

# # replace 
# print(array_3D[:,0,:])

# array_3D[:,1,:] = [[9,9],[8,8]]

# print(array_3D)

# # All 0s matrix
# print(np.zeros((2, 3, 3, 2)))

# # All 1s matrix
# all_1s = (np.ones((4,2,2), dtype='int32'))
# print(all_1s)
# print()

# # Anu another number 
# print(np.full((10, 10), 99, dtype='float32'))

# # Any other number (full_like)
# a = np.array([[1,2,3,4,5,6,7],[8,9,10,11,12,13,14]])
# print(np.full_like(a, 10))

# a = np.full_like(a, 150)
# print(a)

# print(np.random.rand(4,2,3))

# # Random decimal number 
# print(np.random.random_sample(a.shape))

# print(np.random.rand(4,2))

# # Random integer values     
# print(np.random.randint(100, size=(3,3)))
# print(np.random.randint(-500,1000, size=(10,10)))

# # the identity matrix -- In Turkish: Birim Matris
# print(np.identity(10))

# # Repeat an array
# arr = np.array([[1,2,3]])
# r1 = np.repeat(arr, 3, axis=0)
# print(r1)   
    
# output = np.ones((5,5))    
# print(output)
    
# z = np.zeros((3,3))
# z[1,1] = 9    
# print(z)
# output[1:-1,1:-1] = z    
# print(output)
    
# # Be careful when copying arrays 
# a = np.array([1,2,3])
# b = a.copy()
# print(b)
# b[0] = 100
# print(b)    
# b[1] = 100
# b[2] = 100
# print('This is b: ', b)
# print("This is a: ", a)
    
# arrayOne = np.array([1,2,3])    
# arrayTwo = arrayOne
# print('This is arrayTwo: ', arrayTwo)
# print('This is arrayOne: ', arrayOne)
# arrayTwo[0] = 1000     
# print('This is arrayTwo: ', arrayTwo)
# print('This is arrayOne: ', arrayOne)
# arrayOne = np.array([1,2,3])

# arrayTwo = arrayOne.copy()    
# arrayTwo[0] = 1000     
# print('This is arrayTwo: ', arrayTwo)
# print('This is arrayOne: ', arrayOne)

# #------------------------------------------------------------------------------
# # Mathematics

# a = np.array([1,2,3,4])    
# print('This is a :', a)
# a = a / 2
# print('This is divided by two all elements in the array: ', a)    
# b = np.array([2, 2, 4, 4])     
# print(a + b)
# a = np.array([1,2,3,4])    
# print(a ** 2 )    
# print(a.dtype)    

# # Take the sin 
# print(np.tan(a))    

# a = np.ones((2,3))
# print(a)
     
# b = np.full((3,2), 2)  
# print(b)   

# z = np.  (a,b)    
# print(z)
    
# # Find determinand  
# c = np.identity(3)
# print(np.linalg.det(c))

# c = np.ones((3,3), dtype='int32')
# print(c)
# print(np.linalg.det(c))
    
# #------------------------------------------------------------------------------
# # Statistic

# stats = np.array([[10,20,30],[40,50,60]])
# print(stats)

# print(np.max(stats, axis=1))
    
# print(np.sum(stats, axis=0))    
    
# # Reorganizing arrays 

# # before = np.array([[1,2,3,4],[5,6,7,8]])
# # print(before)

# # after = before.reshape((2, 3))
# # print(after)
    
# # Vertically stacking vectors

# v1 = np.array([1,2,3,4])
# v2 = np.array([5,6,7,8])

# newarr = np.vstack([v1, v2,v2,v2,v1])    
# print(newarr)

# # Horizontal stacks are pretty similar 

# h1 = np.ones((2,4))
# h2 = np.zeros((2,2))    
   
# print(h1) 
# print(h2)
    
# horizontalStack = np.hstack((h1,h2))
# print(horizontalStack)

# #-----------------------------------------------------------------------------
# # Load data from file 
# # Miscellaneous
 
# # print(np.genfromtxt(r'C:\Users\User\Desktop\data.txt', delimiter=','))

# fileData = np.genfromtxt(r'C:\Users\User\Desktop\data.txt', delimiter=',')
# print(fileData.astype('int32'))
# fileData = fileData.astype('int32')
# # print(fileData)

## Boolean Masking and Advanced indexing 

# print(fileData > 50)
# print(fileData[fileData > 50])

# You can index eith a list in Python 

# a = np.array([1,2,3,4,5,6,7,8,9])
# print(a[[1,2,8]])

# print(np.all (fileData > 50, axis=1))
 
# print((~ (fileData > 50) & (fileData < 100)))

# custom_matrix = np.array([[1, 2, 3, 4, 5],
#                           [6, 7, 8, 9, 10],
#                           [11,12,13,14,15],
#                           [16,17,18,19,20],
#                           [21,22,23,24,25],
#                           [26,27,28,29,30]])

# print(custom_matrix)
# b = custom_matrix[2:4, 0:2]
# print(b)
# c = custom_matrix[[0,1,2,3], [1,2,3,4]]
# print(c)
# d = custom_matrix[[0,4,5], 3:]
# print(d)

# import numpy as np 
  
# my_array = np.arange(8)
# print(my_array)
# print(type(my_array))
# my_array = np.arange(3, 8)
# print(my_array)
# my_array = np.arange(-1, 9.25, 0.5)
# print(my_array)

# # arrays from list 

# from_list = np.array([1,2,3], dtype = np.int8 )
# print(from_list)
# print(type(from_list))
# print(type(from_list[0]))

# # 2D array

# from_list = np.array([[1,2,3],[4,5,6]], dtype = np.int8)
# print(from_list)
# print(type(from_list))

# array_2d = np.array((np.arange(0, 8, 2), np.arange(1, 8, 2)))
# array_2d = array_2d.reshape((2, 2, 2))

# print(array_2d)
# #print("1D shape: ", my_array.shape)
# print("2D shape: ", array_2d.shape)

# # Empty arrays 
# # empty_array = np.zeros((2,2))
# # empty_array = np.ones((2,2))

# # empty_array = np.empty((2,2,2))
# # print(empty_array)


# eye_array = np.eye(3 )
# eye_array[eye_array == 0] = 2
# eye_array[eye_array < 2] = 9
# eye_array[2:] = 3
# eye_array[1:, :2] = 4
# print(eye_array, "\n\n")

# sorted_array = np.sort(eye_array, axis=0, kind="heapsort")
# print(sorted_array)

# # copy arrays 
# my_view = sorted_array.view()  # In this situation, the original value of sorted array is effected
# my_copy = sorted_array.copy()  # In this situation, the original value of sorted array is not effected 

# my_view = my_view.reshape((3,3,1))
# print(my_view, "\n")
# print(sorted_array)

#------------------------------------------------------------------------------

# NEW NUMPY COURSE

# d = {'1', 'A'}

# a = np.array([1,2,3,4,5])
# print(a)
# print(a[1])
# print(a[1:])
# print(a[:-2])

# a[0] = 110
# a[2] = 110
# a[3] = 1100
# a[4] = 11000

# print(a)

# # multi-dimentional arrays 

# a_mul = np.array([[[1,2,3,1],
#                    [4,5,6,1],
#                    [7,8,9,1]],
#                   [[1,1,1,1],
#                    [1,1,1,1],
#                    [1,1,1,1]]])

# print(a_mul.shape)      # (2, 3, 4) = 24  
# print(a_mul.ndim)       # 3 will give us number of dimensions 
# print(a_mul.size)       # 24, the size of whole array, this will give us the amount of elements 
# print(a_mul.dtype)

# a = np.array([[1, 2, 3],
#               [4, d, 6],
#               [7, 8, 9]], dtype = "<U7")

# print(a.dtype)
# print(type(a[1][0]))

# a = np.full((10,10,10,10 ), 10)
# print(a)

# a = np.zeros((10,5,2))
# print(a)

# a = np.ones((10,5,2))
# print(a)

# a = np.empty((5,5,5))
# print(a)

# x_values = np.arange(0, 1005, 5)
# print(x_values)

# x_values = np.linspace(0, 1000, 1001)
# print(x_values)


# print(np.nan)
# print(np.inf)

# print(np.sqrt(-1))
# print(np.array([10]) / 0)

# a = np.array([[10,20,30,40,50,60],
#               [70,80,90,100,110,120],
#               [130,140,150,160,170,180],
#               [180,190,200,210,220,230]])

# try:
#     np.savetxt(r"C:\Users\User\Desktop\data.txt", a, delimiter=',')
# except:
#     print("This is an Error")

# a = np.array([[0,1,2,34,56,8],
#               [12,10,12,141,52,63]])

# # print(a)
# np.savetxt(r"C:\Users\User\Desktop\data.txt", a, delimiter=",")

# a = np.loadtxt(r"C:\Users\User\Desktop\data.txt", delimiter=',')
# print(a) 
 
#------------------------------------------------------------------------------
# Another numpy Course 
 
# INDEXING

# import numpy as np

# # Let's start 1-D array
# arr1 = np.array([2,3,1,5,3,2,6])

# # print(arr1[6])

# # arr1[6] = 1000
# # print(arr1)

# # I can also perform operation 
# print(arr1[1] - arr1[3])

# # Lets move on to 2D array
# arr2 = np.array([[1,2,3,4],[5,6,7,8]])
# print('last element in second row :', arr2[0,1])
# # print('second element in second row :', arr2[1,1])

# # # Let's move on 3D array
# # # Lemme just create a 3D arrat first 
# # print("last element in the second row is: ", arr2[-1,-1])
# # print(arr2)
# # print("last element in the second last element is: ", arr2[-2,-2])

# # # This was all negative indexing 
# # # Create a 1D array and access the last element by using positive indexing
# # # negative indexing 

# # import numpy as np 

# # arr0 = np.array(32)
# # arr1 = np.array([1,2,3,4])    
# # arr2 = np.array([[1,2,3,4],[2,3,4,1]])

# # print("The dimeonsion of the first array:",arr0.ndim)
# # print("The dimeonsion of the second array:",arr1.ndim)
# # print("The dimeonsion of the third array:",arr2.ndim)

# import numpy as np 

# arr = np.array([1,2,3,4,5])

# # Slice elements from index 1 to index 5 

# print(arr[1:4])

# # It has included the element at index 1 
# # It does not include the element at index 4 
# # so in general when we write arr[start:end]
# # Start will be included in result while and wont be included in the results 
# # Let's see what happens when we don't pass start 
# print(arr)
# print(arr[:2])

# # Let's see what happends when we don't pass end 
# print(arr[1:])

# # Here we did not pass the step size so bu default it is taken as 1 
# # Now let's pass step size 
# arr1 = np.array([1,2,3,4,5,6,7,8,9,0])
# print(arr1)
# print(arr1[0:4:1])
# print(arr1[0:4:2])
# print(arr1[0:8:2])

# # here we return every other element from index 0 to 4 in array 1 and from 
# # index 0 to 8 in array 2 

# # now let's see how to return every other element in the entire array 
# print(arr1[::2])

# # now let's start a 2D array:
# arr2 = np.array([[1.1,2,3,4],[5,6,7,8]])
# print(arr2)
 
# # slice elements from index 1 to index 3 (not included) in second row 
# print(arr2[1,1:3])
# print(arr2[0,1:3])

# # similarly we can slice 3D array 
# # assignment: create and slice a 3D array 
 
# # now can we slice with negative indexes?
# # sure we can 
# # I am just gonna print the existing array 

# print(arr1)

# # lets slice from index -3 to index -1
# print(arr1[-4:-1])

# print(arr2.dtype)

# # #------------------------------------------------------------------------------
# # import numpy as np

# # arr = np.array(["pen", "banana", "chalk"])
# # print(arr.dtype)

# # # lets take one more example

# # arr1 = np.array([1,2,3,4], dtype='int64')
# # print(arr1.dtype)

# import numpy as np 

# # lets create an array with data type 4 bytes integer 
# arr = np.array([5,8,9,10], dtype = 'i8')  # 4bytes integer 
# print(arr)
# print(arr.dtype)

# # now lets take one more example 
# # lets create an array with data type string 
# arrr2 = np.array([1,2,3,4] , dtype = 'S')
# print(arrr2)
# print(arrr2.dtype)

# # now lets see what happens when datatype cant be converted 
# arr1 = np.array([1, 2, 5], dtype = i4)

# import numpy as np

# arr = np.array([1.1, 2.1, 3.1])
# new = arr.astype('i')
# print("existing array is (float):", arr)
# print("data type of existing array:",arr.dtype)
# print("new array is (int):", new)
# print("data type of new array:",new.dtype)

# # now I am going to import numpy 

# import numpy as np 

# # now I am gonna create an array 
# arr = np.array([1.2, 2.2, 7.3])
# new = arr.astype(int)

# print("The existing array (float): ", arr)
# print("The existing arrays data type:", arr.dtype)
# print("The new array (int):", new)
# print("The new arrays data type:", new.dtype)

# # change data type from integer to boolean 
# import numpy as np

# arr = np.array([10,14,14,11,2])
# print(arr)
# print(arr.dtype)

# new = arr.astype(bool)

# print(new.dtype)
# print(new)

# # these are boolean values

# print()

# import numpy as np

# arr = np.array([1,2,3,4,5])
# x = arr.view()
# print(arr)
# print(x)

# # now let's make a change to original array 

# arr[0] = 69

# print(arr)
# print(x)

# # We can see that view is affected by the changes made to the original array 
# # now lets move on to copy 

# y = arr.copy()
# print(y)
# print(arr)
# print(x)

# # let's make change one more time 
# arr[2] = 100
# print(arr)
# print(y)
# print(x)

# So The copy y is not affected by the changes while the view x is affected 

# We know that copies own data 
# and view does not own the data 

# import numpy as np

# arr = np.array([1,2,3,4,5,6])

# x = arr.view()
# y = arr.copy()

# print(x.base)
# print(y.base)

# # so x.base returns us the original array.

# # Array shape 

# import numpy as np

# # Starting with 0-D array 
# arr0 = np.array(19)        # 0-D array
# print(arr0)
# print(arr0.shape)

# # 1-D array
# arr1 = np.array([1,2,3,4,5,6,7,8,9])      # 1-D array
# print(arr1)
# print(arr1.shape)

# # 2-D array 
# arr2 = np.array([[1,2,3,4],[5,6,7,8]])
# print(arr2)
# print("The shape of the arr2 (2 rows and 4 columns: (2x4)): ",arr2.shape)

# # 4-D array 
# arr3 = np.array([[[[1,2,3,8,56,45,1525,1254,254,2,54,2,454,2],
#                    [10,20,30,80,5600,450,15250,12504,2054,2,54,2,454,2]]],
#                  [[[1,2,3,8,56,45,1525,1254,254,2,54,2,454,2],
#                    [1,2,3,8,56,45,1525,1254,254,2,540,20,454,2]]]])
# print(arr3)
# print(arr3.shape)

# # 4-D array 
# arr4 = np.array([[[[1,2,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4],[1,2,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4]]],
#                  [[[1,2,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4],[1,2,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4]]]])

# print(arr4)
# print(arr4.shape)

# Pandas is a Python Library.
# Pandas is used to analyze data.
# We have created 14 tutorial pages for you to learn more about Pandas
# Pandas is a Python Library used for working with data sets.

# import pandas 

# mydataset = {
#     'cars': ["BMW", "Volvo","Ford"],
#     'passing': [3, 7, 2]
# }

# myvar = pandas.DataFrame(mydataset)
# print(myvar)

# Creating a simple Pandas Series from a list 

# import pandas as pd 

# a = [1,7,28,58,65,2,10,23,2,0]

# myvar = pd.Series(a)
# print(myvar)

# print(myvar[0])

# import pandas as pd 

# a = [1, 7, 2]
# myvar = pd.Series(a, index = ["x", "y", "z"])
# print(myvar)
# print(myvar["z"])

#-------------------------------------------------------------------------------
# Pandas DataFrames 

# what is a DataFrame?

# A Pandas dataframe is a 2 Dimensional data structure, like a 2-D array, or a 
# table with rows and columns  

# create a simple dataframe 

# import pandas as pd 

# data = {
#     "calories": [420, 380, 390],
#     "duration": [50, 40, 45],
#     "Metehan": [85,996,85]    
# }

# # Load data into a DataFrame object 
# df = pd.DataFrame(data)
# print(df)

# # refer to the row index 
# print(df.loc[0])
# print(df.loc[1])
# print(df.loc[2])

# # This example returns a Pandas Series 
# # use a list of indexes 

# print(df.loc[[0]])

# Note: When using [], The result is a Pandas DataFrame 

# Add a list names to give each row a name 

# import pandas as pd

# data = {
#      "calories": [150, 380, 390],
#      "duration": [50, 58, 96]      
# }

# df = pd.DataFrame(data, index = ["day1","day2","day3"])
# # # print(df)

# # # refer to the named index 
# # print(df.loc["day2"])

# import pandas as pd 

# df = pd.read_csv(r'C:\Users\User\Downloads\data.csv')
# print(df.to_string())

# # Tip: use to_string() to print the entire DataFrame 

# import numpy as np

# arr = np.array([1,0,3,0,1])
# print(arr)
# print(arr.dtype)
# new = arr.astype(bool)
# print(new)
# print(new.dtype)

# import numpy as np

# # starting with 0D array

# arr0 = np.array(19)
# print(arr0)
# print(arr0.shape)

# # empty tuple 
# # 1D array 

# arr1 = np.array([1,2,3,4,5,6,7,8,9])
# print(arr1)
# print(arr1.shape)
 
# # 2D array 

# arr2 = np.array([[1,2,3,4],[5,6,7,8]])
# print(arr2)
# print(arr2.shape)

# # 3D array
# arr3 = np.array([[[1,2,3],[2,3,4]],[[1,3,2],[3,4,2]]])
# # print(arr3)
# # print(arr3.shape)

# import numpy as np

# # reshape from 1d to 2d

# # arr = np.array([1,2,3,4,5,6,3,2,1,2,3,4])

# # convert the 1d array with 12 elements into a 2d Array 
# # newarr = arr.reshape(4, 3)
# # print(newarr)

# # so we have 4 rows with 3 elements each 
# # reshaoe from 1d to 3d 

# # newarr = arr.reshape(2,3,2)
# # print(newarr)
 
# # observation?
# # product of parameters = number of elements in 1 d array 

# # Can we reshape into any shape 
# # the answer is no 
# # So, we can not reshape into any shape 

# # Let's see an example 

# # Lemme create an array
 
# arr = np.array([1,2,3,4,5,6,7,8])

# # it has 8 elements 

# # We can make a 2D array with 4 rows and 2 columns
# # We can make a 2D arrat with 2 rows and 4 columns 
# # We can't make a 2D array with 3 rows and 4 columns because that would require 3*4 = 12 
# # elements but we have only 8 elements 

# arrnew = arr.reshape(4, 2)  # 4 rows and 2 columns 
# print(arrnew)

# arrnew = arr.reshape(2, 4) # 2 rows and 4 columns
# print(arrnew)

# arrnew = arr.reshape(8,1  )
# print(arrnew)

# import numpy as np

# arr = np.array([1,2,3,4,5,6,7,8,9]) 
# print(arr.reshape(3, 3).base)

# import numpy as np 

# arr = np.array([1,2,1,3,2,4,2,3])
# newarr = arr.reshape(2, 2, -1)
# print("original array:", arr)

# print("automatically calculeted array: ", newarr)
# # print(newarr.shape)

# import numpy as np

# # lemme create a 2D array 

# arr2 = np.array([[1,2,3,4],[5,6,7,8]])

# print(arr2)
# print("shape of the original array:", arr2.shape)
# newarr = arr2.reshape(-1)
# print(newarr)

# arr3 = np.array([[[[1,2,3,4],[5,6,7,8],[7,8,9,52],[25,36,58,41]]]])
# print(arr3)
# print(arr3.shape)
# newarr = arr3.reshape(-1) # Flattened array
# print(newarr)
# # print(newarr.shape)

# import numpy as np 

# # Let's create a 2d array first 

# arr2 = np.array([[1,2,3,],[4,5,6]])
# print(arr2,"\n")

# print(np.transpose(arr2))

# arr3 = np.array([[[1,2,3,4,5],[6,7,9,8,10]],[[11,12,13,14,15],[16,17,18,15,10]]])
# print(arr3, "\n")
# print(np.transpose(arr3))
# print(arr3.shape)

import numpy as np 

# let's create a 1D array first 
arr = np.array([1,2,3,4,5,6,8,8])
# now let's reshape this array
x = arr.reshape(4,2)
# now let's print the original array, array after reshaping and the transpose original array
print("original array : ", arr)
print("after reshaping : ", x)

print(x)
print(np.transpose(x))

# So we have fulfilled the requirements of the question 
x = 50 
print(x)
x = 60.6
print(x)
x = "hello world"
print(x)
x = ["geek", "for", "geeks"] # list
print(x)
x = ("geek", "for", "geeks") # tuple
print(x)
a = 5
print(type(a))
b = 5.0
print(type(b))
c = 2 + 4j
print(type(c))

s = 'welcome to the geeks wprld'
print(s)

# check data type
print(type(s))

# Access string with index
print(s[1])
print(s[2])
print(s[3])
print(s[0])

a = []

a = [1, 2, 3]
print(a)

b = ["geeks", "for", "geeks", 4, 5]
print(b) 
a = ["geeks", "for", "geesk"]
print("acessing element from the list")
print(a[0])
print(a[2])

# initialize empty tuple 
tup = ()

tup1 = ("geeks", "for")
print("\nTuple with the use of string: ", tup1)

tup1 = (1, 2, 3, 4, 5, 6)

print(tup1[0])
print(tup1[-1])
print(tup1[-3])

print(type(True))
print(type(False))

if 1: 
    print("1 is truthy")

if not 0: 
    print("0 is falsy")

s1 = set()
s1 = set("geeksforgeeks")
print("set with the use of the string: ", s1)
s2 = set(["geeks", "for", "geeks"])
print("set with the use of list: ", s2)
print("---------------------------------------------------------")
set1 = set(["geeks", "for", "geeks"])
print(set1)

# loop through set
for i in set1:
    print(i, end = " ")  # prints elements one by one 
print("geeks" in set1)

d = {}

d = {1: "geeks", 2: "for", 3: "geeks"}
print(d)

# creating dictionary using dict() constructor
d1 = dict({1: "geeks", 2: "for", 3: "geeks"}) 
print(d1)

d = {1: "metehanGencer", "name": "for", 3: "geeks"}

print(d['name'])

# accessing a element using get 
print(d.get(1))

a = 10.5
b = -3.14
c = 2.0
d = 1.23e4 # Scientific notation (1.23 x 10^4 = 12300.0) 
e = 5e-3        # Scientific notation (5 x 10 ^ -3 = 0.005)
print(a,b,c,d,e)

f = 2.75 
ratio = f.as_integer_ratio()
print(ratio)

f = 5.5
print(f.conjugate())

s = "0x1.91eb851eb851fp+1"
a = float.fromhex(s)
print(a)     

f = 3.14
print(f.hex())

print((4.0).is_integer())
print((4.5).is_integer())

f = -7.3
print(f.__abs__())
print(abs(f))

a = -10.152
print(a.__abs__())

a = 5.5
b = 2.2
print(a.__add__(b))
print(a+b)

a = 10.5
b = 3.2

print(a.__sub__(b))
print(a-b)

a = 4.2
b =     2.0

print(a.__mul__(b))
print(a*b)

a = 7.5 
b = 2.5
print(a.__floordiv__(b))
print(a/b)

a = 10.5
b = 4.0

print(a.__mod__(b))
print(a%b)
a = 3.0
b = 2.0

print(a.__pow__(b))
print(a ** b)

f = 3.14159
print(f.__round__(2))
print(round(f, 2))      # same as line 7948

#------------------------------------------------------------------
# display the power of 2 using anonymous function 

#terms = 10 

# uncomment code below to take input from the user 
terms = int(input("How many terms? "))

# use anonymous function 
result = list(map(lambda x: 2 ** x, range(terms)))
print("New Code********************")
print("The total terms are: ", terms)
for i in range(terms):
    print("2 raised to power", i, "is", result[i])




































































































        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
















































































































































































































































































