rent = 16000
gas = 3000
groceries = 1000
wifi = 1200

total = rent + gas + groceries + wifi

print(f'THe total monthly expenses for Rent, Gas, Groceries and WiFi is Rs.{total}')


# Q1. Create a variable called break and assign it a value 5. See what happens and find out the reason behind the behavior that you see.

''' break = 5
    print(break)

    [Running] python -u "d:\Agentic AI\Python\ 01. Variables.py"
    File "d:\Agentic AI\Python\ 01. Variables.py", line 13
    break = 5
          ^
    SyntaxError: invalid syntax

    [Done] exited with code=1 in 0.843 seconds 
    
'''

# Q2. Create two variables. One to store your birth year and another one to store current year. Now calculate your age using these two variables.

birth_year = 2002
curr_year = 2025

curr_age = curr_year - birth_year

print(curr_age)


# Q3. Store your first, middle and last name in three different variables and then print your full name using these variables.

first_name = "Mohit"
middle_name = "Santosh"
last_name = "Pawaskar"

print(first_name, middle_name, last_name)


# Q4. Answer which of these are invalid variable names: _nation 1record record1 record_one record-one record^one continue.


'''
1record      ❌ Invalid – starts with a digit
record-one   ❌ Invalid – hyphen is not allowed
record^one   ❌ Invalid – caret (^) is not allowed
continue     ❌ Invalid – it's a reserved keyword in Python
'''
