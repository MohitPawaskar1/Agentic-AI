# Q1. Write a function called calculate_area that takes base and height as an input and returns and area of a triangle. 

def calculate_area(base, height):

    area = (1/2) * base * height

    print("The area of triangle is : ", area)


calculate_area(5, 4)



# Q2. Modify above function to take third parameter shape type. It can be either "triangle" or "rectangle". Based on shape type it will calculate area.

def calculate_area(base, height, shape = "rectangle"):

    if shape == "rectangle":
        area = base * height
        print("The area of Rectangle is : ", area)

    else:
            area = (1/2) * base * height
            print("The area of Triangle is : ", area)


calculate_area(5,4, "triangle")
calculate_area(5,4)




# Q3. Write a function called print_pattern that takes integer number as an argument and prints following pattern if input number is 3.
'''

*
**
***

'''

def draw_pattern(n):

    for i in range(1, n+1):
        for j in range(1, i+1):
            print("*", end="")
        print()

draw_pattern(3)
draw_pattern(4)