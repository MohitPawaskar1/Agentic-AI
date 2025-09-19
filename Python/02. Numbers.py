pnq_mum = 180
mum_goa = 400

total_dist = pnq_mum + mum_goa

print(total_dist)

speed = 200

time = total_dist / speed

print(time)


# Q1. You have a football field that is 92 meter long and 48.8 meter wide. Find out total area using python and print it.

len = 92
width = 48.8
area = len * width

print(f'The Area of the Football field is {area}')


# Q2. You bought 9 packets of potato chips from a store. Each packet costs 1.49 dollar and you gave shopkeeper 20 dollar. Find out using python, how many dollars is the shopkeeper going to give you back?

chips = 1.49
total_chips = 9

chips_cost = chips * total_chips

money_gave = 20

money_back = money_gave - chips_cost

print(money_back)


# Q3. You want to replace tiles in your bathroom which is exactly square and 5.5 feet is its length. If tiles cost 500 rs per square feet, how much will be the total cost to replace all tiles. Calculate and print the cost using python

length=5.5
area=length**2 
cost=area*500
print("total cost for bathroom tiles replacement:",cost) 


# Q4. Print binary representation of number 17
num=17
print('Binary of number 17 is:',format(num,'b'))