book = {}

book['tom'] = {
    'name' : 'tom',
    'address' : '1 red street, NY',
    'phone' : 36426461545
}

book['bob'] = {
    'name' : 'bob',
    'address' : '1 green street, NY',
    'phone' : 5575437343
}


import json

s = json.dumps(book)



# Writing to a file

with open(r"D:\Agentic AI\Python\09. book.txt", "w") as f:
    f.write(s)