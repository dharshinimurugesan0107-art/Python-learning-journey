a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
print("Choose from options")
print("1 Addition")
print("2 Subtraction")
print("3 Multiplication")
print("4 Division")
choice=int(input("Enter your choice: "))
while (True):
    match (choice):
        case 1:
            print("Addition: " , (a+b))
        case 2:
            if (a>b):
                print("Subtraction: " , (a-b))
            else: 
                print("First Number should be greater")
                sub=input("You want to proceed and get negative value or Giving input again?(negative[ne] or new[n]): ").lower()
                if (sub=="ne"):
                    print("Subtraction: -" ,(b-a))
                else:
                    c=int(input("Enter the first number: "))
                    d=int(input("Enter the second number: "))
                    print("Subtraction: " , (c-a))
        case 3:
            print("Multiplication: " , (a*b))
        case 4:
            if (a==0 or b==0):
                print("Number should not be zero")
                div=input("Want to give value again or  choose next choice?(new[n] or continues[c]: )").lower()
                if (div=="n"):
                    e=int(input("Enter the first number: "))
                    f=int(input("Enter the second number: "))
                    print("Division: " , (e/f))
                else:
                    print("Dividing by zero is undefined")
            else:
                 print("Division: " , (a/b))
        case 5:
            print("Come again next time!!")
        case _:
            print("Invalid choice")
    choice=input("Do you to continue ? (yes[y] or no[n]): ").strip().lower()
    if (choice == "y"):
        choice=int(input("Enter your choice again from the options: "))
    else:
        print("Thank you for using my code!!")
        break
        
