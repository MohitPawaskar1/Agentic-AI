# # Q1. Using following list of cities per country
# '''
# Write a program that asks user to enter a city name and it should tell which country the city belongs to
# Write a program that asks user to enter two cities and it tells you if they both are in same country or not. 
# For example if I enter mumbai and chennai, it will print "Both cities are in India" but if I enter mumbai and dhaka it 
# should print "They don't belong to same country"

# '''

india = ["mumbai", "banglore", "chennai", "delhi"]
pakistan = ["lahore","karachi","islamabad"]
bangladesh = ["dhaka", "khulna", "rangpur"]

city = input("Enter a city: ")

if city in india:
    print(f'The {city} city is in India. ')

elif city in pakistan:
    print(f'The {city} city is in pakistan. ')

elif city in bangladesh:
    print(f'The {city} city is in bangladesh. ')

else:
    print(f' The {city} city is Not in these 3 countires.')



city1 = input("Enter first city: ")
city2 = input("Enter second city: ")

if city1 in india and city2 in india:
    print("Both cities are in India")

elif city1 in pakistan and city2 in pakistan:
    print("Both cities are in pakistan")

elif city1 in bangladesh and city2 in bangladesh:
    print("Both cities are in bangladesh")

else: 
    print("They don't belong to same country")



# Q2. Write a python program that can tell you if your sugar is normal or not. Normal fasting level sugar range is 80 to 100.
'''

Ask user to enter his fasting sugar level
If it is below 80 to 100 range then print that sugar is low
If it is above 100 then print that it is high otherwise print that it is normal

'''

sugar = int(input("Enter sugar level: "))

if sugar < 80:
    print("Sugar is Low.")

elif sugar > 100:
    print("Sugar is high.")
else:
    print("Sugar is normal.")
