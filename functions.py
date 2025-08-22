# def greet():
#     print("welcome to functions concept")
# greet()

# def sample():
#     user_name=input("enter user name:")
#     id=input("enter the id:")
#     print(f"user name is {user_name} and the id is {id}")
# sample()

# def add():
#      num_1=int(input("enter a number:"))
#      num_2=int(input("enter a number:"))
#      print(num_1+num_2)
# add()


# def details(user,id):
#     print(user,id)
# details("ajay",6)
# details("akash",36)

# def add(num_1,num_2):
#     return num_1+num_2
# obj=add(25,45)
# print(obj)


# def sample(*a):
#     print(a)
# sample("ajay",12,"jay","rey",12)

# def myfunc(**a):
#     print(a)
# myfunc(a=1,b=2,c=3,d=4,e=5)


# def details(user=None,dept=None,id=None):
#     print(user,dept,id)
# details("ajay","csm","hp")
# details("arya","CSE","23HP")
# details("remo")
# details("chapri","kd83")
    
# def expo(base=1,power=1):
#     print(base**power)
# expo()
# expo(2,3)
# expo(3,2)


# def sample():
#     num_1=10
#     user="ajay"
#     print(user)
#     print(num_1)
#     num_2=num_1-50
#     print(num_2)
# sample()

# balance=1000
# def credit(amount):
#     global balance
#     print(amount)
#     balance+=amount
#     print(balance)
# credit(50000)
# print(balance)


# def add(a,b=0):
#     print(a+b)
# def sub(a,b):
#     print(a-b)
# def mul(a,b):
#     print(a*b)
# def div(a,b):
#     print(a/b)
# sub(4,5)
# add(1,2)
# mul(4,3)


#################TASK###############



# def add(a,b):
#     print(a+b)
# add(1,2)
# add(2,3)



# def square():
#     a=int(input("enter a number:"))
#     print(a*a)
# square()
    
    
##  factorial function
# def facto():
#     num=int(input("enter a number:"))
#     if num<0:
#         print("no factorial for negative numbers")
#     elif num==0 or num==1:
#         print("factorial of the number is 1")
        
#     result=1
#     for i in range(2,num+1):
    
#         result=result*i
#     print(result)
# facto()



# def max_num():
#     list=[]
#     length=int(input("enter length of the list"))
#     for i in range(length):
#         num=int(input("enter a number:"))
#         list.append(num)
#     print(list)
#     print(max(list))
# max_num()
        
        
# def reverse():
#     list=[]
#     length=int(input("enter length of the list:"))
#     for i in range(length):
#         num=int(input("enter a number:"))
#         list.append(num)
#     print(list)
#     list.reverse()
#     print(list)
# reverse()


####checkPrimeFunciton###########


# def prime():
#     count=0
#     m=int(input("enter a number:"))
#     for i in range(2,m):
#         if m%i==0:
#             count=count+1
#     print(count)
#     if(count<2):
#         print("its a prime")
#     else:
#         print("not a prime")
# prime()
            


#### fibbonacci function ####

# def fibb(m):  
#     a,b=0,1
#     print("fibonacci sequence:")
#     for i in range(m):
#         print(a,end=" ")
#         a,b=b,a+b
# fibb(5)




##### palindrome function #####

# list_3=[]
# length=int(input("enter length of the list:"))
# for i in range(length):
#     num=int(input("enter number:"))
#     list_3.append(num)
# print(list_3)


# list=[]
# length=int(input("enter length of the list"))
# for i in range(length):
#     num=int(input("enter a number:"))
#     list.append(num)
# print(list)


### palindrome ###


