import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Asdfg@12345",
    database="student_db"
)
cursor = conn.cursor()

# ------------------ Functions ------------------

def show_students():
    cursor.execute("SELECT * FROM student")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

def add_student(name, roll, subject):
    cursor.execute("INSERT INTO student (SNAME, SROLL, SSUBJECT) VALUES (%s, %s, %s)", 
                   (name, roll, subject))
    conn.commit()
    print("✅ Student added successfully!")

def update_student(id, new_name, new_roll, new_subject):
    cursor.execute("UPDATE student SET SNAME=%s, SROLL=%s, SSUBJECT=%s WHERE SID=%s",
                   (new_name, new_roll, new_subject, id))
    conn.commit()
    print("✅ Student updated successfully!")

def delete_student(id):
    cursor.execute("DELETE FROM student WHERE SID=%s", (id,))
    conn.commit()
    print("✅ Student deleted successfully!")

def search_student(roll_no):
    cursor.execute("SELECT * FROM student WHERE SROLL=%s", (roll_no,))
    row = cursor.fetchone()
    if row:
        print(row)
    else:
        print("❌ Student not found!")

# ------------------------------ ATTENDENCE FUNCTIONS---------------------------------

def mark_attendance():
    roll = input("Enter Roll No: ")
    date = input("Enter Date (YYYY-MM-DD): ")
    status = input("Enter Status (Present/Absent): ")
    
    cursor.execute("INSERT INTO Attendance (roll_no, date, status) VALUES (%s, %s, %s)",
                   (roll, date, status))
    conn.commit()
    print("✅ Attendance marked successfully!")

def view_attendance():
    roll = input("Enter Roll No to view attendance: ")
    cursor.execute("SELECT * FROM Attendance WHERE roll_no=%s ORDER BY date", (roll,))
    rows = cursor.fetchall()
    if rows:
        for row in rows:
            print(row)
    else:
        print("❌ No attendance records found for this student!")
    
    # ------------------ Payment Functions ------------------

def add_Fees():
    roll = input("Enter Roll No: ")
    amount = input("Enter Amount: ")
    status = input("Enter Status (Paid/Pending): ")
    
    cursor.execute("INSERT INTO Fees (roll_no, amount, status) VALUES (%s, %s, %s)",
                   (roll, amount, status))
    conn.commit()
    print("✅ Payment record added successfully!")

def view_Fees():
    roll = input("Enter Roll No to view Fees status: ")
    cursor.execute("SELECT * FROM Fees WHERE roll_no=%s", (roll,))
    rows = cursor.fetchall()
    if rows:
        for row in rows:
            print(row)
    else:
        print("❌ No Fees records found for this student!")

def view_all_pending():
    cursor.execute("SELECT * FROM Fees WHERE status='Pending'")
    rows = cursor.fetchall()
    if rows:
        print("❌ Pending Fees:")
        for row in rows:
            print(row)
    else:
        print("✅ No pending payments, all students paid!")

# ---------------------------REPORTS GENERATE FUNCTION ---------------------------

def generate_report():
    roll = input("Enter Roll No to generate report: ")
    
    # 1️⃣ Student Details
    cursor.execute("SELECT * FROM student WHERE SROLL=%s", (roll,))
    student = cursor.fetchone()
    if not student:
        print("❌ Student not found!")
        return
    
    print("\n--- Student Details ---")
    print(f"ID: {student[0]}")
    print(f"Name: {student[1]}")
    print(f"Roll No: {student[2]}")
    print(f"Subject: {student[3]}")
    
    # 2️⃣ Attendance Summary
    cursor.execute("SELECT COUNT(*) FROM Attendance WHERE roll_no=%s AND status='Present'", (roll,))
    present_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM Attendance WHERE roll_no=%s", (roll,))
    total_count = cursor.fetchone()[0]
    
    print("\n--- Attendance Summary ---")
    print(f"Total Days: {total_count}")
    print(f"Days Present: {present_count}")
    print(f"Days Absent: {total_count - present_count}")
    
    # 3️⃣ Fee Status
    cursor.execute("SELECT SUM(amount), status FROM Fees WHERE roll_no=%s GROUP BY status", (roll,))
    Fees = cursor.fetchall()
    
    print("\n--- Payment Status ---")
    if Fees:
        for amount, status in Fees:
            print(f"{status}: {amount}")
    else:
        print("No payment records found!")


# ------------------ Menu ------------------

while True:
    print("\n--- Student Management System ---")
    print("1. View Students")
    print("2. Add Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student by Roll No")
    print("6. Mark Attendance")
    print("7. View Attendance")
    print("8. Add Payment")
    print("9. View Payment")
    print("10. View All Pending Payments")
    print("11. Generate Student Report")
    print("12. EXIT")

    choice = input("Enter choice: ")

    if choice == "1":
        show_students()
    elif choice == "2":
        name = input("Enter Name: ")
        roll = input("Enter Roll No: ")
        subject = input("Enter Subject: ")
        add_student(name, roll, subject)
    elif choice == "3":
        id = input("Enter Student ID to update: ")
        name = input("Enter New Name: ")
        roll = input("Enter New Roll No: ")
        subject = input("Enter New Subject: ")
        update_student(id, roll, subject, name)
    elif choice == "4":
        id = input("Enter Student ID to delete: ")
        delete_student(id)
    elif choice == "5":
        roll = input("Enter Roll No to search: ")
        search_student(roll)
    elif choice == "6":
        mark_attendance()
    elif choice == "7":
        view_attendance()
    elif choice == "8":
        add_Fees()
    elif choice == "9":
        view_Fees()
    elif choice == "10":
        view_all_pending()
    elif choice == "11":
        generate_report()
    elif choice == "12":
        print("Existing! Bye ")
        break
 
    else:
        print("❌ Invalid choice, try again.")
