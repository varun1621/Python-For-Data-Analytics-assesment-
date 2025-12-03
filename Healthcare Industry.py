appointments = {}

def book_appointment():
    name = input("Patient name: ")
    age = int(input("Age: "))
    mobile = input("Mobile number: ")
    doctor = input("Preferred doctor: ")
    slot = input("Choose slot (10am/11am/12pm/2pm/3pm): ")

    key = (doctor, slot)
    if key not in appointments:
        appointments[key] = []

    if len(appointments[key]) < 3:
        appointments[key].append({'name': name, 'age': age, 'mobile': mobile})
        print("Appointment booked successfully!")
    else:
        print("Slot full. Choose another time.")

def view_appointment():
    mobile = input("Enter mobile number: ")
    found = False
    for slot in appointments.values():
        for appt in slot:
            if appt['mobile'] == mobile:
                print("Appointment found:", appt)
                found = True
    if not found:
        print("No appointment found.")

def cancel_appointment():
    mobile = input("Enter mobile number to cancel: ")
    for key in list(appointments.keys()):
        appointments[key] = [appt for appt in appointments[key] if appt['mobile'] != mobile]

    print("Appointment cancelled if it existed.")

while True:
    print("\n1. Book\n2. View\n3. Cancel\n4. Exit")
    choice = input("Enter choice: ")
    if choice == '1':
        book_appointment()
    elif choice == '2':
        view_appointment()
    elif choice == '3':
        cancel_appointment()
    elif choice == '4':
        break