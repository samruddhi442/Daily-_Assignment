#Q1
my_list=[10,20,30,40,50]
print("Third Element is :",my_list[3])
print("lenght is :",len(my_list))
#if len(my_list==0):
    #print("List is Empty !!!")
#else:
   # print("list is not Empty !!")

#Q2

y_list=[10,20,30,40,50]

print(y_list)
y_list.insert(2,200)
print(y_list)
y_list.append(600)
print(y_list)
y_list.insert(3,300)
print(y_list)
y_list.remove(600)
print(y_list)
y_list.remove(y_list[0])
print(y_list)

#Q3

#m_list=[10,20,30,40,50]

#Q4

m_list=[8,12,15,1,9]
print(m_list)
m_list.sort()
print(m_list)
print("largest is ",m_list[-1])

print("smallest is ",m_list[-5])

#Q5

sports=['cricket','Football','hockey','Football','Tennis']
print(sports)
print("number of Football is :",sports.count('Football'))

#Q6

list_a=[1,2]
list_b=[3,4]

list_a.extend(list_b)
print(list_a)

#Q7

list1=[10,20,[300,400,[5000,6000],500],30,40]
print(list1)
print(list1[0][2])
print(list1)


