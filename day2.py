"""
Tokens --> Tokens are the building blocks for a Script..
Keywords,Literals,Identifiers,Punctuators,Variables,Operators...

Keywords ---> Keywords are the reserved words in Python
There are 35 Keywords in Python,which have their own meaning..
if,else,for,while,True,False,None etc...
All Keywords are lowercase except True,False,None..

Variables --> It is a storage placeholder.It is a namedmemorylocation...
which holds the value...
We can even use underscore as a variable,we can start with uppercase,lowercase
but we cannot start with a number,symbol,we also cannot have spaces in between

name = "Saketh"
place = "Vizag"
batch = "PFS-DA-VSP-010"
age = 9
print(name)
print(age)
#print(pavan #it raises Syntax Error as we didnot close the brace
print(place)
#print(pavan)
#print(Batch) #NameError as we have given caps --> Python is case-sensitive##
#1batch = 'da' #you cannot use symbols
#^batch = 'da'
email_id = 'saketh@codegnan.com' #we use underscores to combine multiple wprds
print(email_id)
_ = 5 #underscore as a temp variable
print(_)
#True = 45 #cannot use Keywords as variable names
#print(True)

#Multiassignment of variables
a=10
a,b = 'a','codegnan'
#print(a)
#print(b)
#a,b = 10,4,'poll' #ValueError
#print(a)
#a,b = b,a;print(a)
#print(b)
a,b,c,d = 9,4.5,'codegnan',True
print(d)
#a,b,c,d = 9,4.5,'codegnan',true #raises NameError
#print(d)
a,b,c = "Codegnan",9,45
print(a)
#Identifiers -->Names given to variables,functions,classes,modules.....
#They also follow the rules of variables...


#Literals,Punctuators,Operators..

#Literals --> These are the constants assigned to a variables
name = "Codegnan"
age = 9
price = 45.54;
validation = True
print(price)
print(type(price)) #returns the datatype of an object
print(type(validation))

#Punctuators --> They help us in storing data --> [],(),{}
#[] --> Lists,() --> Tuples,{} --> dictionaries and sets

#Operators --> Operators perform operations over operands
# +, - , *, /,**,% (modulus), //

price = 1250
discount = 0.10
tax = 0.05
bill = (price - (price*discount))
final_bill = bill + (bill*tax)
print(final_bill)

#Datatypes --> Built-in datatypes --> Numeric datatypes,Boolean datatype
#None type,Sequences (Collections) -->strings,Lists,Tuples,Sets,Dictionaries
#(Mapping)
#Python by default allows type (Implicit)

#Numeric --> int,float,complex
#integer --> fixed quantities 0-9 --> base10
age = 32
print(age)
print(type(age))

#float --> discount,prices,temp,pressure,humidity...
discount = 0.5
temperature = 33.5
pressure = 1.56
rainfall = 12.5
print(rainfall)
print(type(rainfall))

i4 = 23
data = 2+i4
print(data)
#complex --> real and imaginary
#so i is not needed we use j
data = 2+3j
print(data)
print(type(data))

#Boolean --> Validations True/False
valid = True
print(valid)
print(type(valid))
"""
#Typecasting -->Converting one type to another type
#int -->float,complex,bool
#Every built-in datatype is a built-in function..
age = 9
b = float(age)
print(b)
print(type(b))
c=float()
print(c)
d=complex(age) #converting to complex type...
print(d)
e = bool(age)  #bool(anything) --> True,bool(nothing) --> False
print(e)
print(type(e))
















































































































































