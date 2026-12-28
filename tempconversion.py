unit=input("Is this temperture celcius or fahrenheight(c or f):")
temp=float(input("enter the temparature:"))

if unit=="c":
    temp=(9*temp)/5+32
    print(f"temperature into celsius is {temp}")
elif unit=="f":
    temp= (temp-32)*5/9
    print(f"temperature into fahrenheit is {temp}")

else:
    print("temperature not found")

