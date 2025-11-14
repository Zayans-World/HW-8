first_name = input("Enter your First Name: ")
last_name = input("Enter your Last Name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in cm: "))
weight = float(input("Enter your weight in kg: "))
fav_subject = input("Enter your Favourite Subject: ")

tuple = (first_name, last_name, age, height, weight, fav_subject)

list = list(tuple)

print("\nYour details as a list:")
print(list)
