sentence=input("Input a sentence: ")

title=sentence.title()
lower=sentence.lower()
upper=sentence.upper()

print(title)
print(lower)
print(upper)

def greet(username,multiple):
    print(f"hello {username*multiple}")

name=input("username: ")
n=int(input("n: "))
greet(name,n)