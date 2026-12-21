# #Ask user for their name
# name=input("What's your name?")
# name=name.strip()#remove any blank space from the front or end of any variable
# name=name.strip().title()#functions can be chained to more functions
# name=input("What's your name").strip().title()#it can also be done even on the input
# #Say hello to user
# print(f'Hello {name}')
# print("What are you doing "+ name + "?")
# print("Goodbye,",name,"!")#if passed as an argument, it will automatically add a space in front
# print("oh hey ", end="")

# def hello():
#     name=input("What's your name?")
#     print("hello,",name)

# hello()

def main():
    name=input("What's your name? ")
    hello(name)

def hello(to):
    print("hello,",to)

main()