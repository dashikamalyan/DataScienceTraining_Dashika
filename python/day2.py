# number= int(input("enter the no:"))
# for i in range(1, 11):
# print(number,"x",i,"=",number*i)

#PRINT EVEN NO'S


#GRADING

# i= int(input("enter the marks"))
# if 80<=i<=100:
#     print("your grade is A")
# elif 60<=i<=79:
#     print("your grade is B")
# elif 40<=i<=59:
#     print("your grade is C")
# else:
#     print("you're fail")

#FIND FACTORIAL OF 5
# factorial=1
# for i in range(1,6):
#     factorial=factorial*i
# print("the factorial of 5 is:",factorial)

#find the largest no. from 20,21,70,80,64,34
#method1

# numbers = [20, 21, 70, 80, 64, 34]
# largest=numbers[0]
# for num in numbers:
#     if num>largest:
#         largest=num
# print("number is:", largest)


#method2 (by using max function)
# numbers = [20, 21, 70, 80, 64, 34]
# largest=max(numbers)
# print("the largest number is:",largest)


# find the average from 20,21,70,80,64,34
# #method1
# numbers=[20, 21, 70, 80, 64, 34]
# average=sum(numbers)/len(numbers)
# print("the avetage is:",average)
#method2
# numbers=[20, 21, 70, 80, 64, 34]
# total_sum=0
# count=0
# for num in numbers:
#     total_sum=total_sum+num
#     count=count+1
#     average=total_sum/count
# print("the average is:",average)






#Find pattern
# *
# **
# ***
# ****
# *****
# ******
# for i in range(1, 7):
#  print("*"*i)

#find pattern
#        *
#       ***
#      *****
#     *******


rows=5
# for i in range(1, rows+1):
#     spaces=" "*(rows-i)
#     stars="*"*(2*i-1)
#     print(spaces+stars)

#find pattern
# *
# **
# ***
# ****
# *****
# ******
# *****
# ****
# ***
# **
# *

# for i in range(1,  7):
#  print("*"*i)
# for i in range(5, 0, -1):
#    print("*"*i)

#FIND THE PERI M OF CIRCLE IF R=7
r=7
perimeter=2*3.14*r
# print("perimeter of circle is:",perimeter)

# #area of circle if r=7
# r=7
# area=3.14*r*r
# print("area of circe is:",area)

# #FIND PRIME NO BW 1 TO 100
#METHOD 1
# for num in range(2, 101):
#     count = 0
#     for i in range(1, num + 1):
#         if num % i == 0:
#             count += 1
#     if count == 2:
#         print(num)

#METHOD 2 (EASIEST)
for n in range(2,101):
    for i in range(2,n):
        if n%i==0:
            break
    else:
     print(n)