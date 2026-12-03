# your experiments here
usernames = ["josh","odunayo", "jamal" ]
passwords = ["secret", "value", "weekdays"]
while True:
    print()
    print("please type in your username")
username = input("> ")
if username in usernames:
    print("welcome,", username, "!")
elif username not in usernames:
    print(username, "does not exist as a user, would you like to add that as a username?")
# if they want to make a new username what should they type?
    print("Choose yes or just type in your preferred username")
second_username_attempt = input(">")
# if they say no what should we do?
if second_username_attempt == "yes": # this means add choice (the variable from above) to our usernames
    usernames.append(second_username_attempt)
    print("Your username is now...", username)
else: # add the second_choice to usernames as that is what they wanted
    usernames.append(second_username_attempt)
    print("Your username is now...", second_username_attempt)
    print("Please type in your password")
password = input("> ")
if password in passwords:
    print("welcome", username)
elif password not in passwords:
    print("password is incorrect")
    print("please try again")
second_password_attempt = input(">")

if second_password_attempt == "password is incorrect":
    passwords.append(second_password_attempt)
    print("your passowrd is now....", password)
else:
    passwords.append(second_pass)
if choice == "q":
    print("Goodbye.")
break
    print("That is not on the menu:", choice)
# your login here
usernames = ("alex",  "odunayo")
passwords = ("value", "weekdays")

username = input(">")
if username in usernames:
    print("welcome", username, "!")
elif username not in  usernames:
    print("username does not exit")
password = input(">")
if password in passwords :
    print("your password is correct", password,"!")
elif password not in passwords:
    print("passwords in incorect")
