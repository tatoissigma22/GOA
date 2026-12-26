# 1
def greet(name):
    return "Hello " + name


# 2
def sum_numbers(a, b):
    return a + b


# 3
def check_number(number):
    if number > 0:
        return "Positive"
    else:
        return "Negative"


# 4
def check_age(age):
    if age >= 18:
        return "Adult"
    else:
        return "Minor"


# 5
def find_max(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c


# ფუნქციების გამოძახება
print(greet("Tato"))
print(sum_numbers(10, 20))
print(check_number(5))
print(check_age(15))
print(find_max(10, 25, 15))