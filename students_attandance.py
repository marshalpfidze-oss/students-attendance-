students = ["Marshal", "Macurs", "Cool", "Denzel", "Emmanuel"]

name = input("Enter your name: ")

if name in students:
    print(name, "is on the list.")
else:
    print(name, "is not in the list.")

absent = []

for student in students:
    check = input(f"Is {student} present? (yes/no): ")
    
print("\nStudents not checked in:")
for a in absent:
    print(a)