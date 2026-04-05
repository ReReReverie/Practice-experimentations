x=int(input("input x: "))
y=int(input("input y: "))

squared=[num**2 for num in range(x,y)]
print(squared)
print(min(squared))
print(max(squared))
print(sum(squared))