'''
#1.First N Natural Numbers
n = int(input("Enter a number:"))
for i in range(1,n+1):
    print(i,end=" ")



#2.First N Even Numbers
n=int(input("Enter a number:"))
for i in range(1,n+1):
    print(i * 2,end=" ")



#3.First N Odd Numbers
n=int(input("Enter a number:"))
for i in range(n):
    print(2 * i + 1,end=" ")



#4.First n multiple of 3
n=int(input("Enter a number:"))
for i in range(1, n + 1):
    print(i*3, end=" ")



#5.First n multiple of 5
n=int(input("Enter a number:"))
for i in range(1, n + 1):
    print(i*5, end=" ")




#6.Multiples of 2 Till N
n=int(input("Enter a number:"))
for i in range(2,n + 1,2):
    print(i, end=" ")




#7.Multiples of 2 or 3 Till N
n=int(input("Enter a number:"))
for i in range(1, n + 1):
    if i % 2 == 0 or i % 3 == 0:
        print(i,end=" ")



#8.Multiples of 2,5 or 7 Till N
n=int(input("Enter a number:"))
for i in range(1, n + 1):
    if i % 2 == 0 or i % 5 == 0 or i % 7 == 0:
        print(i,end=" ")



#9.First N multiples of 3,5 or 7
n=int(input("enter a number:"))
i = 1
count = 0
while count < n:
    if i % 3 == 0 or i % 5 == 0 or i % 7 == 0:
        print(i,end=" ")
        count +=1
    i+=1




#10.Sum of digits
n=int(input("Enter a number:"))
total = 0
while n>0:
    digit = n % 10
    total += digit
    n = n//10
print("Sum of digits:", total)



#11.Count Number of digits
n=int(input("Enter a number:"))
count = 0
while n>0:
    count += 1
    n = n//10
    print("Number of digits:",count)



#12.Find Factors
n=int(input("Enter a number:"))
for i in range(1,n + 1):
    if n % i == 0:
    print(i,end=" ")



#13.Count Factors
n=int(input("Enter a number:"))
count = 0
for i in range(1, n + 1):
    if n % i == 0:
        count += 1
        print("Count:", count)



#14.Prime Number Check
n=int(input("Enter a number:"))
count = 0
for i in range(1,n+ 1):
    if n % i == 0:
        count +=1
if count == 2:
    print("Yes")
else:
    print("No")



#15.Prime Numbers up to N
n=int(input("Enter a number:"))
for i in range(2, n+1):
    count = 0
    for j in range(1, i+1):
        if i%j == 0:
            count +=1
if count == 2:
    print(i, end=" ")
 



#16.GCD
n=int(input("Enter a number:"))
m=int(input("Enter a number:"))
for i in range(n,0,-1):
    if n%i==0 and m%i==0:
        print(i)
        break



#17.Common factors
a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
for i in range(1,min(a,b)):
    if a%i==0 and b%i==0:
        print(i)



#18.Fibonacci Series
n=int(input("Enter a number:"))
for i in range(0,n//2):
    print(i+(i+1),end=" ")



#19.Factorial Calculation
c=1
for i in range(1,6,1):
    c=c*i
    print(c)



#20.Sum of Even and Odd Numbers
even=0
odd=0
n=int(input("Enter a number:"))
for i in range(1,n+1):
    if i%2==0:
        even+=i
    else :
        odd+=i
print(even)
print(odd)



#21.Armstrong Number Check
n=int(input("Enter a value:"))
n1=n
n2=n
digit=0
while n>0:
    n//=10
    digit+=1
print("Digits:",digit)
total=0
while n1>0:
    r=n1%10
    total=total+(r**digit)
    n1//=10
print("Total:",total)
if n2==total:
    print("Armstrong Number")
else:
    print("Not a Armstrong Number")
 '''   




#22.Pattern Printing Practice

#pattern A(Right-Angled Triangle)
for i in range(1,6):
   print("*"*i)


#Pattern B(Number Pyramid)
for i in range(1,6,):
    for j in range (1,i+1):
        print(j,end=" ")
    print()
   






      
