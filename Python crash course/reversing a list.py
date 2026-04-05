numbers=[0]*10
rev=[0]*10
count=0
while count != 10:
    numbers[count]=int(input("Input: "))
    count+=1
print(f"numbers={numbers}")

shen=len(numbers)
#print(shen)
#print(len(numbers))
while shen != 0:
    for num in numbers:
        rev[len(numbers)-shen]=numbers[shen-1]
        shen-=1
print(f"reversed={rev}")
print("\n")


#or


okay=[]
for num in range(1,11):
    okay.append(num)
print(okay)
okay.reverse()
print(okay)