s= "Mumu"
print(s[::-1])
print("Time complexity O(n)")
print("=====================")
print("Using loop")

s= "Mumu"
rev =""
for i in s:
    rev = i+rev
print(rev)

