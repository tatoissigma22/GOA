# 1
laptop = {
    "brand": "Lenovo",
    "model": "IdeaPad",
    "RAM": "8GB",
    "price": 1500
}

laptop["storage"] = "512GB"
print(laptop)


# 2
teacher = {
    "name": "Giorgi",
    "surname": "Beridze",
    "age": 35,
    "subject": "Python"
}

del teacher["age"]
print(teacher)


# 3
country = {
    "name": "Georgia",
    "capital": "Tbilisi",
    "population": 3700000,
    "area": 69700
}

key = input("Enter key: ")

if key in country:
    print("Key exists")
else:
    print("Key does not exist")


# 4
product = {
    "name": "Laptop",
    "category": "Electronics",
    "price": 1500,
    "quantity": 5
}

product["price"] = 1800
product["quantity"] = 10

print(product)


# 5
school = {
    "name": "GOA",
    "students": 500,
    "city": "Tbilisi"
}

school["director"] = "Nika"

if "students" in school:
    print("Students exists")
else:
    print("Students does not exist")

del school["city"]

school["name"] = "GOA Academy"

print(school)


# 6
footballer = {
    "name": "Ronaldo",
    "age": 39,
    "team": "Al Nassr",
    "goals": 900
}

footballer["position"] = "Forward"
footballer["age"] = 40
footballer["goals"] = 950

print(footballer)


# 7
movie = {
    "name": "Avatar",
    "director": "James Cameron",
    "year": 2009,
    "genre": "Action"
}

key = input("Enter key: ")

if key in movie:
    print("Key exists")
else:
    print("Key does not exist")

del movie["year"]

print(movie)