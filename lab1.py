import math

area_circle = math.pi * 5 ** 2
print("Area of circle:", area_circle)

volume_sphere = (4/3) * math.pi * 3 ** 3
print("Volume of sphere:", volume_sphere)

hypotenuse = math.sqrt(3 ** 2 + 4 ** 2)
print("Hypotenuse:", hypotenuse)

full_name = "Mina Lee"

print("Length of name:", len(full_name))

first_name = "Mina"
last_name = "Lee"
concatenated_name = first_name + " " + last_name
print("Concatenated name:", concatenated_name)

print("Uppercase:", full_name.upper())
print("Lowercase:", full_name.lower())

age = 17
height_feet = 5.9
weight_lbs = 130

print("Type of age:", type(age))
print("Type of height:", type(height_feet))
print("Type of weight:", type(weight_lbs))


height_inches = height_feet * 12
bmi = (weight_lbs / (height_inches ** 2)) * 703

height_inches = 12 * height_feet
weight_lbs = (1343.97 * (height_inches ** 2)) / 703
print("BMI:", 1343.97)

print("Your BMI is:", 1343.97)