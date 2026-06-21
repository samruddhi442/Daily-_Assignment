#3.default = parameters with fallback values
def student(name,age=20):
    print(f"name is {name}")
    print(f"age is{age}")
student(name='samruddhi',age=20)

#4.variable length arguments =use to accept multiple arguments stored in tuple using special keyword *args
def num(*args):
    for i in args:
        print(i)

# num(2,3,4,3,54,4,3,45,34)
num("mango","book",45,34)

def info(name,*args):
    print("name is :",name)
    for i in args:
        print(i)
info("samruddhi",57,True)

#addition of 1 to 10 numbers

def sum(*args):
    total=0
    for i in args:
        total+=i
    return total
print(sum(1,2,3,4,5,6,7,8,9,10))

#keyword variable length
def student(name,**kargs):
    print("name is ",name)
    for k,v in kargs.items():
        print(f"{k}==>{v}")

student(name="sam",sub1=89,sub2=89,sub3=90,sub4=91)

#lambda functons= single expression functions without any name-great for short operation.it does not return any value
#syntax= lamba arguments : expression

add= lambda a,b:a+b
print(add(20,90))


compare=lambda a,b: a if a>b  else b
print(compare(10,20))

# no=int(input("enter a number :"))
# number=lambda no: "vene" if no % 2 == 0 else "odd" 
# print(number(no))

#filter() map() functions 
#filter()= keeps only elements that satisfy the condition.filter always return a new list.

l=[1,2,3,4,5,6,7,8,9]
even=lambda x: x% 2 == 0
even_list=list(filter(even,l))
print(even_list)

#map()= transforms every element by applying a function
sqr=lambda a:a**2
sqr_list= list(map(sqr,l))
print(sqr_list)

#reduce()=combine all elements into single accumulated value
#syntax= from functools import reduce
from functools import reduce 
add=lambda a,b: a+b
total=reduce(add,l)
print(total)







    
