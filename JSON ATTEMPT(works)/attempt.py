import json

file_name="Stored-data.json"
try:                                #tries the code, tries to open the json file
    with open(file_name,"r") as f:  #opens json file in read mode
        data=json.load(f)           #loads the json file from a json object into python dictionary
except:                             #if try fails produce an empty list
    data=[]
print(data)

name=input("name: ")
age=int(input("age: "))

new_user={
    "name":name,
    "age":age,
}
data.append(new_user)               #adds the dictionary into data/modifies its data

with open(file_name,"w") as f:      #opens json file in write mode
    json.dump(data,f,indent=4)      #dumps the modified data into the json file

print(json.dumps(data,indent=4))    #prints in string