# Build a Simple Calculator
# Learn to build a simple calculator in Python that performs basic arithmetic operations like addition, subtraction, multiplication, and division. This project helps reinforce concepts like functions, conditionals, and user input.
try:
    a = int(input("enter first number: "))
    b = int(input("enter second number: "))
    print("What kind of operation do you want to perform?\n Press + for addition\n - for subtraction\n * for multiplication\n / for division")
    o=input("Enter Operation: ")
    match o:
        case "+":
                print(a+b)
        case "-":
                print(a-b)
        case "*":
                print(a*b)
        case "/":
                print(a/b)
        case _:
                print("Enter a valid operation")

except Exception as e:
    print("Enter a valid number for a and b")
