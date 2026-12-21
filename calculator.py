# x=input("What's x? ")#this will give a text (string)
# #x=int(input("What's x ?")) -> we can also write it this way
# y=input("What's y? ")#this will give a text (string)
# #y=int(input("What's y ?")) -> we can also write it this way
# z=int(x)+int(y)#int function will convert strings to integer
# print(z)

# #adding decimal numbers
# x=float(input("What's x? "))
# y=float(input("What's y? "))
# z=round(x+y,2)#if you don't add a parameter this will round it to the nearest integer, but if you add a parameter it will round to the nearest 2 digits



# print(f"{z:,}")

def main():
    x=int(input("What's x?"))
    print("x squared is", square (x))

def square(n):
    return n*n

main()