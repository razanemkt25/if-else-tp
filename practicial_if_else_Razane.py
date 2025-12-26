firstName = input("enter your first name: ")
lastName = input("enter your last name: ")
if(firstName and lastName):
    print("Welcome", firstName,lastName)
else:
    print("Error:both first and last name must be provided")

userName=input("enter your username: ")
passWord=input("enter your passwor: ")
if (userName=="admin"and passWord=="password123"):
    print("login successful")
elif (userName!="admin"):
    print("Error:invalid username")
else:
    print("Error:invalid password")
