from collections import Counter

n = 17
for i in range(2,n):
 if(n % i == 0):
        print("Not prime")
        break
else:
    print("Prime")


n = 13
for i in range(2,n):
 if(n%i == 0):
        print("Not Prime")
        break
else:
        print("Prime")

#====================

#fibonaki

a,b = 0,1
for _ in range(10):
    print(a,end =" ")
    a,b=b,a+b

#Prime
print("Prime code")
n=17
for i in range(2,n):
    if(n % i == 0):
        print("Not prime")
        break
else:
    print("Prime")

#Larget number
num = [12,10,5,21,1]
print(max(num))





num =[400,12,516,617,234]
num = sorted(num)

print(num[len(num)-1])

print("smallest" )
print(num[0])
print(num[-1])

#Remove Duplicates
numbers=[1,2,2,3]
print(list(set(numbers)))

#count vowels

t = "I love Mumu"
c =0
for i in t.lower():
    if i in "aeiou":
        c+= 1
print(c)
# Missing Number

nums=[1,2,3,5]
n=5
print(n*(n+1)//2-sum(nums))
#Common Elements
L1 =[1,2,3,4]
L2 = [3,4,5]
print(list(set(L1) & set(L2) ))
print(list(set(L1) or set(L2) ))

#Common Elements
for i in L1:
    if i in L2:
        print(i, end=" ")
#Check Anagram
print("Check Anagram")

str1 = "Listen"
str2 = "silent"

if(sorted(str1.lower()) == sorted(str2.lower())):
    print("Anagram")

else:
    print("Not anagram")

#Swap Without Temp
print("Swap Without Temp")
a,b =10,20
print(a)
print(b)
a,b =b,a
print("after swap")
print(a)
print(b)

#Find duplicate characters in a string
print("Find duplicate characters in a string ")

s = "mumu"
res =[]
for c in set(s):
    if s.count(c)>1:
        res.append(c)
    print(res)

s = "GeeksforGeeks"

print({c: cnt for c, cnt in Counter(s).items() if cnt > 1})

#First non-repeated character
print("First non-repeated character")
s = "swiss"

freq = Counter(s)
for ch in s:
    if freq[ch] == 1:
     print(ch)
     break