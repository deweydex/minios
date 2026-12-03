# dewmini export — 2026-11-26
#
# The `# %%` lines below mark where one cell ends and the next
# begins. Python ignores them, so this file runs as an ordinary
# script; editors that understand the convention show it as cells.
# Delete these lines and nothing changes.

# %% [markdown]
# The code starts with printing welcome and we continued to create

# %%
#Starting with a comment that Welcoming the user.
print("Welcome to mrcalculator")


#Here you can choose 2 numbers, we are going to upgrade this part.

#It will automaticly give an error if you don't write a number
number1 = float(input("Type your first number: "))
number2 = float(input("Type your second number: "))

#these are the symbols for calculator.
symbol = input("Type one of the symbols '/,+,-,x': ")

#If statements come after this section.

#First if statement is for dividing.
if symbol == "/":
    dividetotal = number1 / number2
    print (dividetotal)
    
#We have to use elifs after first if statement because we don't want our code to check every if statement just for one symbol.

#Second if statement is for multiplying.
elif symbol == "x":
    multiplytotal = number1 * number2
    print (multiplytotal)

#Third if statement is for minus.
elif symbol == "-":
    minustotal = number1 - number2
    print (minustotal)

#Fourth if statement is for adding up the two number .
elif symbol == "+":
    addtotal = number1 + number2
    print (addtotal)

#We have to place else in here if the user types diffirint thing.
else:
    print("Type a symbol not letter or number.")



