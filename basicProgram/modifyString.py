#Upper Case
s ="Mumu"
print(s.upper())

#Lower Case
print(s.lower())
#Remove Whitespace
#The strip() method removes any whitespace from the beginning or the end:
str =' I am Mumu '
print(str.strip())

#Replace String
#The replace() method replaces a string with another string:

print(str.replace("M","S"))

#Split String
#The split() method splits the string into substrings if it finds instances of the separator:
str1 = "I love Myself"
st =str1.split()
print(st)

#F-Strings
'''F-String was introduced in Python 3.6, and is now the preferred way of formatting strings.

To specify a string as an f-string, simply put an f in front of the string literal, and add curly 
brackets {} as placeholders for variables and other operations.'''

age = 36
txt = f"My name is John, I am {age}"
print(txt)

#Python String swapcase() Method
txt = "Hello My Name Is PETER"

x = txt.swapcase()

print(x)

#Python String title() Method
#Make the first letter in each word upper case:

txt = "Welcome to my world"

x = txt.title()

print(x)


