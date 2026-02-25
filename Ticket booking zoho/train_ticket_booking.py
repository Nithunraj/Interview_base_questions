# Train ticket Booking system
import json
import pandas as pd

class PassengerDetails:
    id_counter = 1

    def __init__(self,name,age,gender,birth_preference):
        self.passenger_id = f"T{PassengerDetails.id_counter}"
        PassengerDetails.id_counter += 1

        self.name = name
        self.age = age
        self.gender = gender
        self.birth_preference = birth_preference
        self.allotted_birth = None
        self.seat_number = None 
        self.ticket_status = None

    def __str__(self):
        return f"Ticket No: {self.passenger_id}, Name: {self.name}"
    
class TicketBooking:
    def __init__(self):
        self.lower = [1, 2]
        self.middle = [1, 2]
        self.upper = [1, 2]
        self.rac = [1, 2]
        self.waiting = [1, 2]

        self.confirmed_list = []
        self.rac_list = []
        self.waiting_list = []

    def book_tickets(self,passenger):
        # Senior citizen rule
        if passenger.age > 60 and self.lower:
            self.__allocate_confirmed(passenger, 'L', self.lower.pop())
            print("Ticket Confirmed")

        elif passenger.birth_preference == "L" and self.lower:
            self.__allocate_confirmed(passenger, 'L', self.lower.pop())
            print("Ticket Confirmed")
        
        elif passenger.birth_preference == "U" and self.upper:
            self.__allocate_confirmed(passenger, 'U', self.upper.pop())

        elif passenger.birth_preference == "M" and self.middle:
            self.__allocate_confirmed(passenger, 'M', self.middle.pop())
            print("Ticket Confirmed")

        elif self.lower:
            self.__allocate_confirmed(passenger, 'L', self.lower.pop())
            print("Ticket Confirmed")

        elif self.middle:
            self.__allocate_confirmed(passenger, 'M', self.middle.pop())
            print("Ticket Confirmed")
        
        elif self.upper:
            self.__allocate_confirmed(passenger, 'U', self.upper.pop())
            print("Ticket Confirmed")

        elif self.rac:
            passenger.ticket_status = "RAC"
            passenger.seat_number = self.rac.pop(0)

            self.rac_list.append(passenger)
            print("Ticket Booked in RAC")

        elif self.waiting:
            passenger.ticket_status = "Waiting"
            passenger.seat_number = self.waiting.pop(0)
            self.waiting_list.append(passenger)
            print("Added to Waiting List")

        else:
            print("No Tickets Available")


    def __allocate_confirmed(self,passenger,berth,seat_no):
        passenger.ticket_status = "Confirmed"
        passenger.allotted_birth = berth
        passenger.seat_number = seat_no

        self.confirmed_list.append(passenger)

    def print_booked_tickets(self):
        total_bookings = self.confirmed_list + self.rac_list + self.waiting_list
        df = pd.DataFrame(
            [   {"Passenger Id":bookings.passenger_id, 
                 "Passanger Name":bookings.name, 
                 "Ticket_Status":bookings.ticket_status,
                }
                for bookings in total_bookings
            ]
        )
        print(df)

    def cancel_ticket(self, pid):
        for booked_ticket in self.confirmed_list:
            if pid == booked_ticket.passenger_id:
                self.confirmed_list.remove(booked_ticket)
                print("Cancelled Successfully!")
                
                # Add seat back
                if booked_ticket.allotted_birth == "L":
                    self.lower.append(booked_ticket.seat_number)
                elif booked_ticket.allotted_birth == "M":
                    self.middle.append(booked_ticket.seat_number)
                elif booked_ticket.allotted_birth == "U":
                    self.upper.append(booked_ticket.seat_number)
                break

        else:
            print("Passenger Not Found!")
        self._move_rac_to_confirmed()

    def _move_rac_to_confirmed(self):
        if self.rac_list:
            rac_passenger = self.rac_list.pop(0)
            self.rac.append(rac_passenger.seat_number)

            if self.lower:
                berth = "L"
                seat_number = self.lower.pop(0)
            elif self.upper:
                berth = "U"
                seat_number = self.upper.pop(0)
            elif self.middle:
                berth = "M"
                seat_number = self.middle.pop(0)

            self.__allocate_confirmed(rac_passenger,berth,seat_number)
            self._move_wl_to_rac()

    def _move_wl_to_rac(self):
        if self.waiting_list:
            wl_passenger = self.waiting_list.pop(0)
            self.waiting.append(wl_passenger.seat_number)
            wl_passenger.ticket_status = "RAC"
            wl_passenger.seat_number = self.rac.pop(0)

            self.rac_list.append(wl_passenger)

    def available_tickets(self):
        print("Lower:", len(self.lower))
        print("Middle:", len(self.middle))
        print("Upper:", len(self.upper))
        print("RAC:", len(self.rac))
        print("Waiting:", len(self.waiting))

def main():

    debug = True

    booking = TicketBooking()

    while True:

        print("\n1.Book Ticket\n2.Cancel Ticket\n3.Print Booked\n4.Print Available\n5.Exit")
        choice = int(input("Enter choice: "))

        if choice == 1:

            if debug:

                with open("testcases.json","r") as f:
                    users = json.load(f)

                for user in users:

                    name = user['name']
                    age = user['age']
                    gender = user['gender']
                    birth_preference = user['birth_preference']

                    passenger = PassengerDetails(name,age,gender,birth_preference)
                    booking.book_tickets(passenger)
            else:
                name = input("Enter your name: ")
                age = int(input("Enter your age: "))
                gender = input("Enter your gender(Male/M or Female/F): ")
                birth_preference = input("Birth Preferences (L/M/U): ")
                passenger = PassengerDetails(name,age,gender,birth_preference)
                booking.book_tickets(passenger)

        elif choice == 2:
            pid = input("Enter your passenger id to cancel: ")
            booking.cancel_ticket(pid)

        elif choice == 3:
            booking.print_booked_tickets()

        elif choice == 4:
            booking.available_tickets()

        else:
            break

if __name__ == "__main__":
    main()