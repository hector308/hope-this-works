#comments in PYthon start with the '#' symbol,
#The purpose of comments is to explain
# the code and make it more understandable for humans.
#Comments are ignored by the python interpreter.
#they are notes for anyone reading the code.

#variables are used to store values.
#variables cannot start with a number
#no spaces in variable names
#no special characters except _
name= "Alice" #this is a string variable
#string variables are used to store text data
#noted by the quotation marks artound the text.
age=30 # this is an integer variable
#integer variables are used to store whole numbers
height=5.5 #this is a float variable
#float variables are used to store decimal numbers
is_student=True #this is a boolean variable
#boolean variables are used to store a True or False values.
print("Name:", name)
print ("Age:", age)
print ("Height:", height)
print ("Is student:", is_student)

#when we make sentences in python
#we can use the + symbol to join strings together
print( "Hello, my name is "+ name + "I am "+str(age)+"years old and I am "+str(height)+ " feet tall and "+ str(is_student))
#NoteL we use the str() function to convert the integer 'age' to a string
#So we can concentrate it with other strings.
#this is the old or classic way of formatting strings in python,
#there are newer metthods like f-strings and the format() method
print (f"My name is {name}, I am {age} years old and {height} feet tall.")
#challenge: create 5 more strings using f strings
date="2024-06-15"
weather="sunny"
mood="happy"
hobby="painting"
city= "New York"
print (f"It is {date} and the weather is {weather}, I am {mood} and are {hobby} in {city}.")
print (hobby)
print (f"hi my name is {name}.")