
'''
#1.Linear Search
list = [101,205,304,405,502]
target = 304
for i in range(len(list)):
    if list[i] == target:
        print("Element found at index", i)



#2.Second largest
list = [45, 12, 89, 67, 34, 90]
first = second = 0
for n in list:
    if n > first:
        second = first
        first = n
    elif n > second:
        second = n
print(second)  



#3.Second smallest
list = [45, 12, 89, 67, 34, 90]
first = second = 999
for n in list:
    if n < first:
        second = first
        first = n
    elif n < second:
        second = n
print(second)  



#4.Sort Without built in function
list = [64, 34, 25, 12, 22, 11, 90]
for i in range(len(list)):
    for j in range(len(list)-1):
        if list[j] > list[j+1]:
            list[j], list[j+1] = list[j+1], list[j]
print(list)



#5. Remove Duplicates
list = [10, 20, 10, 30, 20, 40]
result = []
for n in list:
    if n not in result:
        result.append(n)
print(result)



#6.Missing Number
list = [1, 2, 3, 5, 6]
n = 6
total = n * (n + 1) // 2
print(total - sum(list))



#7.Common Elements
A = [10, 20, 30, 40]
B = [30, 40, 50, 60]
result = []
for n in A:
    if n in B:
        result.append(n)
print(result)



#8.Move Zeros
list = [0, 5, 0, 3, 8, 0, 2]
result = []
for n in list:
    if n != 0:
        result.append(n)
result = result + [0] * list.count(0)
print(result)



#9.Frequency
list = [10, 20, 10, 30, 20, 10]
for n in set(lst):
    print(n, ":", list.count(n))



#10.Stock Price
list = [120.5, 132.0, 118.4, 145.2, 128.9]
print("Highest:", max(list))
print("Lowest:", min(list))
print("Average:", sum(list) / len(list))
'''
