def get_average(grades):
    return sum(grades.values()) / len(grades)
def main():
    students = {"Alice":90, "Bob":85, "Charlie":92, "David":88}
    name = input("Enter a student's name: ")
    if name in students:
        print(f"{name}'s grade: {students[name]}")
    else:
        score = int(input("Enter score: "))
        students[name] = score
        print(f"New average: {get_average(students)}")