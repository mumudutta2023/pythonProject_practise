s= "mumu"
seen =set()
res =""
for i  in s:
    if i not in seen:
        seen.add(i)
        res += i

print(res)

