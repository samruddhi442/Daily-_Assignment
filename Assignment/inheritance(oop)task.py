#1.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):
    def __init__(self, name, age, roll_no):
        super().__init__(name, age)
        self.roll_no = roll_no

    def display_student(self):
        self.display_person()
        print("Roll No:", self.roll_no)


s1 = Student("Samruddhi", 20, 101)
s1.display_student()

#2.

class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def show_vehicle(self):
        print("Brand:", self.brand)


class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def show_car(self):
        self.show_vehicle()
        print("Model:", self.model)


c1 = Car("Toyota", "Fortuner")
c1.show_car()

#3.

class Employee:
    def __init__(self, emp_name, salary):
        self.emp_name = emp_name
        self.salary = salary

    def display_employee(self):
        print("Employee Name:", self.emp_name)
        print("Salary:", self.salary)


class Manager(Employee):
    def __init__(self, emp_name, salary, department):
        super().__init__(emp_name, salary)
        self.department = department

    def display_manager(self):
        self.display_employee()
        print("Department:", self.department)


m1 = Manager("Rahul", 60000, "IT")
m1.display_manager()


# 4.
class Animal:
    def __init__(self, animal_name):
        self.animal_name = animal_name

    def sound(self):
        print("Animals make sounds")


class Dog(Animal):
    def __init__(self, animal_name, breed):
        super().__init__(animal_name)
        self.breed = breed

    def display_dog(self):
        print("Animal Name:", self.animal_name)
        print("Breed:", self.breed)
        self.sound()


d1 = Dog("Tommy", "Labrador")
d1.display_dog()


# 5. 

class BankAccount:
    def __init__(self, account_no, balance):
        self.account_no = account_no
        self.balance = balance

    def display_account(self):
        print("Account Number:", self.account_no)
        print("Balance:", self.balance)


class SavingsAccount(BankAccount):
    def __init__(self, account_no, balance, interest_rate):
        super().__init__(account_no, balance)
        self.interest_rate = interest_rate

    def display_savings(self):
        self.display_account()
        print("Interest Rate:", self.interest_rate, "%")


s1 = SavingsAccount(123456, 50000, 6.5)
s1.display_savings()

class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def display(self):
        print("Name:", self.__name)
        print("Marks:", self.__marks)


s1 = Student("Samruddhi", 85)
s1.display()

#7. Employee Salary System
class Employee:
    def __init__(self):
        self.__salary = 0

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Salary must be greater than 0")

    def get_salary(self):
        return self.__salary


e1 = Employee()
e1.set_salary(50000)
print("Salary:", e1.get_salary())

#8. Bank Account

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def show_balance(self):
        print("Balance:", self.__balance)


acc = BankAccount(10000)
acc.deposit(2000)
acc.withdraw(3000)
acc.show_balance()

#9.

class MobilePhone:
    def __init__(self):
        self.__price = 0

    def set_price(self, price):
        if price > 0:
            self.__price = price
        else:
            print("Invalid Price")

    def get_price(self):
        return self.__price


m1 = MobilePhone()
m1.set_price(25000)
print("Price:", m1.get_price())

 #10. 

class ATM:
    def __init__(self, pin, balance):
        self.__pin = pin
        self.__balance = balance

    def check_balance(self, pin):
        if pin == self.__pin:
            print("Balance:", self.__balance)
        else:
            print("Incorrect PIN")

    def withdraw(self, pin, amount):
        if pin == self.__pin:
            if amount <= self.__balance:
                self.__balance -= amount
                print("Withdrawn:", amount)
                print("Remaining Balance:", self.__balance)
            else:
                print("Insufficient Balance")
        else:
            print("Incorrect PIN")


atm = ATM(1234, 10000)

atm.check_balance(1234)
atm.withdraw(1234, 2000)

import math

class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

shapes = [Rectangle(5, 4), Circle(3), Triangle(6, 2)]

for shape in shapes:
    print("Area =", shape.area())

#12. Animal Sounds (Polymorphism)
class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog says Woof!")

class Cat(Animal):
    def sound(self):
        print("Cat says Meow!")

class Cow(Animal):
    def sound(self):
        print("Cow says Moo!")

animals = [Dog(), Cat(), Cow()]

for animal in animals:
    animal.sound()
#13. Payment System (Polymorphism)
class Payment:
    def make_payment(self, amount):
        pass

class CreditCard(Payment):
    def make_payment(self, amount):
        print(f"₹{amount} paid using Credit Card")

class UPI(Payment):
    def make_payment(self, amount):
        print(f"₹{amount} paid using UPI")

class NetBanking(Payment):
    def make_payment(self, amount):
        print(f"₹{amount} paid using Net Banking")

payments = [CreditCard(), UPI(), NetBanking()]

for payment in payments:
    payment.make_payment(5000)

#14. Notification System (Polymorphism)

class Notification:
    def send_notification(self, message):
        pass

class Email(Notification):
    def send_notification(self, message):
        print("Email:", message)

class SMS(Notification):
    def send_notification(self, message):
        print("SMS:", message)

class WhatsApp(Notification):
    def send_notification(self, message):
        print("WhatsApp:", message)

notifications = [Email(), SMS(), WhatsApp()]

for n in notifications:
    n.send_notification("Your order has been shipped.")
#15. Employee Bonus System (Polymorphism)
class Employee:
    def calculate_bonus(self, salary):
        pass

class Manager(Employee):
    def calculate_bonus(self, salary):
        return salary * 0.20

class Developer(Employee):
    def calculate_bonus(self, salary):
        return salary * 0.15

class Clerk(Employee):
    def calculate_bonus(self, salary):
        return salary * 0.10

employees = [Manager(), Developer(), Clerk()]

salary = 50000

for emp in employees:
    print("Bonus =", emp.calculate_bonus(salary))

#1. School Management System
class Student:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name

    def display(self):
        print(self.roll_no, self.name)

s1 = Student(101, "Samruddhi")
s1.display()


#2. Hospital Management System
class Patient:
    def __init__(self, patient_id, name, disease):
        self.patient_id = patient_id
        self.name = name
        self.disease = disease

    def display(self):
        print(self.patient_id, self.name, self.disease)

p1 = Patient(1, "Rahul", "Fever")
p1.display()


class BankAccount:
    def __init__(self, account_no, balance):
        self.account_no = account_no
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount

    def show_balance(self):
        print("Balance:", self.balance)

acc = BankAccount(1001, 10000)
acc.deposit(5000)
acc.withdraw(2000)
acc.show_balance()


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Cart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        self.items.append(product)

    def total(self):
        return sum(item.price for item in self.items)

p1 = Product("Laptop", 50000)
p2 = Product("Mouse", 500)

cart = Cart()
cart.add_product(p1)
cart.add_product(p2)

print("Total =", cart.total())


class Vehicle:
    def __init__(self, vehicle_no, model):
        self.vehicle_no = vehicle_no
        self.model = model

    def display(self):
        print(self.vehicle_no, self.model)

v1 = Vehicle("MH12AB1234", "Swift")
v1.display()