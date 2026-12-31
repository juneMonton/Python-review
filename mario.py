# for _ in range(3):
#     print("#")

# #vertical
# def main():
#     print_column(3)

# def print_column(height):
#     for _ in range (height): #print("#\n"*height, end="")
#         print("#")

# main()


#horizontal

# def main():
#     print_row(4)

# def print_row(width):
#     print("?"*width)

# main()


def main():
    print_square(3)

def print_square(size):

    #for each row in square
    for i in range(size):

        #for each brick in row
        for j in range(size):

            #print brick
            print("#", end="")#end means don't create another line

        print()

main()


