data = { "name": "Jake", "age": 22 }
print(data)

#Creating a Dictionary
print("Creating a Dictionary")

a= {"X": 1,"y":2}
print(a)

b =dict(name = "Mumu",age = 42)
print(b)
print("Accessing Dictionary Items")
print(b["name"])
print(b.get("age"))
print(b.values())

# Iterate keys: Returns all keys from the dictionary.
d = {"a": 1, "b": 2}
for key in d:
    print(key)

#2. Iterate values: Returns all values from the dictionary.
d = {"a": 1, "b": 2}
for value in d.values():
    print(value)

#3. Iterate key-value pairs: Returns all key-value pairs as tuples.
d = {"a": 1, "b": 2}
for key, value in d.items():
    print(key, value)