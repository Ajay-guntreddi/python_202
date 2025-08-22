#syntax
#lambda arguments : expression

# def add(a,b):
#     return a+b
# obj=add(5,5)
# print(obj)

#lambda arguments:expression
# result = lambda a,b:a+b
# print(result(1,2))


#finding squares using lambda function

# def square(a):
#     result=lambda a:a*a
#     print(result(a))
    
# square(75)
     
#filter function

#syntax 

#filter(function,iterable)

# list_1=[1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
# empty_list=[]
# for i in list_1:
#     if i%2==0:
#         empty_list.append(i)
# print(empty_list)

#filter(function,iterable)

# list_2=[1,2,34,4,56,78,65,64,53,56,98,65,46,78]
# def even(a):
#     return a%2==0
# obj=filter(even,list_2)
# print(list(obj))


#writing above code using lambda function

#lambda arg:expression
#filter(function,iterable)

# list_2=[1,2,34,4,56,78,65,64,53,56,98,65,46,78]
# obj=filter(lambda a:a%2==0,list_2)
# print(list(obj))



######    Map function


#syntax:

#map(function,iterable 1,iterable 2...... iterable n)

# list_3=[1,2,3,5,56,7,676,66,64,5,]
# empty_list=[]
# for i in list_3:
#     result=i*i
#     empty_list.append(result)
# print(empty_list)


# list_1=[1,2,3,4,5,6,7,8,9,10]
# def square(a):
#     return a*a
# obj=map(square,list_1)
# print(list(obj))


# list_1=[1,2,3,4,5,6,7,8,9,10]
# obj=map(lambda a:a*a,list_1)
# print(list(obj))


# list_1=[1,2,3,4,5,6,7,8,9,10]
# list_2=[10,20,30,40,50,60,70]
# obj=map(lambda a,b:a*b,list_1,list_2)
# print(list(obj))


###  Reduce function

# from functools import reduce
# #reduce(function,iterable,[intializer])
# list_1=[1,2,3,4,5,5,6,6,7]
# result=reduce(lambda a,b:a+b,list_1)
# print(result)



##########   Generator function

# def sample():
#     yield 1#pause or hold
#     yield 2#pause or hold
#     yield 3#pause or hold
# obj=sample()
# print(obj.__next__())
# print(obj.__next__())
# print(obj.__next__())



###########  Task   #################


# list_4=[]
# m=int(input("enter number of numbers:"))
# for i in range(m):
#     n=int(input("enter the number:"))
#     list_4.append(n)
# print(list_4)
# result=map(lambda a:a*a,list_4)
# print(list(result))



### Positive numbers filteration

# list_5=[]
# k=int(input("enter the length of the list:"))
# for i in range(k):
#     p=int(input("enter the number:"))
#     list_5.append(p)
# print(list_5)
# result=filter(lambda a:a>0,list_5)
# print(list(result))


# num=int(input("enter a number:"))
# result=1
# for i in range(2,num+1):
    
#     result=result*i
# print(result)



from functools import reduce
m=int(input("enter a number:"))
result=reduce(lambda a,b:a*b,range(1,m+1))
print(result)
    
    

