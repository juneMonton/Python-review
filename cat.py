#while loops

# i=3
# while i!=0:
#     print("meow")
#     i=i-1 #this is necessary to prevent infinite loop

# i=1
# while i<=3:
#     print("arf")
#     i=i+1 #this is necessary to prevent infinite loop

# i=0
# while i<3:
#     print("meow")
#     i+=1 #this is necessary to prevent infinite loop


#for loops

#not advisable way
# for i in [0,1,2]:
#     print("meow")

#recommended way
# for i in range(3): #for _ in range(3)
#     print("meow")


# while True:
#     n=int(input("What's n? "))
#     if n>0:
#         break

# for _ in range(n):
#     print("meow")

def main():
    number=get_number()
    meow(number)

def get_number():
    while True:
        n=int(input("What's n?"))
        if n>0:
            return n


def meow(n):
    for _ in range(n):
        print("meow")

main()

