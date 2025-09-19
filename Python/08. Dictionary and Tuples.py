# Q1. We have following information on countries and their population (population is in crores),
'''
Country	Population
China	143
India	136
USA 	32
Pak 	21

Using above create a dictionary of countries and its population
Write a program that asks user for three type of inputs,
print: if user enter print then it should print all countries with their population in this format,
china==>143
india==>136
usa==>32
pakistan==>21
add: if user input add then it should further ask for a country name to add. If country already exist in our dataset then it should print that it exist and do nothing. If it doesn't then it asks for population and add that new country/population in our dictionary and print it
remove: when user inputs remove it should ask for a country to remove. If country exist in our dictionary then remove it and print new dictionary using format shown above in (a). Else print that country doesn't exist!
query: on this again ask user for which country he or she wants to query. When user inputs that country it will print population of that country.

'''


population = {'China': 143, 'India': 136, 'USA': 32, 'Pakistan': 21}

def prog(arg):
    if arg == "print":
        for country, pop in population.items():
            print(f'{country} ==> {pop}')

    if arg == "add":
        name = input("Enter the Country's name: ")
        if name in population:
            print("Country already exist in our Dataset.")
        else:
            new_pop = int(input(f'Enter the population of the {name}: '))
            population[name] = new_pop
            print("New Updated Dictionary after Add")
            for country, pop in population.items():
                print(f' {country} ==> {pop}')

    if arg == "remove":
        name = input("Enter the Country's name to Remove: ")
        if name in population:
            del population[name]
            print("New Updated Dictionary after Remove")
            for country, pop in population.items():
                print(f' {country} ==> {pop}')
        else: 
            print("Country doesn't exist in our Databse")


    if arg == "query":
        name = input("Enter the name of a Country to get the Population: ")
        if name in population:
            print (population[name])
        else:
            print("The Country is not in our Database.")




prog("print")
prog("add")
prog("add")
prog("remove")
prog("remove")
prog("query")




# Q2. You are given following list of stocks and their prices in last 3 days,

'''

Stock	Prices
info	[600,630,620]
ril	    [1430,1490,1567]
mtl	    [234,180,160]


Write a program that asks user for operation. Value of operations could be,
print: When user enters print it should print following,
info ==> [600, 630, 620] ==> avg:  616.67
ril ==> [1430, 1490, 1567] ==> avg:  1495.67
mtl ==> [234, 180, 160] ==> avg:  191.33
add: When user enters 'add', it asks for stock ticker and price. If stock already exist in your list (like info, ril etc) then it will append the price to the list. Otherwise it will create new entry in your dictionary. For example entering 'tata' and 560 will add tata ==> [560] to the dictionary of stocks.
Solution

'''


import statistics

stocks = {
    'info': [600,630,620],
    'ril': [1430,1490,1567],
    'mtl': [234,180,160]
}

def print_all():
    for stock,price_list in stocks.items():
        avg = statistics.mean(price_list)
        print(f"{stock} ==> {price_list} ==> avg: ",round(avg,2))


def add():
    s = input("Enter a stock ticker to add:")
    p = input("Enter price of this stock:")
    p=float(p)
    if s in stocks:
        stocks[s].append(p)
    else:
        stocks[s] = [p]
    print_all()


def main():
    op=input("Enter operation (print, add or amend):")
    if op.lower() == 'print':
        print_all()
    elif op.lower() == 'add':
        add()
    else:
        print("Unsupported operation:",op)

if __name__ == '__main__':
    main()



