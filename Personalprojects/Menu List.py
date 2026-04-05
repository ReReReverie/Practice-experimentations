menu={ 
    'HB':{'name':'Hamburger','price':{'REGULAR':100,'LARGE':200}},
    'CK':{'name':'Chickenburger','price':{'REGULAR':200,'LARGE':300}},
    'CB':{'name':'Cheeseburger','price':{'REGULAR':150,'LARGE':250}},
    'SB':{'name':'Superburger','price':{'REGULAR':300,'LARGE':500}},
}

print("""
*********************************Menu*************************************
Item code       Item name       Price
                                Regular     Large
HB              Hamburger       100         200
CK              Chickenburger   200         300
CB              Cheeseburger    150         250
SB              Superburger     300         500
""")
code=input("Please input the item code: ").upper()
if code in menu:
    name = menu[code]['name']
    size=input("Size: ").upper()
    if size in menu[code]['price']:
        price = menu[code]['price'][size]
        print("Item name: ",name)
        print("Price: ",price)
        QTY=int(input("QTY:"))
        print("Total: ",QTY*price)
    else:
        print("Invalid size")
else:
    print("Invalid code")