#Reverse a string
s= "Python"
print(s[::-1])

#Reverse a string
r = "Mumu"
rev =""
for i in r:
    rev = i+ rev
print(rev)

#Palindrome
s= "Madam"
s = s.lower()
if(s==s[::-1]):
    print("Plaindrome")
else:
    print("Not palindrome")

#Fibonacci Series
a,b=0,1
for _ in range(10):
    print(a,end=" ")
    a,b=b,a+b

for i in range(10):
    print(i)
#Prime

n = 13
for i in range(2,n):
 if(n%i == 0):
         print("Not Prime")
         break
else:
    print("Prime")

#Count vowels

text = "Hello Python"
count = 0
for i in text.lower():
    if i in "aeiou":
        count += 1
print(count)

