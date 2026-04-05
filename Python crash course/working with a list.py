import json

stuff="stuff.json"#json
def loadjson():
    try:
        with open(stuff,"r") as f:
            return json.load(f)
    except:
        return []
        pass
        

def dumpjson():
    with open(stuff, "w") as f:
        json.dump(data,f,indent=2)


data=loadjson()
print("Current data")
print(data)

valid=True
print("What do you want to add to the list?")

while valid==True:
    add_to_list=input("")
    data.append(add_to_list)#Adds whatever is inside () into []
    dumpjson()
    print(data)
    check=int(input("Input a 1 to continue adding to a list else input 0 to stop"))
    if check==1:#Repeats the code
        valid=True
    else:#Stops this line of code
        valid=False

while valid==False:
    decide=int(input("Input a 1 if you want to remove something from the list or 0 to stop"))
    if decide==1:
        retcon=input("input the item to be removed: ")
        data.remove(retcon)#Uses the name of the item to remove it from the list
        print(data)
        dumpjson()
    else:
        break
