
# დავალება 1

numbers = [5, 12, 20, 8, 15, 3, 25, 7, 30, 10]
new_set = set()

for num in numbers:
    if num > 10:
        print(num)
        new_set.add(num)

print(new_set)


# დავალება 2

cities = ("Tbilisi", "Batumi", "Kutaisi", "Gori", "Rustavi", "Telavi", "Poti")

i = 0

while i < 7:
    print(cities[i])
    i += 1


# დავალება 3

fruits = []

for i in range(5):
    fruit = input("Enter fruit: ")
    fruits.append(fruit)

new_set = set()

for fruit in fruits:
    new_set.add(fruit)

print(new_set)


# დავალება 4

numbers = (1, 2, 3, 4, 5, 6, 7, 8)
odd = []

for num in numbers:
    if num % 2 == 0:
        print(num)
    else:
        odd.append(num)

print(odd)


# დავალება 5

numbers = set()
i = 0

while i < 5:
    num = int(input("Enter number: "))
    numbers.add(num)
    i += 1

print(numbers)