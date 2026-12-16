#string formating
text = "The Class will started by 11:30 Am & ended by 1.30PM"
upper = 0
lower = 0
digit = 0
space = 0
symbol = 0
count = 0
for i in text:
    count+=1
    if i.isupper():
        upper+=1
    elif i.islower():
        lower+=1
    elif i.isdigit():
        digit+=1
    elif i.isspace():
        space+=1
    else:
        symbol+=1
print(f"""~~~~~~ Character Analyis ~~~~~~
Upper case  :{upper}
Lower case  :{lower}
Digits      :{digit}
Space       :{space}
Symbol      :{symbol}
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
total count :{count}
""")
print("""~~~~~~ Character Analysis ~~~~~~
Uppercase  :{}
Lowercase  :{}
Digits     :{}
Space      :{}
Symbols    :{}
~~~~~~~~~~~~~~~~~~~~~~~~~
total count:{}""".format(upper,lower,digit,space,symbol,count))
print("""~~~~~ Character Analyis ~~~~~~
Uppercase  :{3}
Lowecase   :{4}
Digits     :{5}
Space      :{0}
symbols    :{1}
~~~~~~~~~~~~~~~~~~~~~~~~~
total count:{2}""".format(space,symbol,count,upper,lower,digit))
print("""~~~~~ Character Analysis ~~~~~~~~
Uppercase  :{u}
Lowercase  :{l}
Digits     :{d}
Space      :{s}
Symbols    :{sy}
~~~~~~~~~~~~~~~~~~~~~~~~~
total count:{c}""".format(s=space,sy=symbol,c=count,u=upper,l=lowere,d=digit))
heading = "Character Analysis"
print("""~~~~~%~~~~~~~
Uppercase  :%d
Lowercase  :%d
Didits     :%d
Space      :%d
Symbols    :%d
~~~~~~~~~~~~~~~~~~~~~~
total count:%d"""%(heading,upper,lower,digit,space,symbol,count))
   
a=[10,10,10,90,"hi",true]
print(a)
print(a[0])
print(a[2:3])
print(a[0:])
print(a[:5])
print(a[::-1])
print(a[-1])

a=[90,23,56,23,6,3,56,47,54]
#sum of elements in a list
s=0
for i in a:
    s=s+i
print(s)
'''
o=0
e=0
for i in a:
    if i%2==0:
        e+=1
     else:
         o+=1
print("odd :",o)
print("even:",e)
