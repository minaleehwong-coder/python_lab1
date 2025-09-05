import math

name = "Mina"
age = 17
height_feet = 5.8
favorite_color = "pink"

print("Name:", name)
print("Age:", age)
print("Height:", height_feet)
print("Favorite Color:", favorite_color)

print(name, age, height_feet, favorite_color, sep=", ")

print(f"{name:s}, {age:d}, {height_feet:.1f}, {favorite_color:s}")

print(f"""
Name: {name:s}
Age: {age:d}
Height: {height_feet:.1f} feet
Favorite Color: {favorite_color:s}
""")

circle_area = math.pi * 5 ** 2
print(f"Circle Area: {circle_area:.1f} square units")

sqrt_age = math.sqrt(age)
print(f"Square Root of Age: {sqrt_age:.2f}")

sin_height = math.sin(height_feet)
cos_height = math.cos(height_feet)
print(f"Sine of Height: {sin_height:.2f}")
print(f"Cosine of Height: {cos_height:.2f}")

sum_age = age + 5
diff_height = height_feet - 4
prod_age_height = age * height_feet
quot_height = height_feet / 2
rem_age = age % 3
power_age = age ** 2

print(f"Sum of Age + 5: {sum_age:d}")
print(f"Difference of Height - 4: {diff_height:.1f}")
print(f"Product of Age * Height: {prod_age_height:.1f}")
print(f"Quotient of Height / 2: {quot_height:.1f}")
print(f"Remainder of Age % 3: {rem_age:d}")
print(f"Age Raised to Power 2: {power_age:d}")

fahrenheit = 70.0

celsius = (fahrenheit - 32) * 5 / 9

print(f"{fahrenheit:.1f}\u00b0F is {celsius:.1f}\u00b0C")