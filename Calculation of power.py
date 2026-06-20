print("It is nice of meeting you")
print("Welcome to my program in which you can  calute powers")
while True:
    num = float(input("Enter the number: "))
    n = int(input("Enter the power: "))

    result = num ** n

    print(num, "raised to the power", n, "is", result)

    choice = input("Do you want to calculate another power? (yes/no): ")

    if choice.lower() != "yes":
        print("Thank you for using the program!")
        break
    
