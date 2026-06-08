import json
try:
    with open("students.json", "r") as file:
        students = json.load(file)
except:
    students = []
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
      
    choice=input("Enter your choice: ")

    if choice=='1':
        name = input("Enter student name: ").strip()
        roll = int(input("Enter roll number: "))
        marks = input("Enter marks: ")

        if name == "" or roll == "" or marks == "":
            print("All fields are required! Please enter valid details.")
            continue

        duplicate = False
        for s in students:
            if s["Roll"] == roll:
                duplicate = True
                break

        if duplicate:
            print("Roll number already exists!")
            continue

        if not marks.isdigit():
            print("Marks must be a number!")
            continue
        else:
            student = {"Name": name, "Roll": roll, "Marks": int(marks)}
            students.append(student)
            with open("students.json", "w") as file:
              json.dump(students, file)
            print("Student added successfully!")  

    elif choice=='2':
        if not students:
            print("no students found ")
        else:
            print("\n---students List---")
            for s in students:
                print(s)
    elif choice=='3':
       roll = int(input("Enter roll number to search: "))
       found = False
       for s in students:
            if s["Roll"] == roll:
                print("Student Found:", s)
                found = True
                break

       if not found:
            print("Student not found")   
    elif choice=='4':
        roll=int(input ("enter roll number for delete student:"))
        found=False
        for s in students:
            if s["Roll"]==roll:
                students.remove(s)
                with open("students.json", "w") as file:
                  json.dump(students, file)
                print("student deleted successfully")
                found=True
                break
        if not found:
            print("student not found")                  

    elif choice=='5':
        print("exiting program ...")
        break

    else:
        print("invalid choice , please try again.")
