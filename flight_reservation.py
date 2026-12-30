
users = {("deepa", "1234"), ("anu", "5678")}

flights = {
    "F101": {"route": ("Chennai", "Delhi"), "fare": 4500, "seats": 5},
    "F102": {"route": ("Trichy", "Mumbai"), "fare": 3500, "seats": 3},
    "F103": {"route": ("Chennai", "Bangalore"), "fare": 2500, "seats": 4}
}

tickets = []


class Ticket:

    def __init__(self, number, passenger, flight, fare):

        self.number = number
        self.passenger = passenger
        self.flight = flight
        self.fare = fare
        self.status = "Pending"

    def display(self):

        print("Ticket No:", self.number)
        print("Passenger:", self.passenger)
        print("Flight:", self.flight)
        print("Fare: Rs.", self.fare)
        print("Status:", self.status)


def show_flights():

    for code in flights:

        data = flights[code]

        print(code, data["route"][0], "to", data["route"][1])
        print("Fare: Rs.", data["fare"], "| Seats:", data["seats"])

def book_ticket(username):

    show_flights()

    code = input("Enter flight number: ").upper()

    if code not in flights:
        print("Invalid flight number.")

    elif flights[code]["seats"] == 0:
        print("No seats available.")

    else:

        number = str(len(tickets) + 1)

        fare = flights[code]["fare"]

        ticket = Ticket(number, username, code, fare)

        tickets.append(ticket)

        flights[code]["seats"] -= 1

        print("Booking successful! Waiting for cashier approval.")

        ticket.display()

def passenger_menu():

    username = input("Enter username: ")
    password = input("Enter password: ")

    if (username, password) not in users:
        print("Invalid username or password.")
        return

    print("Welcome,", username)

    while True:

        print("\n--- PASSENGER MENU ---")
        print("1. Check availability and fare")
        print("2. Book ticket")
        print("3. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            show_flights()

        elif choice == "2":
            book_ticket(username)

        elif choice == "3":
            break

        else:
            print("Invalid choice.")


def find_ticket():

    number = input("Enter ticket number: ")

    for ticket in tickets:

        if ticket.number == number:
            return ticket

    print("Ticket not found.")
    return None

def approve_ticket():

    ticket = find_ticket()

    if ticket is None:
        return

    if ticket.status == "Pending":

        ticket.status = "Approved"

        print("Ticket approved successfully.")

    else:
        print("Ticket is already approved or issued.")

def issue_ticket():

    ticket = find_ticket()

    if ticket is None:
        return

    if ticket.status == "Approved":
        ticket.status = "Issued"

        print("\n--- ISSUED TICKET ---")
        ticket.display()

    else:
        print("Ticket must be approved and not already issued.")

def cashier_menu():

    while True:

        print("\n--- CASHIER MENU ---")
        print("1. View all tickets")
        print("2. Approve ticket")
        print("3. Issue ticket")
        print("4. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            if len(tickets) == 0:
                print("No tickets booked.")

            else:

                # Display all booked tickets
                for ticket in tickets:
                    ticket.display()

        elif choice == "2":
            approve_ticket()

        elif choice == "3":
            issue_ticket()

        elif choice == "4":
            break

        else:
            print("Invalid choice.")


while True:

    print("\n--- FLIGHT RESERVATION SYSTEM ---")
    print("1. Passenger")
    print("2. Cashier")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        passenger_menu()

    elif choice == "2":
        cashier_menu()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")