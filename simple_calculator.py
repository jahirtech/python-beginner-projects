
class Calculator:
    # This class provides basic arithmetic functions.
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b
    
    def power(self, a, b):
        return a ** b
    
    def square_root(self, a):
        if a < 0:
            raise ValueError("Cannot take the square root of a negative number.")
        return a ** 0.5
    def modulus(self, a, b):
        if b == 0:
            raise ValueError("Cannot perform modulus by zero.")
        return a % b
    def floor_divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot perform floor division by zero.")
        return a // b
    
# Main function to demonstrate the usage of the Calculator class   
def main():
    calc = Calculator()
    while True:
        print("Select operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power")
        print("6. Square Root")
        print("7. Modulus")
        print("8. Floor Division")
        print("9. Exit")

        choice = input("Enter choice (1-9): ")

        if choice == '9':
            print("Exiting the calculator.")
            break

        if choice in ['1', '2', '3', '4', '5', '7', '8']:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '1':
                print(f"Result: {calc.add(num1, num2)}")
            elif choice == '2':
                print(f"Result: {calc.subtract(num1, num2)}")
            elif choice == '3':
                print(f"Result: {calc.multiply(num1, num2)}")
            elif choice == '4':
                try:
                    print(f"Result: {calc.divide(num1, num2)}")
                except ValueError as e:
                    print(e)
            elif choice == '5':
                print(f"Result: {calc.power(num1, num2)}")
            elif choice == '7':
                try:
                    print(f"Result: {calc.modulus(num1, num2)}")
                except ValueError as e:
                    print(e)
            elif choice == '8':
                try:
                    print(f"Result: {calc.floor_divide(num1, num2)}")
                except ValueError as e:
                    print(e)

        elif choice == '6':
            num = float(input("Enter a number: "))
            try:
                print(f"Result: {calc.square_root(num)}")
            except ValueError as e:
                print(e)
        else:
            print("Invalid input. Please enter a number between 1 and 9.")
    
    
# Example usage: 
if __name__ == "__main__":  # This ensures that the main function is called only when the script is run directly, not when imported as a module.
    main()
    