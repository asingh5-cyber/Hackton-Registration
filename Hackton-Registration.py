workshops = ("Game Design", "AI Chatbots", "Robotics")

registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

checked_in = set()
while True:
    print("========== HACKATHON CHECK-IN ==========")
    print("1. View Workshops")
    print("2. Look Up a Registration")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Student's Workshop")
    print("9. View Check-Ins for One Workshop")
    print("10. Exit")
    choice=input("Enter your choice").strip().lower()
    if choice =="10":
        print("Exiting program")
        break
    elif choice in ["1","2","3","4","5","6","7","8","9"]:
        print(f"you selected option{choice}")
    else:
        print("Error:Invalid choice. Please enter a number between 1 to 10")
    workshops=("Game design","AI Chatbots","Robotics") 
    number=1
    for workshop in workshops:
        print(f"{number}.{workshop}")
        number+=1
    student_name=input("Enter student name:")
    if student_name in registrations:
        print(f"workshop:{registrations[student_name]}")
        checked_in.add(student_name)
    total_registered= len(registrations)
    total_checked_in=len(checked_in)
    registered_students_set= set(registrations.keys())
    missing_students_set=registered_students_set.difference(checked_in)
    print("========== ATTENDANCE REPORT ==========")
    print(f"Registered students:{total_registered}")
    print(f"Checked in :{total_checked_in}")
    if len(missing_students_set)==0:
        print("All students checked in")
    else:
        print(f"Still waiting for:{len(missing_students_set)}")
    for student in sorted (missing_students_set):
        print(f"{student}")
    def remove_one_check_ins(checked_in):
        if not checked_in:
            print("There are check-in to remove")
    remove_student=checked_in.pop()
    print(f"remove_stdent:{remove_student}")

    
    

    