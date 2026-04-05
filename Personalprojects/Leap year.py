#Ask the user for a year. Print whether it is a leap year. 
#(Hint: A leap year is divisible by 
# 4 but not by 100, unless it is divisible by 400.)

print("""
    Leap year checker
       """)
Year=int(input("Year: "))
if Year>1900 and Year<3000:
    if Year%4==0 and Year%100!=0:
        print(Year,"is a leap year!")
    elif Year%400==0:
        print(Year,"is a leap year!")
    else:
        print(Year,"is not a leap year!")

else:
    print("Invalid Year!Thats way too early or way too late!")