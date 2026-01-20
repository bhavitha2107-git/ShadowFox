# 1. Write a program to determine the BMI Category based on user input. 
#   Ask the user to: 
#   Enter height in meters 
#   Calculate BMI using the formula: BMI = weight / (height)2 
#   Use the following categories: 
#   If BMI is 30 or greater, print "Obesity" 
#   If BMI is between 25 and 29, print "Overweight" 
#   If BMI is between 18.5 and 25, print "Normal" 
#   If BMI is less than 18.5, print "Underweight" 
#   Example: 
#   Enter height in meters: 1.75 
#   Enter weight in kilograms: 70 
#   Output: "Normal" 


height = float(input("Enter height in meters: "))
weight = float(input("Enter weight in kilograms: "))

bmi = weight / (height * height)

if bmi >= 30:
    print("Obesity")
elif bmi >= 25 and bmi < 30:
    print("Overweight")
elif bmi >= 18.5 and bmi < 25:
    print("Normal")
else:
    print("Underweight")



# 2. Write a program to determine which country a city belongs to. Given
#    list of cities per country: 
#    Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"] 
#    UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"] 
#    India = ["Mumbai", "Bangalore", "Chennai", "Delhi"] 
#    Ask the user to enter a city name and print the corresponding country.
#    Example: 
#    Enter a city name: "Abu Dhabi" 
#    Output: "Abu Dhabi is in UAE" 


# Lists of cities per country
Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
India = ["Mumbai", "Bangalore", "Chennai", "Delhi"]

# User input
city = input("Enter a city name: ")

# Determine country
if city in Australia:
    print(f"{city} is in Australia")
elif city in UAE:
    print(f"{city} is in UAE")
elif city in India:
    print(f"{city} is in India")
else:
    print(f"{city} is not in the list")



# 3. Write a program to check if two cities belong to the same country.
#    Ask the user to enter two cities and print whether they belong to the
#    same country or not. 
#    Example: 
#    Enter the first city: "Mumbai" 
#    Enter the second city: "Chennai" 
#    Output: "Both cities are in India" 
#    Example: 
#    Enter the first city: "Sydney" 
#    Enter the second city: "Dubai" 
#    Output: "They don't belong to the same country" 


# Lists of cities per country
Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
India = ["Mumbai", "Bangalore", "Chennai", "Delhi"]

# User input
city1 = input("Enter the first city: ")
city2 = input("Enter the second city: ")

# Function to find country of a city
def find_country(city):
    if city in Australia:
        return "Australia"
    elif city in UAE:
        return "UAE"
    elif city in India:
        return "India"
    else:
        return None

country1 = find_country(city1)
country2 = find_country(city2)

# Compare countries
if country1 and country2 and country1 == country2:
    print(f"Both cities are in {country1}")
else:
    print("They don't belong to the same country")
