users = {}

while True:
    print("\n===== LOGIN SYSTEM =====")
    print("1. Register")
    print("2. Login")
    print("3. View Attendance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        username = input("Enter Username: ")
        password = input("Enter Password: ")

        if username in users:
            print("User already exists!")
        else:
            users[username] = {
                "password": password,
                "attendance": "Absent"
            }
            print("Registration Successful!")

    elif choice == "2":
        username = input("Enter Username: ")
        password = input("Enter Password: ")

        if username in users:
            if users[username]["password"] == password:
                print("Login Successful!")
                users[username]["attendance"] = "Present"
            else:
                print("Wrong Password!")
        else:
            print("User Not Found!")

    elif choice == "3":
        print("\n===== ATTENDANCE =====")

        if len(users) == 0:
            print("No registered users found.")
        else:
            for u in users:
                print(u, "-", users[u]["attendance"])

    elif choice == "4":
        print("Exit Successful!")
        break

    else:
        print("Invalid Choice!")