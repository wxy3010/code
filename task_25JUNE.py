#task 25/6/25
#q1
print (9 <= 9)
print (True and False)
print (12%5)
print (not 7<10)
print ("cat" < "dog")
print ((5>3) and (10<20))
print ((4 + 6 == 10) or (3 > 5))
print (not(15%4 == 3))
print ("Apple" > "Banana")
print ((10/2) == 5 and (3*3)==9)


#q2
no1 = int(input("Enter the first number."))
no2 = int(input("Enter the second number."))
add = no1 + no2
print (add)
print ("The sum of the two numbers is ", add, ".")
print (no1>no2)
print ((no1>=0) and (no2>=0))


#q3
no3 = int(input("Enter the first number."))
no4 = int(input("Enter the second number."))
subtract = no3 - no4
print ("The result of subtracting the second number from the first is ", subtract, ".")
print (no3 == no4)
if no3 == no4:
    print ("Both numbers are equal.")
else :
    print ("Both numbers are not equal.")
print (((no3>10) or (no4>10)) or ((no3>10) and (no4>10)))
if ((no3>10) or (no4>10)) or ((no3>10) and (no4>10)):
    print ("At least one of the numbers is greater than 10.")
else :
    print ("Both numbers are lesser than 10.")


#q4
no5 = int(input("Enter a number."))
remainder = no5%4
print ("The remainder when divided by 4 is ", remainder, ".")
print (no5<100)
if (no5<100):
    print (no5, "is less than 100.")
else :
    print (no5, "is not less than 100.")
print ((no5%2==0) and (no5%3==0))
if ((no5%2==0) and (no5%3==0)):
    print (no5, "is divisible by both 2 and 3.")
else :
    print (no5, "is not divisible by both 2 and 3.")



#q5
no5 = int(input("Enter the first number."))
no6 = int(input("Enter the second number."))
product = no5*no6
print ("The product of the two numbers is ", product, ".")
if  ((no5%2==0) and (no6%2==0)):
     print ("Both numbers are even.")
else :
    print ("Both numbers are odd or at least one number is odd.")
print ((no5<no6) or (no6<0))
if ((no5<no6) or (no6<0)):
    print ("The first number is smaller than the second or the second number is negative.")
else :
    print ("The first number is not smaller than the second or the second number is not negative.")



#q6
no7 = int(input("Enter a number."))
division = no7/5
print ("The result of dividing the number by 5 is ", division, ".")
if (no7>0):
    print ("The number is positive.")
else :
    print ("The number is less than or equal to zero.")
if ((no7>0) and (no7<50)):
    print ("True, the number is greater than 0 and less than 50.")
else :
    print ("False, the number is less than 0 or more than 50.")
          
