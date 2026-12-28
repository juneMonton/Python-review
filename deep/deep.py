#create a program that ask user to answer the great question in life
def main():
    only_answer=answer(input("What is the answer to the great question of life, the universe, and everything?"))

    if only_answer=="42" or only_answer=="forty two":
        print("Yes")
    else:
        print("NO")


def answer(phrase):
    return phrase.lower().strip().replace("-"," ")





main()