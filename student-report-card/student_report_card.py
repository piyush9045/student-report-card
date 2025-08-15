import os

def take_details():
    name = input("Enter your name: ")
    marks = []
    marks.append(int(input("Enter Your Hindi Marks: ")))
    marks.append(int(input("Enter Your Math Marks: ")))
    marks.append(int(input("Enter Your Physics Marks: ")))
    marks.append(int(input("Enter Your Chemistry Marks: ")))
    marks.append(int(input("Enter Your English Marks: ")))
    return name, marks

def calculate_total(marks):
    return sum(marks)

def display_all_students(students):
    # Table Header
    header = f"{'Name':<15}{'Hindi':<8}{'Math':<8}{'Physics':<8}{'Chemistry':<12}{'English':<10}{'Total':<8}{'Percent':<10}{'Result':<8}"
    line = "-" * len(header)
    report_lines = ["===== Class Report =====", header, line]

    topper = None

    for student in students:
        name = student["name"]
        marks = student["marks"]
        total = student["total"]
        percentage = (total / 500) * 100
        result = "Pass" if total >= 167 else "Fail"

        report_lines.append(f"{name:<15}{marks[0]:<8}{marks[1]:<8}{marks[2]:<8}{marks[3]:<12}{marks[4]:<10}{total:<8}{percentage:<10.2f}{result:<8}")

        if topper is None or total > topper["total"]:
            topper = student

    if topper:
        report_lines.append(line)
        report_lines.append(f"🏆 Topper: {topper['name']} - {topper['total']} Marks 🏆")

    report_lines.append("=" * len(header))

    # Console output
    print("\n".join(report_lines))

    # File output with full path
    file_path = os.path.abspath("class_report.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))

    print(f"\n✅ Class report saved at: {file_path}")

# Main program
students = []

while True:
    print("\n1. Add Student Report")
    print("2. Show All Students Report ")
    print("3. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        name, marks = take_details()
        total = calculate_total(marks)
        students.append({"name": name, "marks": marks, "total": total})
        print("Student report added successfully!")
    elif choice == "2":
        if students:
            display_all_students(students)
        else:
            print("No student data found.")
    elif choice == "3":
        print("Program closed")
        break
    else:
        print("Invalid choice. Please try again.")
