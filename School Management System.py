class SchoolManagement:
    def __init__(self):
        self.students = {}
        self.next_id = 1

    def new_admission(self):
        name = input("Student name: ")
        age = int(input("Age: "))
        student_class = int(input("Class (1-12): "))
        mobile = input("Guardian's mobile number: ")

        
        if age < 5 or age > 18:
            print("Invalid age. Must be between 5 and 18.")
            return
        if not (mobile.isdigit() and len(mobile) == 10):
            print("Invalid mobile number. Must be 10 digits.")
            return

        student_id = self.next_id
        self.students[student_id] = {
            'name': name,
            'age': age,
            'classa': student_class,
            'mobile': mobile
        }
        self.next_id += 1
        print(f"Admission successful! Student ID: {student_id}")

    def view_student(self):
        student_id = int(input("Enter student ID: "))
        if student_id in self.students:
            print("Student Details:", self.students[student_id])
        else:
            print("No student found with this ID.")

    def update_student(self):
        student_id = int(input("Enter student ID to update: "))
        if student_id in self.students:
            print("1. Update Mobile\n2. Update Class")
            choice = input("Enter choice: ")
            if choice == '1':
                new_mobile = input("Enter new mobile number: ")
                if new_mobile.isdigit() and len(new_mobile) == 10:
                    self.students[student_id]['mobile'] = new_mobile
                    print("Mobile updated successfully!")
                else:
                    print("Invalid mobile number.")
            elif choice == '2':
                new_class = int(input("Enter new class (1-12): "))
                if 1 <= new_class <= 12:
                    self.students[student_id]['class'] = new_class
                    print("Class updated successfully!")
                else:
                    print("Invalid class.")
        else:
            print("No student found with this ID.")

    def remove_student(self):
        student_id = int(input("Enter student ID to remove: "))
        if student_id in self.students:
            del self.students[student_id]
            print("Student record removed successfully!")
        else:
            print("No student found with this ID.")


# Menu
school = SchoolManagement()

while True:
    print("\n1. New Admission\n2. View Student\n3. Update Student\n4. Remove Student\n5. Exit")
    choice = input("Enter choice: ")
    if choice == '1':
        school.new_admission()
    elif choice == '2':
        school.view_student()
    elif choice == '3':
        school.update_student()
    elif choice == '4':
        school.remove_student()
    elif choice == '5':
        break