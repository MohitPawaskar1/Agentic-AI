# Q1. After flipping a coin 10 times you got this result, Using for loop figure out how many times you got heads.

result = ["heads","tails","tails","heads","tails","heads","heads","tails","tails","tails"]

head_count = 0

for i in result:
    if i == "heads":
        head_count = head_count + 1
    else:
        continue

print("After flipping 10 coins we got heads for ", head_count, "times.")


# Q2. Print square of all numbers between 1 to 10 except even numbers.

for i in range(1, 11):
    if( i % 2 == 0):
        continue
    else:
      print(i ** 2)



# Q3. Your monthly expense list (from Jan to May) looks like this,
# Write a program that asks you to enter an expense amount and program should tell you in which month that expense occurred. If expense is not found then it should print that as well.

expense_list = [2340, 2500, 2100, 3100, 2980]

amount = int(input("Enter the amount to check: "))

for i in range(len(expense_list)):
    if amount == expense_list[i]:
        print(f' The amount ${amount} is found at Month {i}')
        break
else:
    print("Not found")



# Q4. Lets say you are running a 5 km race. Write a program that,

'''
Upon completing each 1 km asks you "are you tired?"
If you reply "yes" then it should break and print "you didn't finish the race"
If you reply "no" then it should continue and ask "are you tired" on every km
If you finish all 5 km then it should print congratulations message

'''

for km in range(1, 6):  # From 1 to 5 km
    print(f"You have completed {km} km.")
    tired = input("Are you tired? (yes/no): ").lower()

    if tired == "yes":
        print("You didn't finish the race.")
        break
else:
    print("Congratulations! You finished the 5 km race!")




# Q5. Write a program that prints following shape

'''
*
**
***
****
*****

'''
for rows in range(1, 6):
    for cols in range(1, rows + 1):
        print("*", end="")
    print()



# from textblob import TextBlob

# # Example text
# text = "This recipe was disappointing. I would not recommend it."

# # Create a TextBlob object and calculate sentiment polarity
# blob = TextBlob(text)
# sentiment_polarity = blob.sentiment.polarity

# # Display the sentiment polarity
# print(sentiment_polarity)