password = input("enter ur password:")

if (password.isdigit())== True:
    print("enter atleast 1 upper case and 1 lower case letter")
elif (password.islower()==True):
    print("enter at least 1 upper case and 1 digit")
elif (password.isupper()==True):
    print("enter at least 1 lower case and 1 digit")
else:
    print("perfect")