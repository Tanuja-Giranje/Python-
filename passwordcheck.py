#check the strength of a password

# password=input("enter your password:")
# if len(password)<6:
#     print("weak password")

# elif (len(password)>=8
#       and any(c.isupper() for c in password)
#       and any(c.islower() for c in password)
#       and any(c.isdigit() for c in password)
#       and any(not c.isalnum() for c in password)):
#     print("strong password")
# else:
#     print("medium password")


password = input("Enter your password: ")

if len(password) < 6:
    print("Weak Password")

elif len(password) < 8:
    print("Medium Password")

elif (any(c.isupper() for c in password)
      and any(c.islower() for c in password)
      and any(c.isdigit() for c in password)
      and any(not c.isalnum() for c in password)):
    print("Strong Password")

else:
    print("Medium Password")
