def factorial(n):

    if n <= 1:
        return 1

    else:
        return n * factorial(n - 1)
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
def main():
    while True:
        print("\n================================")
        print("      MATHEMATICS LEARNING TOOL")
        print("================================")
        print("1. Calculate Factorial")
        print("2. Generate Fibonacci Series")
        print("3. Exit")
        choice = input("\nEnter choice (1-3): ")
        if choice == "1":
            num = input("Enter a non-negative integer: ")
            if num.isdigit():
                n = int(num)
                result = factorial(n)
                print("[RESULT] Factorial of", n,
                      "(", n, "! ) =", result)
            else:
                print("Error! Please enter a non-negative integer.")
        elif choice == "2":
            num = input("Enter number of terms to generate: ")
            if num.isdigit():
                terms = int(num)
                series = []
                for i in range(terms):
                    series.append(fibonacci(i))
                print("[RESULT] Fibonacci Series (",
                      terms, "terms):", series)
            else:
                print("Error! Please enter a non-negative integer.")
        elif choice == "3":
            print("\nThank you for using Mathematics Learning Tool.")
            print("Goodbye!")
            break
        else:
            print("Invalid Choice! Please enter 1 to 3.")
main()