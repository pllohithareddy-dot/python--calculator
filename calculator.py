# BODMAS Calculator with Exception Handling
# Rules: 1,3,5 inputs = Numbers, 2,4 inputs = Operators

try:
    # Get five inputs in ONE variable
    data = input("Enter 5 values (number operator number operator number): ").split()

    if len(data) != 5:
        raise ValueError("You must enter exactly 5 values")

    # 1st, 3rd, 5th are Numbers
    num1 = float(data[0])
    num2 = float(data[2])
    num3 = float(data[4])

    # 2nd, 4th are Operators
    op1 = data[1]
    op2 = data[3]

    def calculate(a, operator, b):
        if operator == '+':
            return a + b
        elif operator == '-':
            return a - b
        elif operator == '*':
            return a * b
        elif operator == '/':
            return a / b
        else:
            raise ValueError("Operator must be + - * /")

    def get_priority(operator):
        if operator in ('*', '/'):
            return 2
        return 1

    # BODMAS Rule
    if get_priority(op2) > get_priority(op1):
        temp = calculate(num2, op2, num3)
        result = calculate(num1, op1, temp)
        print(f"Step 1: {num2} {op2} {num3} = {temp}")
        print(f"Step 2: {num1} {op1} {temp} = {result}")
    else:
        temp = calculate(num1, op1, num2)
        result = calculate(temp, op2, num3)
        print(f"Step 1: {num1} {op1} {num2} = {temp}")
        print(f"Step 2: {temp} {op2} {num3} = {result}")

    print(f"Final Answer: {result}")

except ValueError as e:
    print("Value Error:", e)
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
except Exception as e:
    print("Error:", e)
