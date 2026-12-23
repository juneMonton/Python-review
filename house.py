name=input("What's your name?")

# if name=="Harry":
#     print("Gryffindor")
# elif name=="Hermione":
#     print("Gryffindor")
# elif name=="Ron":
#     print("Gryffindor")
# elif name=="draco":
#     print("Slytherin")
# else:
#     print("Who?")


#another way to do the above
# match name:
#     case "Harry":
#         print("Gryffindor")
#     case "Hermione":
#         print("Gryffindor")
#     case "Ron":
#         print("Gryffindor")
#     case "Draco":
#         print("Slytherin")
#     case _:
#         print("Who?")


#another way to do the above
match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")
