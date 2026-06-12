students = {}

while True:# To keep the program contineus 
    
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        grade = input("Enter Grade: ")
        marks = int(input("Enter Marks: "))
        attendance = int(input("Enter Attendance Percentage: "))

        students[roll] = {
            "Name": name,
            "Age": age,
            "Grade": grade,
            "Marks": marks,
            "Attendance": attendance
        }

        print("Student Added Successfully!")

    elif choice == 2:
        if len(students) == 0:
            print("No Student Records Found!")
        else:
            for roll, details in students.items():
                print("\nRoll No:", roll)
                print("Name:", details["Name"])
                print("Age:", details["Age"])
                print("Grade:", details["Grade"])
                print("Marks:", details["Marks"])
                print("Attendance:", details["Attendance"], "%")

    elif choice == 3:
        roll = input("Enter Roll Number to Search: ")

        if roll in students:
            print("\nStudent Found")
            print("Name:", students[roll]["Name"])
            print("Age:", students[roll]["Age"])
            print("Grade:", students[roll]["Grade"])
            print("Marks:", students[roll]["Marks"])
            print("Attendance:", students[roll]["Attendance"], "%")
        else:
            print("Student Not Found!")

    elif choice == 4:
        roll = input("Enter Roll Number to Update: ")

        if roll in students:
            students[roll]["Name"] = input("Enter New Name: ")
            students[roll]["Age"] = int(input("Enter New Age: "))
            students[roll]["Grade"] = input("Enter New Grade: ")
            students[roll]["Marks"] = int(input("Enter New Marks: "))
            students[roll]["Attendance"] = int(input("Enter New Attendance Percentage: "))

            print("Record Updated Successfully!")
        else:
            print("Student Not Found!")

    elif choice == 5:
        roll = input("Enter Roll Number to Delete: ")

        if roll in students:
            del students[roll]
            print("Student Deleted Successfully!")
        else:
            print("Student Not Found!")

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")