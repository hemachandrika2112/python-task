
'''
#1. Count Characters
s = input("Enter:")
count = 0
for ch in s:
    count+=1
    print(count)



#2.Reverse a String
s = input("Enter: ") 
rev = ""
for ch in s:
    rev = ch + rev
print(rev) 



#3.Palindrome String
s = input("Enter: ")
rev = ""
for ch in s:
    rev = ch + rev

if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")



#4.Count Vowels
s = input("Enter: ").lower() 
count = 0
for ch in s:
    if ch in "aeiou":
        count += 1
print(count)



#5.Count Consonants
s = input("Enter: ").lower()
count = 0
for ch in s:
    if ch.isalpha() and ch not in "aeiou":
        count += 1
print(count)


#6.Count Digits
s = input("Enter: ") 
count = 0
for ch in s:
    if ch.isdigit():
        count += 1
print(count)



#7.Count Spaces
s = input("Enter: ")
print(s.count(" "))



#8.Character Occurance
s = input("String: ") 
ch = input("Target: ") 
print(s.count(ch))



#9.Remove Spaces
s = input("Enter: ") 
print(s.replace(" ", ""))



#10.Swap Case
s = input("Enter: ") 
print(s.swapcase())



#11.Count Words
s = input("Enter: ") 
print(len(s.split()))



#12.Longest World
s = input("Enter: ") 
words = s.split()
longest = ""
for w in words:
    if len(w) > len(longest):
        longest = w
print(longest) 



#13.Remove Duplicate Characters
s = input("Enter: ") 
result = ""
for ch in s:
    if ch not in result:
        result += ch
print(result)



#14.Character Frequency
s = input("Enter: ") 
for ch in s:
    print(ch, ":", s.count(ch))



#15.First Repeated Character
s = input("Enter: ") 
for ch in s:
    if s.count(ch) > 1:
        print(ch) 
        break



#16.First Non-Repeating Character
s = input("Enter: ") 
for ch in s:
    if s.count(ch) == 1:
        print(ch) 
        break



#17.Anagram Check
s1 = input("Word 1: ") 
s2 = input("Word 2: ") 
if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")



#18.Reverse Words
s = input("Enter: ") 
words = s.split()
print(" ".join(words[::-1]))



#19.String Rotation
s1 = input("Str 1: ") 
s2 = input("Str 2: ") 
if s2 in (s1 + s1):
    print("Rotation")
else:
    print("Not Rotation")



#20.Remove Vowels
s = input("Enter: ") 
result = ""
for ch in s:
    if ch not in "aeiouAEIOU":
        result += ch
print(result)
'''



#21.Reverse Each Word
s = input("Enter: ") 
words = s.split()
result = ""
for w in words:
    result += w[::-1] + " "
print(result) 
