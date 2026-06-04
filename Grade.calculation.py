

m =input("Enter the marks for Math: ")
p =input("Enter the marks for Physics: ")
c =input("Enter the marks for Chemistry: ")
total = int(m) + int(p) + int(c)
average = total / 3
percentage = (total / 300) * 100
grade = ""
if average >= 90:
    grade = "A"
elif average >= 80 and average < 90:
    grade = "B"
elif average >= 70 and average <= 80:
    grade = "C"
else:
    grade = "pass"
print(f"Total marks: {total}")
print(f"Average marks: {average}")
print(f"Percentage: {percentage}%")
print(f"Grade: {grade}") 




l = int(input("Enter the marks for language : "))
g = int(input("Enter the marks for groups: "))
f = int(input("Enter the marks for foundation course: "))
total = l + g + f
average = total / 3
percentage = (total / 1000) * 100
grade = ""
if average >= 90:
    grade = "A"
elif average >= 80 and average < 90:
    grade = "B"
elif average >= 70 and average <= 80:
    grade = "C"
else:
    grade = "pass"
print(f"Total marks: {total}")
print(f"Average marks: {average}")
print(f"Percentage: {percentage}%")
print(f"Grade: {grade}") 