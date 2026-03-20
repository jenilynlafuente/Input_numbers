first_number = float(input("Enter first number: "))
second_number = float(input("Enter second number: "))

if second_number != 0:
    quotient = first_number / second_number
    print("The quotient is:", quotient)
else:
    print("Cannot divide by zero.")