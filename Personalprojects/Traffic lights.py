#Prompt 5: Traffic Light
#Ask the user to enter a traffic light color (red, yellow, green) 
# and print the action:
#Red → “Stop”
#Yellow → “Get Ready”
#Green → “Go” 
# Anything else → “Invalid color”

#Abit too complex!!!! can be simpler

print("""
            TRAFFIC LIGHTS
Instruction:
1.Input Red, Green, and Yellow in whicherver order you desire.
2.They will translated accordingly.
3.Its a traffic light. 
""")
color1=input("1. ")
color2=input("2. ")
color3=input("3. ")
valid = True
if color1=='Red' or color1=='red':
    top='Stop'
    if color2=='Yellow' or color2=='yellow':
        middle='get ready'
        if color3=='Green' or color3=='green':
            bottom='Go'
        else:
            print("Invalid color")
            valid = False 
    elif color2=='Green' or color2=='green':
        middle='Go'
        if color3=='Yellow' or color3=='yellow':
            bottom='Get ready'
        else:
            print("Invalid color") 
            valid = False 
    else:
        print("Invalid color") 
        valid = False 

elif color1=='Yellow' or color1=='yellow':
    top='Get ready'
    if color2=='Red' or color2=='red':
        middle='Stop'
        if color3=='Green' or color3=='green':
            bottom='go'
        else:
            print("Invalid color")
            valid = False  
    elif color2=='Green' or color2=='green':
        middle='Go'
        if color3=='Red' or color3=='red':
            bottom='Stop!'
        else:
            print("Invalid color")
            valid = False 
    else:
        print("Invalid color")
        valid = False 

elif color1=='Green' or color1=='green':
    top='Go'
    if color2=='Red' or color2=='red':
        middle='Stop'
        if color3=='Yellow' or color3=='yellow':
            bottom='Get ready'
        else:
            print("Invalid color") 
            valid = False 
    elif color2=='Yellow' or color2=='yellow':
        middle='Get ready'
        if color3=='Red' or color3=='red':
            bottom='Stop'
        else:
            print("Invalid color") 
            valid = False 
    else:
        print("Invalid color")
        valid = False 
else:
    print("Invalid color")
    valid = False 
if valid==True:
    print(top)
    print(middle)
    print(bottom)