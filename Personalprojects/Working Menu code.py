A=60
B=150
C=70
D=200
menu = {
    "A":60,
    "B":150,
    "C":70,
    "D":200,
    }
print("*"*10 + "Menu" + "*"*10)
print(f"""
NO.   NAME            PRICE
A   Coffee          60
B   Bahn Mhi        150
C   cupcake         70
D   grilled cheese  200
""")
orders=[]
while True:
    order=input(f"""Input the NO. of your order, or press 'Enter' to confirm your order:
        """).strip()
    if  order=="":
         break
    orders.append(order)
total= 0
for item in orders:
    total+= menu[item]
print("Total: ",total)