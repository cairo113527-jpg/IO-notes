### Output ###
# To display text in the console, we can use the print() function.
print()

# The print function can print different types of data like strings and integers.
print("string")
print(10  + 3)
# we can print multiple things in one print statement by separating them with commas.
# By default, the print function will separate the values with a space, but we
# can change this by providing a separator argument.
print("string", 100 + 3)
print(  "string", 100 + 3, sep="-")

#sometimes we may want to write a quote in our strings. if we just put quotation
# marks, it will cause some errors. To fix this we must use the escape character,
# backslash \. Backslash is located underneath the backspace key.
print("Now i can write quotes \" And they will not cause any problems\".")

# if we want our text to go to the next line we can use the new line character \n
# By default, the print function inserts a newline at the end, but we can change
# this by providing an ending argument.
print("Line 1\n Line 2\n Line 3")
print("This line should be below line 3.")

print("Line 1", end="-")
print("This line should be below line 1.")

### Variables ###
# in order to store information to use later in our code, we use variables.
# Variables can contain letters, numbers, and underscores, but they must either
# start with a letter or an underscore. They also cannot be any of the special\
# keywords life if, for, def, ect. Variables are also case-sensetive.
Var_1 = "I am Var_1"
Var_1 = "I am Var_1. case matters."
print(Var_1, Var_1)

# In python, we can use fstrings to make it easier to insert variables in the middle
# of our strings. we create an fstring by placing the character f before the quotes
# in our string. we then use curly braces to insert our information.
Word = "this string is stored in a variable called word."
num = 7
print(f"inserting the variable word here: {Word}\ninserting the variable num here: {num}")
print(f"we can also insert numbers without variables like this {25}.\n0r equations {9+10}")
print(f"we can also insert strings directly {"this is just extra work"}")

# if your string are getting too long, you can hit enter to go down to the next line.
# this will only affect the code. if you want to affect the output in the console.
# you will need to user the newline character.
print("really long string that goes way past the grey line and should probably be split into multiple lines to make editing")

print(" this line is also really long, but we have seperated it into multiple lines to help make reading and editing")
    "our ode is easier. we did not place any newline characters here, so it will still look bad in the"

print("this line is also really long, but we have seperated it into multiple lines to help make reading and editing")
    "our codes a lot easier. this time we did place newline character here, so it will look like it does in the\n ")

### input ###
# to get information from the person using the program we can use the input() function.
#The input function will display what we write for it's prompt, then wait for the user to hit the
# enter key
input("please hit enter.")

# By default, the input function does not include a newqline character at the end of
# the string
input("The words you type will be right next to this.")
input("The words you type will be under this.\n")

# unless we save the return value from the input function to a variable,
# the information that the user types will just be erased.
input("The words you type will not be remembered.\n")
response = input("The words you type will be saved to a variable called response."
                 "and can be printed later.\n")
print(f"you typed: {response}")

# the input function returns anything the user types as a string. number
# will be considered strings. when trying to add two strings together they
# will be concatenated
num1 = input("please enter a number.\n")
num2 = input("please enter a number.\n")
print(f"if i try to add {num1} and {num2}, they will ne concatenated likes this : {num1 + num2}")

# To get the numbers that the user types into a workable format we can use
# the int() function to convert them. make sure to specify that the user should
# not type any commas because they will cause the program to crash.
num1 = input("please enter a number.\n")
num2 = input("please enter a number.\n")

num1 = int(num1)
num2 = int(num2)

print(f"if i try to add {num1} and {num2}, they will be added properly: {num1 + num2}")