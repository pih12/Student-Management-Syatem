import sys
from database import Database
from student import Student

def main():
    # Instantiate the database class object
    db = Database()
    
    while True:
        print("\n" + "="*35)
        print("    STUDENT MANAGEMENT SYSTEM")
        print("="*35)
        print("1. Add Student & Marks")
        print("2. Update Existing Student")
        print("3. Delete Student")
        print("4. Generate Academic Results")
        print("5. Exit")
        print("="*35)
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '1':
            print("\n--- ADD STUDENT ---")
            name = input("Enter Student Name: ").strip()
            try:
                math = float(input("Enter Math Marks (out of 100): "))
                science = float(input("Enter Science Marks (out of 100): "))
                english = float(input("Enter English Marks (out of 100): "))
                
                # Using OOP to build a student object loosely coupled before sending to DB
                new_student = Student(None, name, math, science, english)
                db.add_student(new_student)
                print(f">>> Success! {name} has been added to the database.")
            except ValueError:
                print(">>> Error: Invalid input for marks. Please enter numeric values.")
                
        elif choice == '2':
            print("\n--- UPDATE STUDENT ---")
            try:
                s_id = int(input("Enter Student ID to update: "))
                name = input("Enter New Name: ").strip()
                math = float(input("Enter New Math Marks: "))
                science = float(input("Enter New Science Marks: "))
                english = float(input("Enter New English Marks: "))
                
                db.update_student(s_id, name, math, science, english)
                print(">>> Student updated successfully!")
            except ValueError:
                print(">>> Error: Invalid ID or Marks. Please enter valid values.")
                
        elif choice == '3':
            print("\n--- DELETE STUDENT ---")
            try:
                s_id = int(input("Enter Student ID to delete: "))
                db.delete_student(s_id)
                print(f">>> Student #{s_id} deleted successfully!")
            except ValueError:
                print(">>> Error: Invalid ID. Please enter a valid number.")
                
        elif choice == '4':
            print("\n--- ACADEMIC PERFORMANCE RESULTS ---")
            students = db.get_all_students()
            
            if not students:
                print(">>> No students exist in the database.")
                continue
                
            for s in students:
                print(f"[{s.student_id}] {s.name}")
                print(f"    Math: {s.math_mark} | Science: {s.science_mark} | English: {s.english_mark}")
                print(f"    Total: {s.get_total_marks()} / 300")
                print(f"    Average: {s.get_average():.2f}%")
                
                status = s.get_result_status()
                # Adding a bit of flair based on status
                if status == "Pass":
                    print(f"    Status: PASS (Congratulations!)")
                else:
                    print(f"    Status: FAIL (Needs Improvement)")
                print("-" * 35)
                
        elif choice == '5':
            print("\n>>> Exiting Student Management System. Goodbye!")
            sys.exit(0)
            
        else:
            print(">>> Invalid choice! Please select an option between 1 and 5.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n>>> Program interrupted by user. Exiting...")
        sys.exit(0)
