class BusReservation:
    def __init__(self):
        
        self.routes = {
            "Mumbai to Pune": 500,
            "Delhi to Jaipur": 600,
            "Surat to Ahmedabad": 400,
            "Bangalore to Mysore": 350
        }
        self.tickets = {}
        self.next_ticket_id = 1
        self.seats = {}  

    def show_routes(self):
        print("\nAvailable Routes:")
        for route, price in self.routes.items():
            print(f"{route} - ₹{price}")

    def book_ticket(self):
        name = input("Passenger name: ")
        age = int(input("Age: "))
        mobile = input("Mobile number: ")
        self.show_routes()
        route = input("Enter route exactly as shown above: ")

        if route not in self.routes:
            print("Invalid route selected.")
            return

        if route not in self.seats:
            self.seats[route] = []
            
        if len(self.seats[route]) >= 40:
            print("Sorry, bus is full for this route.")
            return

        seat_no = len(self.seats[route]) + 1
        ticket_id = self.next_ticket_id
        self.next_ticket_id += 1

        ticket = {
            'ticket_id': ticket_id,
            'name': name,
            'age': age,
            'mobile': mobile,
            'route': route,
            'seat_no': seat_no,
            'price': self.routes[route]
        }

        self.tickets[ticket_id] = ticket
        self.seats[route].append(ticket_id)

        print(f"Ticket booked successfully! Ticket ID: {ticket_id}, Seat No: {seat_no}")

    def view_ticket(self):
        ticket_id = int(input("Enter Ticket ID: "))
        if ticket_id in self.tickets:
            print("Ticket Details:", self.tickets[ticket_id])
        else:
            print("No ticket found with this ID.")

    def cancel_ticket(self):
        ticket_id = int(input("Enter Ticket ID to cancel: "))
        if ticket_id in self.tickets:
            route = self.tickets[ticket_id]['route']
            self.seats[route].remove(ticket_id)
            del self.tickets[ticket_id]
            print("Ticket cancelled successfully!")
        else:
            print("No ticket found with this ID.")


bus = BusReservation()

while True:
    print("\n1. Show Routes\n2. Book Ticket\n3. View Ticket\n4. Cancel Ticket\n5. Exit")
    choice = input("Enter choice: ")
    if choice == '1':
        bus.show_routes()
    elif choice == '2':
        bus.book_ticket()
    elif choice == '3':
        bus.view_ticket()
    elif choice == '4':
        bus.cancel_ticket()
    elif choice == '5':
        break