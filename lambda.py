#1
def square(n):
    return n * n

print(square(5))

#2
def cube(n):
    return n ** 3

print(cube(3))

#3
def add(a, b):
    return a + b

print(add(10, 20))

#4
def product(a, b):
    return a * b

print(product(4, 5))

#5
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

print(factorial(5))

#6
def reverse_string(s):
    return s[::-1]

print(reverse_string("Python"))

#7
def count_vowels(s):
    count = 0
    vowels = "aeiouAEIOU"
    for ch in s:
        if ch in vowels:
            count += 1
    return count

print(count_vowels("Programming"))

#8
def largest(lst):
    return max(lst)

print(largest([10, 20, 5, 40, 15]))

#9
def smallest(lst):
    return min(lst)

print(smallest([10, 20, 5, 40, 15]))

#10
def average(a, b, c, d, e):
    return (a + b + c + d + e) / 5

print(average(10, 20, 30, 40, 50))

#11
def hello():
    print("Hello, World!")

hello()

#12
def my_name():
    print("Achal Chaudhari")

my_name()

#13
def print_numbers():
    for i in range(1, 11):
        print(i)

print_numbers()

#14
def even_numbers():
    for i in range(2, 21, 2):
        print(i)

even_numbers()

#15
def odd_numbers():
    for i in range(1, 21, 2):
        print(i)

odd_numbers()

#16
def table_of_5():
    for i in range(1, 11):
        print(f"5 x {i} = {5*i}")

table_of_5()

#17
def find_square(n):
    print("Square =", n * n)

find_square(6)

#18
def find_cube(n):
    print("Cube =", n ** 3)

find_cube(4)

#19
def display_sum(a, b):
    print("Sum =", a + b)

display_sum(10, 15)

#20
def display_product(a, b):
    print("Product =", a * b)

display_product(6, 7)

#21
def division(a, b):
    print("Division =", a / b)

division(20, 4)

def maximum(a, b):
    if a > b:
        print("Maximum =", a)
    else:
        print("Maximum =", b)

maximum(10, 20)

#24
def minimum(a, b):
    if a < b:
        print("Minimum =", a)
    else:
        print("Minimum =", b)

minimum(10, 20)

#25
def check(a,b):
    if a%2==0:
        print("even",a)
    else:
        print("odd",b)    
check(40,35)       

#26
def positive(a):
    if a <0 :
        print("negative", a)
    else:
        print("Positive")

positive(-30)

#27
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact
print(factorial(5))

#28
def divisibility(a):
    if a %5==0 :
        print("divisible by 5")
    else:
        print("not divisible")

divisibility(30)

#29
def largest(a,b,c):
    if a>b &a>c:
        print("a is largest",a)
    elif b>a &c>a:
        print("b is largest",b)  
    else:
        print("c is largest",c)
largest(20,30,50)

#30