# Student Grade management System :
class InvalidStudentID(Exception):
    pass

students = {}

while True:
    try:
        choice = input("1.Add 2.Update 3.Delete 4.View 5.Exit : ")

        if choice == "1":
            sid = input("Enter student ID: ")
            if sid == "":
                raise InvalidStudentID("Student ID cannot be empty")

            grade = int(input("Enter grade: "))
            students[sid] = grade
            print("Student added")

        elif choice == "2":
            sid = input("Enter student ID to update: ")
            if sid not in students:
                raise InvalidStudentID("Student ID not found")

            grade = int(input("Enter new grade: "))
            students[sid] = grade
            print("Grade updated")

        elif choice == "3":
            sid = input("Enter student ID to delete: ")
            if sid not in students:
                raise InvalidStudentID("Student ID not found")

            del students[sid]
            print("Student deleted")

        elif choice == "4":
            print(students)

        elif choice == "5":
            break

    except ValueError:
        print("Grade must be a number")

    except InvalidStudentID as e:
        print(e)