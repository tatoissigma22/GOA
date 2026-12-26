#

# 1) შექმენი Tuple სახელად colors, რომელშიც იქნება 4 ფერი: "red", "green", "blue", "yellow".
# დაბეჭდე პირველი და ბოლო ელემენტი.

# 2) შექმენი Tuple რიცხვებით: (10, 20, 30, 40, 50, 60).
# დაბეჭდე Tuple-ის სიგრძე (len() ფუნქციის გამოყენებით).

# 3)შექმენი 3-ელემენტიანი Tuple:  point = (10, 20, 30).
# მიანიჭე ეს მნიშვნელობები სამ ცვლადს (x, y, z) Unpacking-ის საშუალებით და დაბეჭდე თითოეული ცვლადი

# 4) ექმენი Tuple სახელად user_info = ("გიორგი", 25, "თბილისი").
# Unpacking-ით მიანიჭე ეს მნიშვნელობები ცვლადებს: name, age, city.
# დაბეჭდე თითოეული ცვლადი ცალ-ცალკე.

# 5) მოცემულია Tuple: numbers = (1, 5, 3, 5, 2, 5, 8, 4).
# დაითვალე, რამდენჯერ გვხვდება რიცხვი 5 (.count() მეთოდით).
# იპოვე, რომელ ინდექსზე დგას პირველად რიცხვი 3 (.index() მეთოდით)










# 1

colors = ("red", "green", "blue", "yellow")

print(colors[0])
print(colors[3])

# 2

numbers = (10, 20, 30, 40, 50, 60)

print(len(numbers))

# 3

point = (10, 20, 30)

x, y, z = point

print(x)
print(y)
print(z)

# 4

user_info = ("გიორგი", 25, "თბილისი")

name, age, city = user_info

print(name)
print(age)
print(city)

# 5

numbers = (1, 5, 3, 5, 2, 5, 8, 4)

print(numbers.count(5))
print(numbers.index(3))
