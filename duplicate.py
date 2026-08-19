s = "programming"

seen = set()
result = ""

for ch in s:
    if ch not in seen:
     seen.add(ch)
     result += ch

print(result)

print("=================")
s = "programming"

seen = set()
result = []

for ch in s:
    if ch not in seen:
        seen.add(ch)
        result.append(ch)
#print(result)
print("".join(result))