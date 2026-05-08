print("Welcome to Age Counter Application")

try:
    age = int(input("Enter your age: "))

    if age <= 0:
        print("Please enter a valid age")

    elif age % 2 == 0:
        print("The age entered is Even")

    else:
        print("The age entered is Odd")

except ValueError:
    print("Invalid input! Please enter numbers only")

print("Thank you for using the program")







