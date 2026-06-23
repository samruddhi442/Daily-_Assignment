#Q1
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    operator = input("Enter operator (+, -, *, /): ")

    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        result = num1 / num2
    else:
        raise ValueError("Invalid Operator")

except ValueError as e:
    print("Error:", e)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed!")

else:
    print("Result =", result)

finally:
    print("Operation is successfully performed")

#Q2
def get_element(lst, index):
    try:
        return lst[index]
    except IndexError:
        return "Index out of range"

numbers = [10, 20, 30, 40]
print(get_element(numbers, 2))   
print(get_element(numbers, 10))  

#Q3
def get_value(data, key):
    try:
        print(data[key])
    except KeyError:
        print("this key is not found!!")

dict= {"name": "Samruddhi","age": 20}

print(get_value(dict, "city"))


#Q4
while True:
    try:
       num = int(input("Enter an integer: "))
       print("You entered:", num)
       break

    except ValueError:
        print("Invalid input! Please enter an integer.")

#Q5
try:
    # ValueError
    num = int("abc")

except ValueError:
    print("ValueError occurred")

try:
    # TypeError
    result = "10" + 5

except TypeError:
    print("TypeError occurred")

try:
    # KeyError
    data = {"name": "Sam"}
    print(data["age"])

except KeyError:
    print("KeyError occurred")

try:
    # IndexError
    numbers = [1, 2, 3]
    print(numbers[10])

except IndexError:
    print("IndexError occurred")

try:
    # ZeroDivisionError
    print(10 / 0)

except ZeroDivisionError:
    print("ZeroDivisionError occurred")