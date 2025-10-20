
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

def calculator():
    print("Simple Calculator")
    print("Operations: +, -, *, /")
    print("Enter 'exit' to quit")

    while True:
        op = input("\nEnter operation (+, -, *, /): ").strip()
        if op.lower() == 'exit':
            print("Exiting calculator. Thank you")
            break
        
        if op not in ['+', '-', '*', '/']:
            print("Invalid operation! Try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid number! Try again.")
            continue

        if op == '+':
            print("Result:", add(num1, num2))
        elif op == '-':
            print("Result:", subtract(num1, num2))
        elif op == '*':
            print("Result:", multiply(num1, num2))
        elif op == '/':
            print("Result:", divide(num1, num2))

if __name__ == "__main__":
    calculator()



    