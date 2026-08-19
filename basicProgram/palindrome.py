s="MOm"
s= s.lower()
if(s==s[::-1]):
    print("Plaindrome")
else:
    print("Not plaindrome")


print("Two pointer method")

#s = "malayalam"
s = "Madam"
i, j = 0, len(s) - 1
is_palindrome = True

while i < j:
    if s[i] != s[j]:
        is_palindrome = False
        break
    i += 1
    j -= 1

if is_palindrome:
    print("Yes")
else:
    print("No")

    #Using reversed() + join()
print("Using reversed() + join()")

s = "geeks"
rev = ''.join(reversed(s))

if s == rev:
    print("Yes")
else:
    print("No")