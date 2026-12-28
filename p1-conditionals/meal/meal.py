def main():
    time=convert(input("What time is it?"))
    h=float(time[0])
    m=float(time[1])/60
    if 8>=(h+m)>=7:
        print("breakfast time")
    elif 13>=(h+m)>=12:
        print("lunch time")
    elif 19>=(h+m)>=18:
        print("dinner time")
    else:
        print("")

    




def convert (time):
    return time.split(":")


main()

