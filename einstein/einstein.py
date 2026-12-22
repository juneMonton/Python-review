#python ask user for mass as an integer (in kg) and then outputs the equivalent number in joules as an integer

def python():
    mass=int(input("type the mass:"))
    energy=mass*(300000000**2)
    print(f"E is equal to {energy}")

python()