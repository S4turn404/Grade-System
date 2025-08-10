grade = float(input("Enter your percent in math: "))

if grade >= 90 and grade <= 100:
    print("You have an A.")
elif grade >= 80 and grade < 90:
    print("You have a B.")
elif grade >= 70 and grade <80:
    print("You have a C.")
elif grade >= 60 and grade < 70:
    print("You have a D.")
else:
    print("You failed.")