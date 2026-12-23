score=int(input("Score:"))

if score>=90 and score<=100: #if 90<=score<=100: we can also write like this
    print("Grade: A")
elif score >=80 and score<90:#elif 80<=score<=90: we can also write like this
    print("Grade: B")
elif score >=70 and score<80:
    print("Grade: C")
elif score>=60 and score<70:
    print("Grade: D")
else:
    print("Grade: F")
    