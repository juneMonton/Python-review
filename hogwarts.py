students=["Hermione","Harry","Ron"]

# print(students[0])
# print(students[1])
# print(students[2])

# for student in students:
#     print(student)

# for i in range(len(students)):
#     print(i+1,students[i])

students=[
    {"name":"Hermione","house":"Gryffindor","patronus":"Otter"},
    {"name":"Harry", "house":"Gryffindor","patronus":"stag"},
    {"name":"Ron","house":"Gryffindor","patronus":"Jack Ruseel Terrier"},
    {"name":"Draco","house":"Slytherin","patronus":"none"},
]

# for student in students:
#     print(student) #will only print the key
#     print(student, students[student], sep=":")#will print the key and values


for student in students:
    print(student["name"], student["house"], student["patronus"], sep=":")