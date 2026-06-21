#comparison operators
#Q6


A=int(input("Enter First Number => "))
B=int(input("Enter Second Number =>"))

if(A==B):
    print("Both are same !!!")
else:
    print("They are not same !!!")


#Q7

A=int(input("Enter First Number => "))
B=int(input("Enter Second Number => "))

if(A>B):
    print("First Number is Larger !!",A)


else:
    print("Second Number is Larger !!",B)


#Q8

A=int(input("Enter First Number => "))
B=int(input("Enter Second Number =>"))
C=int(input("Enter Third Number =>"))

if(A>>B & A>>C):
    print("First Number is Larger !!",A)

elif(B>>A & B>>C):
    print("Second Number is Larger !!",B)

else:
    print("Third Number is Larger !!",C)

#Q9

marks=int(input("Enter your marks =>"))

if(marks>=40):
    print(" You are PASS !")

else:
    print("You are FAIL !")

#Q10

Age=int(input("Enter your Age =>"))

if(Age>=18):
    print(" You are Not Eligible for vote !!")

else:
    print("You are Eligible for vote!!")


    






    

    
