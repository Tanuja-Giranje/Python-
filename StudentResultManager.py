<<<<<<< HEAD
#Mini Project 
"""Student Result Management using a conditional statement to
add a student,view,check result, exit"""

student={}   #empty dictinary 
while True:
    print("_________Student manager_________")
    print("1.Add student")
    print("2.view student")
    print("3.check result")
    print("4.exit")

    choice=input("enter your choice:")

    #Add student
    if choice=="1":
        name=input("enter student name:")
        marks=int(input("enter student marks:"))
        student[name]=marks
        print("{name}successfully added")

        #view student
    elif choice=="2":
        if not student:
            print("student not found")
        else:
            for name,marks in student.items():
                print(name,":",marks)

        #check result

    elif choice=="3":
        name=input("enter student name:")
        if name in student:
            marks=student[name]
            if marks>=40:
                print("pass")
            else:
                print("fail")
        else:
            print("student not found")

    #exit
    elif choice=="4":
        print("exiting......")
        break
         
    else:
        print("invalid input")



=======
#Mini Project 
"""Student Result Management using a conditional statement to
add a student,view,check result, exit"""

student={}   #empty dictinary 
while True:
    print("_________Student Manager App_________")
    print("1.Add student")
    print("2.view student")
    print("3.check result")
    print("4.exit")

    choice=input("enter your choice:")

    #Add student
    if choice=="1":
        name=input("enter student name:")
        marks=int(input("enter student marks:"))
        student[name]=marks
        print("{name}successfully added")

        #view student
    elif choice=="2":
        if not student:
            print("student not found")
        else:
            for name,marks in student.items():
                print(name,":",marks)

        #check result

    elif choice=="3":
        name=input("enter student name:")
        if name in student:
            marks=student[name]
            if marks>=40:
                print("pass")
            else:
                print("fail")
        else:
            print("student not found")

    #exit
    elif choice=="4":
        print("exiting......")
        break
         
    else:
        print("invalid input")



>>>>>>> 54e426ca7b70b3c2be732a440afd1bebcdc010c4
