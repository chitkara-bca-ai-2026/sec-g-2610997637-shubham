def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):

    if b == 0:
        return None

    return a / b

def modulus(a, b):

    if b == 0:
        return None

    return a % b
def power(base, exp=2):
    return base ** exp

def format_number(n):
    if n == int(n):
        return int(n)
    return n
def main():
    history = []
    while True:
        print("\n======================================")
        print("     ENTERPRISE MODULAR UTILITY CALCULATOR")
        print("======================================")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulus / Remainder (%)")
        print("6. Power / Exponentiation")
        print("7. View Calculation History")
        print("8. Exit")
        choice = input("\nEnter your choice (1-8): ")
        if choice == "8":
            print("Thank you for using Calculator!")
            print("Goodbye!")
            break
        elif choice == "7":
            print("\n--- Calculation History ---")
            if len(history) == 0:
                print("No Calculation History Found!")
            else:
                for item in history:
                    print(item)
        elif choice in ["1", "2", "3", "4", "5", "6"]:
            a = float(input("Enter first number: "))
            if choice == "6":
                exp = input("Enter exponent (Press Enter for Square): ")
                if exp == "":
                    result = power(a)
                    expression = str(format_number(a)) + " ** 2"
                else:
                    exp = float(exp)
                    result = power(a, exp)
                    expression = str(format_number(a)) + " ** " + str(format_number(exp))
            else:
                b = float(input("Enter second number: "))
                if choice == "1":
                    result = add(a, b)
                    expression = str(format_number(a)) + " + " + str(format_number(b))
                elif choice == "2":
                    result = subtract(a, b)
                    expression = str(format_number(a)) + " - " + str(format_number(b))
                elif choice == "3":
                    result = multiply(a, b)
                    expression = str(format_number(a)) + " * " + str(format_number(b))
                elif choice == "4":
                    result = divide(a, b)
                    expression = str(format_number(a)) + " / " + str(format_number(b))
                elif choice == "5":
                    result = modulus(a, b)
                    expression = str(format_number(a)) + " % " + str(format_number(b))
            if result == None:
                print("Error! Cannot divide by zero.")
            else:
                result = format_number(result)
                record = expression + " = " + str(result)
                print("\n[RESULT]", record)
                history.append(record)
        else:
            print("Invalid Choice! Please enter 1 to 8.")
main()