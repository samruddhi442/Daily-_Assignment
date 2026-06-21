#oop concepts
#class= class is a collection of data member and member function.class is a blueprint of object.
#object = it is instance of class
#atributes= data stored inside an object
#methods= functions that operate on objects

#features=
#1.code reusability 
#2.better structure 
#3.easy maintanance 

#constructors= special type of method that initize the object. used to allocate the memory 
# types 
# 1. default    2.parameterised

class Employee: #default
    def __init__(self):
        self.name="sam"
        self.salary=300000
    def Display(self):
        print("Employee name is :"  ,self.name)
        print("Employee salary is :",self.salary)

emp=Employee()
emp.Display()


class Student: #default
     def __init__(self):
         self.name="sam"
         self.age=18
     def display(self):
         print("Student name is :"  ,self.name)
         print("Student age is :",self.age)

stud = Student()   # create object
stud.display()


#parameterised constructor


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee name is:", self.name)
        print("Employee salary is:", self.salary)

emp = Employee("samu", 70000)
emp.display()

# inheritance=used for code reusability

class Animal:
    def __init__(self):
        self.name = ""

    def show(self):
        print(f"Animal name is {self.name}")

class Cat(Animal):  # Single inheritance
    def make_sound(self):
        return "Cat makes sound like meow!!"

c = Cat()
c.name = "Cat"

print(c.name)
print(c.make_sound())
c.show()

# multiple inheritance
class father:
    def __init__(self):
        self.fname=" XYZ"

    def father(self):
        print(f"Father name is {self.fname}")

    
class mother:
    def __init__(self):
        self.mname=" ABC"

    def mother(self):
        print(f"mother name is {self.mname}")

class child(father,mother):
    def __init__(self):
        father.__init__(self)
        mother.__init__(self)
        self.cname=" PQR "

    def child(self):
        print(f"child name is {self.cname}")

c=child()
c.father()
c.mother()
c.child()

# multilevel inheritance


class Grandfather:
    def __init__(self):
        self.gname = "XYZ"

    def show_grandfather(self):
        print(f"Grandfather name is {self.gname}")


class Father(Grandfather):
    def __init__(self):
        super().__init__()
        self.fname = "ABC"

    def show_father(self):
        print(f"Father name is {self.fname}")


class Child(Father):
    def __init__(self):
        super().__init__()
        self.cname = "PQR"

    def show_child(self):
        print(f"Child name is {self.cname}")


obj = Child()

obj.show_grandfather()
obj.show_father()
obj.show_child()

#day2
#hirarchical inheritance

class Father:
    def __init__(self):
        self.fname = "ABC"

    def show_Father(self):
        print(f"Father name is {self.fname}")


class Child1(Father):
    def __init__(self):
        Father.__init__(self)
        self.cname = "PQR"
    def child1(self):
        print(f" Child name is {self.cname}")
        

class Child2(Father):
    def __init__(self):
        Father.__init__(self)
        self.cname = "XYZ"
    def child2(self):
        print(f" second Child name is {self.cname}")

C1=Child1()
C1.Child()
C1.Father()

C2=Child2()
C2.Child()
C2.Father()

#hybrid 

class School:
    def school(self):
        print("this is school class method")

class student1(School):
    def show1(self):
        print("this is student first method ")

class student2(School):
    def show2(self):
        print("this is student second method ")

class student3(student1,School):
    def show3(self):
        student2.show2(self)
        print("this is student third method ")

s=student3()
s.school()
s.show1()
s.show3()