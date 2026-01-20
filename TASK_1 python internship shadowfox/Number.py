# 1. Write a function that takes two arguments, 145 and 'o', and
#     uses the `format` function to return a formatted string. Print the
#     result. Try to identify the representation used. 

result = format(145, 'o')
print(result)


# 2.In a village, there is a circular pond with a radius of 84 meters.
#   r^2. (Use the value 3.14 for π) Bonus Question: If there is exactly
#   1.4 liters of water in a square meter, what is the total amount of
#   water in the pond? Print the answer without any decimal point in
#   it. Hint: Circle Area = π r^2 Water in the pond = Pond Area
#   Water per Square Meter 

pi = 3.14
r = 84

area = pi * r * r
water = area * 1.4

print(int(water))


# 3.If you cross a 490meterlong street in 7 minutes, calculate your
#   speed in meters per second. Print the answer without any decimal
#   point in it. Hint: Speed = Distance / Time.

distance = 490
time = 7 * 60

speed = distance / time
print(int(speed))

