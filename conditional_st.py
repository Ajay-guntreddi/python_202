# if statement

#age=14
#if(age>=18):
#    print("you are eligible to vote ")
#else:
#    print("you are not elligible to vote")
 

#user_name=input("Enter your NAme:")
#password=int(input("enter password:"))
#if(user_name=="Ajay" and password==1234):
#    print("login successfully")
#else:
#    print("wrong credentials")


#Grading system using elif conditions

#marks=int(input("Enter your marks:"))
#print(marks)
#if marks>=90:
#    print("A+ grade")
#elif marks>=80:
#    print("A grade")
#elif marks>=70:
#    print("B grade")
#elif marks>=60:
#    print(" c grade")
#elif marks>=50:
#    print("d grade")
#elif marks>=40:
#    print("e grade")
#elif marks>=35:
#    print("pass")
#elif marks<35:
#    print("fail")


#er_name=input("Enter your name:")
#password=int(input("Enter the password:"))
#if user_name=="ajay":
#    if password==12345:
#        print("llogin success")
#    else:
#        print("wrong password")
#else:
#    print("invalid username")    

#short hand if else

#age=12
#print("you are eligible to vote" if age>=18 else "you are not eligible to vote")

#vowel checker 

#list_1={'a','e','i','o','u','A','E','I','O','U'}
#char_1=input("enter character:")
#if char_1 in list_1:
#    print("its a vowel")
#else:
#    print("not a vowel")

#Age group classification

#age=int(input("Enter age:"))
#if age>0 and age<=12:
#    print("child")
#elif age>=13 and age<=13:
#    print("adult")
#elif age>65:
#    print("senior")
#else:
#    print("invalid input")


#classify the number wether its zero ,negative or positive

#number=float(input("enter number:"))
#if number>0:
#    print("the given number is positive")
#elif number<0:
#    print("the given number is negative")
#elif number==0:
#    print("given number is zero")
#else:
#    print("invalid input")    

#leapyear check

#year_leap=int(input("enter year:"))
#if year_leap%4==0:
#    print("leap year")
#else:
#    print("not a leap year")


# num_1=int(input("Enter number to perform opration:"))
# num_2=int(input("Enter a number to perform operation:"))
# operator=input("enter operator :")
# if operator=='+':
#      print(num_1+num_2)
# elif operator=='-':
#     print(num_1-num_2)
# elif operator=='*':
#     print(num_1*num_2)
# elif operator=='/':
#     print(num_1/num_2)
# elif operator=='%':
#     print(num_1%num_2)
    

## BMI calculator ##


# weight = int(input("enter weight:"))
# height = float(input("enter heght "))
# bmi = weight/height**2
# print(f"the bmi of the person is {bmi}")


## Discount calculator ##

bef_price = int(input("enter amount:"))
discount = int(input("enter discount:"))
calc = bef_price*discount/100
aft_price = bef_price - calc
print(f"final price :{aft_price}")
