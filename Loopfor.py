
# print 0-9
for i in range(0,10):
    print (i)

print("+++++++++++++++++")

for k in range(0,10,3):
    print(k)

print("+++++++++++++++++")
#normal for loop
a = ["mumu","Somu","Subha"]
for i in a:
    print(i)

    #Loop through string iterate through each character and print one by one
    s= "Mumu"
    for i in s:
        print(i)

print("+++++++++++++++++")

'''
range() Method
range() function is used with for loops to generate a sequence of numbers. It can take one, two or three arguments:

range(stop) generates numbers from 0 to stop-1.
range(start, stop) generates numbers from start to stop-1.
range(start, stop, step) generates numbers from start to stop-1, incrementing by step.
'''
print("Range programme")
for i in range(2):
    print(i)

print("==================")
for i in range(1,10):
    print(i)
print("ommiting 2 number")
for i in range(1,10,2):
    print(i)

print("Reverse order")
for i in range(8,0,-1):
    print(i)
print("==============")
s = "programming"
seen = set()
result = []

for ch in s:
  if ch not in seen:
      seen.add(ch)
result.append(ch)

print("".join(result))