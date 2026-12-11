# Grizzly Music Studio - lesson tracker (run this file)

import reports
import studio
import simulation

# Prints every option in the main menu
def show_menu():
    print("\n=== Grizzly Music Studio ===")
    print("1. View students")
    print("2. Add or update a student")
    print("3. Book a lesson")
    print("4. Record a lesson")
    print("5. Lesson report")
    print("6. Charts")
    print("7. Run booking simulation")
    print("8. Save and exit")


# Loads the data, runs the menu until the user exits, then saves both files
def main():
    students = studio.load_students()
    lessons = studio.load_lessons()

    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "8":
            studio.save_students(students)
            studio.save_lessons(lessons)
            print("Data saved. Goodbye!")
            break
        elif choice == "1":
            studio.view_students(students)
        elif choice == "2":
            studio.add_student(students)
        elif choice == "4":
            studio.record_lesson(students, lessons)
        elif choice == "5":
            reports.show_report(students, lessons)
            studio.view_bookings(lessons)
        elif choice == "6":
            reports.make_charts(students, lessons)
        elif choice == "7":
            simulation.run_simulation()
        elif choice == "3":
            studio.book_lesson(students, lessons)
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


main()