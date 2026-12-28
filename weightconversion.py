weight=float(input("enter your weight:"))
unit=input("enter weight in kilograms or pounds(k or l):")

if unit=="k":
    weight=weight*2.205
    unit="lbs."
elif unit=="l":
     weight=weight/2.205 
     unit="kg."  
else:
     print(f"{unit}was not valid")   

print(f"your weight is:{weight}{unit}")

