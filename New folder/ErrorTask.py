#Error task
#basic level
#Q1.

try:
    a=50
    b=0
    c=a/b 
except ZeroDivisionError:
    print("Do not divide by zero !!")

else:
    print("division is ",c)

finally:
    print("always excuted")

#Q2

# try:
#     a=int(input("Enter the value for a:"))
#     b=int(input("Enter the value for b:"))
#     c=a/b

# except ZeroDivisionError:
#     print("Do not divide by zero !! ")

# except ValueError:
#     print("Can not divide by Zero !!")

# else:
#     print("Division is : ",c)

# finally:
#     print("Always Executed")

#Q3

try:
    L=[2,3,4,2,4,5,3]
    print(L[7])

except IndexError:
    print("This Index Is Not Available !!")

#Q5

try:
    Dict={"Empid":"101","EmpName":"Samruddhi"}
    print(Dict['EmpAge'])

except KeyError:
    print("This Key IS Not Found !!")

#Q6

try:
    a=67.46
    b="Mahi"
    c=a+b 
except TypeError:
    print("do not add float and string")

#Q7

# try:
#     no=int(input("Enter a Number : "))
#     X=no** 0.5
#     print(X)
# except TypeError:
#     print("Invalid Input")

#Q8

try:
    a="samruddhi"
    a=(float(10.45))
    print(a)
except TypeError:
    print("Invalid Conversion")

#Q9

try:
    T=("samruddhi",True,34)
    print(T[9])
except IndexError:
    print("This Index In Tuple Is Not Available !!")

#Q11

try:
    S_list = list(map(int, input("Enter list elements separated by space: ").split()))

    print("List:", S_list)

    S_list.sort()
    print("Sorted List:", S_list)

    print("Largest element is:", S_list[-1])

except ValueError:
    print("Please enter only numbers  !!")

#Q12

try:
    L_list=[12,43,53,23,457,85,4]
    print("List is :",L_list)

    no=int(input("Enter A number you want to remove"))
    L_list.remove(no)
    print(L_list)
except ValueError:
    print("this number is not Available  !!")

#Intermidiate level
#Q13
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

#Q14
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    num3 = int(input("Enter Third number: "))
    num4 = int(input("Enter Fouth number: "))
    num5 = int(input("Enter five  number: "))
    Sum= num1+num2+num3+num4+num5
    print("Sum of Five number are :",Sum)
except ValueError:
    print("Please Enter Number Only !!")

#Q15

try:
    M = input("Enter a String => ")
    print("Original String:", M)

    reversed_str = M[::-1]

    print("Reversed String:", reversed_str)

except Exception:
    print("Please Enter valid input !!")

#Q16

try:
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))

    if length <= 0 or width <= 0:
        raise ValueError("Dimensions must be positive.")

except ValueError as e:
    print("Invalid Input:", e)

else:
    area = length * width
    print("Area of Rectangle =", area)

finally:
    print("Program Finished")

#Q17
try:
    file = open("employee.txt", "r")

    for line in file:
        name, salary = line.strip().split(",")

        try:
            salary = float(salary)
            print(f"{name} Salary = {salary}")

        except ValueError:
            print(f"Invalid salary for {name}")

except FileNotFoundError:
    print("Employee file not found.")

else:
    print("File processed successfully.")

finally:
    try:
        file.close()
    except:
        pass
    print("Program Ended")

#Q18
try:
    age = int(input("Enter Age: "))
    email = input("Enter Email: ")
    mobile = input("Enter Mobile Number: ")

    if age < 18:
        raise ValueError("Age must be 18 or above.")

    if "@" not in email or "." not in email:
        raise ValueError("Invalid Email.")

    if len(mobile) != 10 or not mobile.isdigit():
        raise ValueError("Invalid Mobile Number.")

except ValueError as e:
    print("Registration Failed:", e)

else:
    print("Registration Successful")

finally:
    print("Thank You")