import csv
import datetime
import os

FILE = "attendance.csv"

# ------------------------------------
# Create file if not exists
# ------------------------------------
def setup_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Student ID", "Name", "Date", "Time"])


# ------------------------------------
# Mark Attendance
# ------------------------------------
def mark_attendance():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")

    now = datetime.datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([student_id, name, date, time])

    print("\n✔ Attendance marked successfully!\n")


# ------------------------------------
# View All Attendance Records
# ------------------------------------
def view_attendance():
    if not os.path.exists(FILE):
        print("\nNo attendance records found.\n")
        return

    print("\n----- Attendance Records -----\n")
    with open(FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(" | ".join(row))
    print("\n------------------------------\n")


# ------------------------------------
# Search Attendance by Student ID
# ------------------------------------
def search_attendance():
    if not os.path.exists(FILE):
        print("\nNo records to search.\n")
        return

    sid = input("Enter Student ID to search: ")

    print("\n----- Search Results -----\n")
    found = False

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] == sid:
                print(" | ".join(row))
                found = True

    if not found:
        print("No attendance found for this Student ID.")

    print("\n---------------------------\n")


# ------------------------------------
# Main Menu
# ------------------------------------
def main():
    setup_file()

    while True:
        print("""
===== Smart Attendance System =====
1. Mark Attendance
2. View All Records
3. Search Attendance (by Student ID)
4. Exit
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            mark_attendance()
        elif choice == "2":
            view_attendance()
        elif choice == "3":
            search_attendance()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.\n")


if __name__ == "__main__":
    main()
