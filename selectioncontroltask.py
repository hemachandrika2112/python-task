
#1.Smallest of Two numbers
a=int(input())
b=int(input())
if -10^9<=a and b<=10^9:
    print("Smallest Number")
else: 
    print("Not a Smallest Number")



#2.Largest of Two Numbers
a=int(input())
b=int(input())
if a>b:
    print("a is largest number")
else:
    print("a is not largest number")
    


#3.Absolute Value
a=int(input())
if a<0:
    print(-a)
else:
    print(a)
    


#4.Even or Odd
a=int(input())
if a%2==0:
    print("Even Number")
else:
    print("Odd Number")
    




#5.Multiple of 5
a=int(input())
if a%5==0:
    print("Multiple of 5")
else:
    print("Not a Multiple of 5")
    



#6.Multiple of 10
a=int(input())
if a%10==0:
    print("Multiple of 10")
else:
    print("Not a Multiple of 10")
    




#7.Two Digit Number
a=int(input())
if 10 <= a <= 99 or -99 <= a <= -10:
    print("Two Digit Number")
else:
    print("Not a two digit number")




#8.Three Digit Number
a=int(input())
if 100 <= a <= 999 or -999 <= a <= -100:
    print("Three Digit Number")
else:
    print("Not a three digit number")
  



#9.Ends with zero
a=int(input())
if a%10==0:
    print("Ends with zero")
else:
    print("Not a ends with zero")
 



#10.Square Composition
a=int(input())
if a*a > 50:
    print("Square is > 50")
else:
    print("50 or Below")




#11.Difference Check
a=int(input())
b=int(input())
if b-a==0:
    print("Difference is zero")
else:
    print("Difference is not a zero")




#12.Student Pass or Fail
marks=int(input())
if marks >= 50 :
    print("Pass")
else:
    print("Fail")





#13.Divisible by 10
a=int(input())
if a%10==0:
    print("Divisible by 10")
else:
    print("Not a Divisible by 10")




#14.Biggest Digit of a Two-digit
n=int(input())
n=abs(n)
d1=n // 10
d2=n % 10
if d1 > d2:
    print(d1)
else:
    print(d2)




#15.Exam Difficulty
choice=int(input())
if choice == 1:
    print("The Exam will be easy")
else:
    print("The Exam will be difficult")
    
   



#16.Permission to Pay
value=int(input())
if value == 1:
    print("You can go out and play")
else:
    print("You cannot go out and play")




#17.Sqaure or Rectangle
length=int(input())
breadth=int(input())
if length == breadth:
    print("Square")
else:
    print("Rectangle")




#18.Uppercase ASCII value
a=int(input())
if 65 <= a <= 90:
    print("Uppercase Alphabet")
else:
    print("Not a Uppercase")
 


#19.Lowercase ASCII value
a=int(input())
if 97 <= a <= 122:
    print("Lower Alphabet")
else:
    print("Not a Lowercase")




#20.Numeric Caharacter ASCII
a=int(input())
if 48 <= a <= 57:
    print("Numeric Character")
else:
    print("Not a numeric character")
 


#21.Multiple of 5 and 3
a=int(input())
if a % 5==0 and a % 3 ==0:
    print("Multiple of 5 and 3")
else:
    print("Not a mutiple of 5 and 3")
 



#22.Three Digit Multiple of 10
a=int(input())
if 100 <= a <= 999 and a % 10 == 0:
    print("Three digit multiple of 10")
else:
    print("Not a three digit multiple of 10")




#23.Three Digit Multiple of 2,5,and 10
a=int(input())
if 100 <= a <= 999 and a % 2 == 0 and a % 5 == 0 and a % 10 == 0:
    print("Valid Number")
else:
    print("Invalid number")




#24.Product or Sum
a=int(input())
b=int(input())
if a % 2 == 0 and b % 2 ==0:
    print(a*b)
else:
    print(a+b)




#25.Buzz Number
a=int(input())
if a % 7 == 0 or a % 10 ==7:
    print("Buzz Number")
else:
    print("Not a Buzz Number")




#1.Largest of three numbers
a=int(input())
b=int(input())
c=int(input())
if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)




#2.Smallest of three numbers
a=int(input())
b=int(input())
c=int(input())
if a <= b and a <= c:
    print(a)
elif b <= a and b <= c:
    print(b)
else:
    print(c)





#3.Positive,Negative or Zero
n=int(input())
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")




#4.Library Fine
days=int(input())
if days <= 5:
    print(days * 40)
elif days <= 10:
    print(days * 65)
else:
    print(days * 80)




#5.Basic Calculator
a=int(input())
b=int(input())
op=input().strip()
if op == "+":
    result = a+b
elif op == "-":
    result = a-b
elif op == "*":
    result = a*b
elif op == "/":
    result = a/b
if result == int(result):
    print(int(result))
else:
    print(result)




#6.Multiple of 5,3 and7
n=int(input())
if n % 5 == 0 and n % 3 == 0 and n % 7 == 0:
    print("Multiple of 3,5 and 7")
else:
    print("Not a Multiple")



#7.Parcel Booking Charges
weight = int(input())
booking = input().strip().upper()
if booking == "0":
    if weight <= 5:
        total = weight *50
    elif weight <= 10:
        total = 5 * 50 + (weight - 5) * 40
    else:
        total = 5 * 50 + 5 * 40 + (weight - 10) * 30
else:
    if weight <= 5:
        total = weight * 80
    elif weight <= 10:
        total = 5 * 80 + (weight - 5) * 70

    else:
        total = 5 * 80 + 5 * 70 + (weight - 10) * 50
print(total)




#8.Laptop Discount Calcualtor
price = float(input())
if price <= 25000:
    rate = 5
elif price <= 50000:
    rate = 10
elif price <= 100000:
    rate = 15
else:
    rate = 20
discount = price * rate/100
total = price - discount
if price == int(price):
    price = int(price)
print(f"Price of lapatop : {price}")
print(f"Discount : {discount}")
print(f"Toatl Price : {total}")



    
    

          
