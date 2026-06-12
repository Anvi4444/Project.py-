import math

# To keeps the calculator running continuously
while True:
    
    # Options For Choice 
    print("\n----- CALCULATOR -----")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Floor Division")
    print("6. Exponent")
    print("7. Square Root")
    print("8. Pi Value")
    print("9. Log")
    print("10. Sin")
    print("11. Cos")
    print("12. Tan")
    print("13. CE (Clear Entry)")
    print("14. Exit")

    # Entering the choice 
    choice = int(input("Enter Your Choice: "))

    # Using Arthematic Operators 
    if choice == 1:
        Num1 = float(input("Enter First Number: "))
        Num2 = float(input("Enter Second Number: "))
        result =  Num1 + Num2

    elif choice == 2:
        Num1 = float(input("Enter First Number: "))
        Num2 = float(input("Enter Second Number: "))
        result = Num1 - Num2

    elif choice == 3:
        Num1 = float(input("Enter First Number: "))
        Num2 = float(input("Enter Second Number: "))
        result = Num1 * Num2

    elif choice == 4:
        Num1 = float(input("Enter First Number: "))
        Num2 = float(input("Enter Second Number: "))
        result = Num1 / Num2

    elif choice == 5:
        Num1 = float(input("Enter First Number: "))
        Num2 = float(input("Enter Second Number: "))
        result = Num1 // Num2

    elif choice == 6:
        Num1 = float(input("Enter Number: "))
        n = float(input("Enter Power: "))
        result = Num1 ** n

    # Using Square Root 
    elif choice == 7:
        Num = float(input("Enter Number: "))
        result = math.sqrt(Num)

    # Intializing the value of pi 
    elif choice == 8:
        result = math.pi

    # Finding the Log 
    elif choice == 9:
        Num = float(input("Enter Number: "))
        result = math.log10(Num)

    # To find the angle in degree 
    elif choice == 10:
        Num3 = float(input("Enter Angle in Degrees: "))
        result = math.sin(math.radians(Num3))

    elif choice == 11:
        Num3 = float(input("Enter Angle in Degrees: "))
        result = math.cos(math.radians(Num3))

    elif choice == 12:
        Num3 = float(input("Enter Angle in Degrees: "))
        result = math.tan(math.radians(Num3))

    # Using CE to clear 
    elif choice == 13:
        print("Calculator Cleared")
        continue

    elif choice == 14:
        print("Thank You!")
        break

    else:
        print("Invalid Input")

    print("Answer =",result)

    while True:
        operation = input("\nEnter operation (pi/sqrt/log/sin/cos/tan/exit): ").lower()

        if operation == "pi":
                result = result * math.pi
                print("Answer =", result)

        elif operation == "sqrt":
                result = math.sqrt(result)
                print("Answer =", result)

        elif operation == "log":
                result = math.log10(result)
                print("Answer =", result)

        elif operation == "sin":
                result = math.sin(math.radians(result))
                print("Answer =", result)

        elif operation == "cos":
                result = math.cos(math.radians(result))
                print("Answer =", result)

        elif operation == "tan":
                result = math.tan(math.radians(result))
                print("Answer =", result)

        elif operation == "exit":
            
            break

        else:

          print("Invalid Operation")
          break
