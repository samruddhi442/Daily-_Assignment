#oop 
#Q1

class Student: 
     def __init__(self):
         self.name="sam"
         self.age=18
     def display(self):
         print("Student name is :"  ,self.name)
         print("Student age is :",self.age)

stud = Student()   
stud.display()

#Q2
class Employee: 
    def __init__(self):
        self.emp_id=677
        self.name="Achal"
        self.salary=300000
    def show_details(self):
        print("Employee id is :"  ,self.emp_id)
        print("Employee name is :"  ,self.name)
        print("Employee salary is :",self.salary)

emp=Employee()
emp.show_details()


#Q3

class Car: 
    def __init__(self):
        self.brand="BMW"
        self.model=9124
        self.price=600000
    def display_car(self):
        print(" Car brand is :"  ,self.brand)
        print(" car model  is :"  ,self.model)
        print(" car price is :",self.price)

obj=Car()
obj.display_car()

#Q4
class Book: 
    def __init__(self):
        self.title="Secret"
        self.author="coolean hoover"
        self.price=100
    def Book_info(self):
        print(" Book title  is :"  ,self.title)
        print(" Book author  is :"  ,self.author)
        print("  Book price is :",self.price)

obj=Book()
obj.Book_info()

#Q5
class Reactangle: 
    def __init__(self):
        self.lenght=14
        self.width=45
    
    def calculate_area(self):
        print("  Reactangle  lenght is :"  ,self.lenght)
        print("   Reactangle width is :"  ,self.width)
        self.area= self.lenght*self.width
        print(" Reactangle area is :"  ,self.area)

obj=Reactangle()
obj.calculate_area()

#Q6
class Circle: 
    def __init__(self):
        self.radius=5
        
    def calculate_area(self):
        print(" radius of circle  is :"  ,self.radius)
        self.area=2*3.14*(self.radius)
        print(" area of circle is :"  ,self.area)

obj=Circle()
obj.calculate_area()

#Q7

class BankAccount:
    def __init__(self, account_no, holder_name, balance=0):
        self.account_no = account_no
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print("Insufficient balance.")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")

    def check_balance(self):
        print(f"Current Balance: ₹{self.balance}")



account = BankAccount("123456789", " Mahi Gujarathi", 5000)

account.check_balance()
account.deposit(2000)
account.withdraw(1500)
account.check_balance()

#Q8

class Product:
    def __init__(self, product_name , product_quantity,product_price):
        self.product_name= product_name
        self.product_quantity= product_quantity
        self.product_price= product_price

    def add_stock(self, quantity):
        if quantity > 0:
            self.product_quantity += quantity
            print(f"{quantity} stock added successfully.")
        else:
            print("Invalid quantity.")

    def remove_stock(self, quantity):
        if quantity > 0:
            if quantity <= self.product_quantity:
                self.product_quantity -= quantity
                print(f"{quantity} stock removed successfully.")
            else:
                print("Not enough stock available.")
        else:
            print("Invalid quantity.")

    def display_product(self):
        print(f"Product Name     : {self.product_name}")
        print(f"Product Quantity : {self.product_quantity}")
        print(f"Product Price    : ₹{self.product_price}")


    

prd= Product("Dairy milk", 100,50)

prd.display_product()
prd.add_stock(13)
prd.remove_stock(10)
prd.display_product()

#Q9

class Mobile:
    def __init__(self):
        self.brand = "Samsung"
        self.model = "A54"
        self.ram = "8GB"
        self.price = 32,000
    def display_specs(self):
        print("mobile brand is:", self.brand)
        print("mobile model is:", self.model)
        print("mobile ram is:", self.ram)
        print("mobile price is:", self.price)
        
        
m = Mobile()
m.display_specs()


#Q10

class LibraryBook:
    def __init__(self):
        self.bid = 1
        self.title = "java"
        self.author = "xyz"
        self.copies = 8

    def issue_book(self):
        self.copies -= 1

    def return_book(self):
        self.copies += 1

    def display_details(self):
        print("book bid is:",self.bid)
        print("book title is:", self.title)
        print("book author is:", self.author)
        print("book copies is:", self.copies)
        
        

l = LibraryBook()
l.issue_book()
l.display_details()
