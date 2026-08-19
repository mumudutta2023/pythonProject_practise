values = [1, 2, "Mumu", 9, 99]
print(values)
#print specific index value
print(values[2])  # "Mumu"
#Print last index value
print(values[-1]) # 9
#print specific range from list
print(values[1:3]) #exclusive of last index [2, 'Mumu']
#Insert value
values.insert(3,"Dutta")
print(values)  #[1, 2, 'Mumu', 'Dutta', 9, 99]
#Add data at end of list
values.append("Garia")
print(values) #[1, 2, 'Mumu', 'Dutta', 9, 99, 'Garia']
#Update
values[4] ="kolkata"
print(values)
#delete

sorting =[3,5,1,2,1]
print("{} {}".format("Value before sorting",sorting))

sorting.sort()
print("{} {}".format("Value after sorting",sorting))
print(sorting)
sorting.reverse()
print("{} {}".format("Value after reverse",sorting))
d =sorting.count(1)# it counts occurrences of a specific value
print(d)
print("{} {}".format("Value before delete",sorting))
del sorting[0]
print("{} {}".format("Value after delete",sorting))
#sorting.pop()
#total number of elements
print(len(sorting))
#sorting.extend()
sorting.extend([7, 4, 6])
print(sorting)  # → [3, 5, 1, 2, 7, 4, 6]
#pop() removes and returns the last element of the list.
value = sorting.pop()
print(value)
print(sorting)
#vs append() — key difference:

#sorting.append([7, 4, 6])   # adds the list as one element → [3, 5, 1, 2, [7, 4, 6]]
#sorting.extend([7, 4, 6])   # adds each element → [3, 5, 1, 2, 7, 4, 6]
print("+++++++++++++++++++sorting+++++++++++++++")
cars = ['Ford', 'BMW', 'Volvo']
cars.sort()
print(cars)
