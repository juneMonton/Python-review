#convert accepts a str as input and returns the same input with emoji
def convert(phrase):
    text=phrase.replace(":)","🙂")
    text=text.replace(":(","🙁")
    return text
    

#main ask user for the input, calls convert on the inputs and print the result
def main():
    new_phrase=input("how are you feeling today? ")
    print(convert(new_phrase))

main()