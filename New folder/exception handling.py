#exception handling : 
# 2 blocks =
# 1.try :
#        contain actually code
# 2. Expect :
         #handle error

#Errors types 
# 1.built in:
# 1.syntax error 2.type error  3.name error/technical error (use variable without declare)  4.ZeroDivision Error
# 5.value error  6.Index Error 7.key Error

#2.type error
try:
    a=10
    b="sumago"
    c=a+b #type Error
except TypeError:
    print("do not add int and string")

#3.name error/technical error
try:
    print("value of z is : ",z)  #name error

except NameError:
    print("variable is not define !! ")

#4.Zero Division Error
try:
    a=10
    b=0
    c=a/b 
except ZeroDivisionError:
    print("Do nit divide by zero ")

else:
    print("division is ",c)

finally:
    print("always excuted")

#5.value error

try:
    a=int(input("Enter first no:"))
    b=int(input("Enter first no:"))
    c=a/b 
    
except ZeroDivisionError:
    print("Do nit divide by zero ")

except ValueError:
    print("Do not divide by zero ")

else:
    print("division is ",c)

finally:
    print("always excuted")

#6.Index Error

try:
    l=[1,2,4,7,5]
    print(l[5])

except IndexError:
    print("5th index is not available")

#7.key Error
try:
    D={"name :": "samruddhi","address": "chopda "}
    print(D['age'])
    
except KeyError:
    print("age key is not available")