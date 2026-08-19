print("+++++++++++++++++++sorting+++++++++++++++")
cars = ['Ford', 'BMW', 'Volvo']
cars.sort()
print(cars)

cars.sort(reverse=True)
print(cars)

num =[3,5,7,8]
num.reverse()
print(num)

num1 = [5,6,1,3,11]
num1.sort()
print(num1[-1])

print("Using sorted")
num2 = [1,8,2,5,22,12]
num2 = sorted(num2)
print(num2[-1])