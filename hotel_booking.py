from tkinter import *
from datetime import date

class Hotel:
    def __init__(self, name):
        self.name = name
        self.rooms = {}
        self.load_data()

    def add_room(self, room_number, room_type, price):
        if price <= 0:
            return "Please enter a positive number for price."
        self.rooms[room_number] = {
            "room_type": room_type,
            "price": price,
            "available": True,
            "customer_name": None,
            "nights": None
        }
        self.save_data()
        return "Room added successfully."

    def load_data(self):
        try:
            with open("hotel_data.txt", "r") as file:
                for line in file:
                    parts = line.strip().split(",")
                    if len(parts) == 6:
                        room_number, room_type, price, available, customer_name, nights = parts
                        self.rooms[int(room_number)] = {
                            "room_type": room_type,
                            "price": float(price.replace('$', '')),
                            "available": available == "True",
                            "customer_name": None if customer_name == "None" else customer_name,
                            "nights": None if nights == "None" else int(nights)
                        }
        except FileNotFoundError:
            print("Data file not found. Starting with an empty hotel.")
        
    def save_data(self):
        with open("hotel_data.txt", "w") as file:
            for room_number, details in self.rooms.items():
                file.write(f"{room_number},{details['room_type']},${details['price']},{details['available']},{details['customer_name']},{details['nights']}\n")

    def generate_checkout_file(self):
        with open("customer_checkout.txt", "w") as file:
            for room_number, details in self.rooms.items():
                if not details["available"]:
                    customer_name = details["customer_name"]
                    nights = details["nights"]
                    room_type = details["room_type"]
                    price = details["price"]

                    check_in_date = date.today().isoformat()
                    check_out_date = self.add_days(check_in_date, nights)

                    total_amount = price * nights

                    file.write(f"{customer_name},{room_number},{room_type},{check_out_date},${total_amount:,.2f}\n")

    def add_days(self, start_date, days):
        year, month, day = map(int, start_date.split('-'))
        day += days
        while True:
            if month == 2:
                if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                    days_in_month = 29
                else:
                    days_in_month = 28
            elif month in [4, 6, 9, 11]:
                days_in_month = 30
            else:
                days_in_month = 31

            if day <= days_in_month:
                break
            else:
                day -= days_in_month
                month += 1
                if month > 12:
                    month = 1
                    year += 1
        return f"{year:04d}-{month:02d}-{day:02d}"

    def book_room(self, room_number, customer_name, nights):
        if room_number in self.rooms and self.rooms[room_number]["available"]:
            if nights <= 0:
                return "Number of nights must be positive."
            self.rooms[room_number]["available"] = False
            self.rooms[room_number]["customer_name"] = customer_name
            self.rooms[room_number]["nights"] = nights
            self.save_data()
            self.generate_checkout_file()
            return "Room booked successfully."
        return "Room is not available."

    def cancel_booking(self, room_number):
        if room_number in self.rooms and not self.rooms[room_number]["available"]:
            self.rooms[room_number]["available"] = True
            self.rooms[room_number]["customer_name"] = None
            self.rooms[room_number]["nights"] = None
            self.save_data()
            self.generate_checkout_file()
            return "Booking canceled successfully."
        return "No booking found for this room."

    def get_available_rooms(self):
        return {room_number: details for room_number, details in self.rooms.items() if details["available"]}

    def get_booked_rooms(self):
        return {room_number: details for room_number, details in self.rooms.items() if not details["available"]}


class HotelApp:
    def __init__(self, master, hotel):
        self.master = master
        self.hotel = hotel
        self.master.title("Hotel of Petra")
        self.main_window()

    def main_window(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        Label(self.master, text="Welcome to Hotel of Petra", font=("Arial", 20, "bold"), fg="blue").pack(pady=20)
        Button(self.master, text="Sign In as Customer", font=("Arial", 14), command=self.customer_signin_window).pack(pady=10)
        Button(self.master, text="Sign In as Employee", font=("Arial", 14), command=self.employee_signin_window).pack(pady=10)

    def customer_signin_window(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        Label(self.master, text="Customer Sign In", font=("Arial", 16, "bold")).pack(pady=20)

        Label(self.master, text="Email/Domain:").pack()
        self.username_entry = Entry(self.master)
        self.username_entry.pack(pady=5)

        Label(self.master, text="Password:").pack()
        self.password_entry = Entry(self.master, show="*")
        self.password_entry.pack(pady=5)

        self.signin_feedback = Label(self.master, text="", fg="red")
        self.signin_feedback.pack(pady=5)

        Button(self.master, text="Sign in as Customer", font=("Arial", 12), command=self.customer_signin).pack(pady=5)
        Button(self.master, text="Back", font=("Arial", 12), command=self.main_window).pack(pady=5)

    def customer_signin(self):
        email = self.username_entry.get()
        password = self.password_entry.get()
        if email.endswith("@customer.com") and password == "customer123":
            self.customer_dashboard()
        else:
            self.signin_feedback.config(text="Invalid email or password for customer.")

    def customer_dashboard(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        Label(self.master, text="Book the room you want", font=("Arial", 16, "bold")).pack(pady=20)

        Label(self.master, text="Available Rooms:").pack()
        self.available_rooms_listbox = Listbox(self.master, width=50)
        self.available_rooms_listbox.pack(pady=5)

        for room_number, details in self.hotel.get_available_rooms().items():
            self.available_rooms_listbox.insert(END, f"Room {room_number}: {details['room_type']}, ${details['price']:,.2f}")

        Label(self.master, text="Room Number:").pack()
        self.customer_room_entry = Entry(self.master)
        self.customer_room_entry.pack(pady=5)

        Label(self.master, text="Customer Name:").pack()
        self.customer_name_entry = Entry(self.master)
        self.customer_name_entry.pack(pady=5)

        Label(self.master, text="Number of Nights:").pack()
        self.customer_nights_entry = Entry(self.master)
        self.customer_nights_entry.pack(pady=5)

        self.customer_feedback = Label(self.master, text="", fg="green")
        self.customer_feedback.pack(pady=5)

        Button(self.master, text="Book Room", font=("Arial", 12), command=self.book_room).pack(pady=5)
        Button(self.master, text="Back", font=("Arial", 12), command=self.main_window).pack(pady=5)

    def book_room(self):
        try:
            room_number = int(self.customer_room_entry.get())
            customer_name = self.customer_name_entry.get()
            nights = int(self.customer_nights_entry.get())
            if not customer_name:
                self.customer_feedback.config(text="Customer name cannot be empty.", fg="red")
                return
            if customer_name.isdigit():
                self.customer_feedback.config(text="Customer name cannot be numbers.", fg="red")
                return 
            if nights <= 0:
                self.customer_feedback.config(text="Number of nights must be positive.", fg="red")
                return
            message = self.hotel.book_room(room_number, customer_name, nights)
            color = "green" if "success" in message else "red"
            self.customer_feedback.config(text=message, fg=color)
            self.update_room_lists_customer()
        except ValueError:
            self.customer_feedback.config(text="Invalid input. Make sure room number and nights are numbers.", fg="red")
    def update_room_lists_customer(self):
        self.available_rooms_listbox.delete(0, END)
        for room_number, details in self.hotel.get_available_rooms().items():
            self.available_rooms_listbox.insert(END, f"Room {room_number}: {details['room_type']}, ${details['price']:,.2f}")



    def employee_signin_window(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        Label(self.master, text="Employee Sign In", font=("Arial", 16, "bold")).pack(pady=20)

        Label(self.master, text="Domain:").pack()
        self.employee_username_entry = Entry(self.master)
        self.employee_username_entry.pack(pady=5)

        Label(self.master, text="Password:").pack()
        self.employee_password_entry = Entry(self.master, show="*")
        self.employee_password_entry.pack(pady=5)

        self.employee_signin_feedback = Label(self.master, text="", fg="red")
        self.employee_signin_feedback.pack(pady=5)

        Button(self.master, text="Sign in as Employee", font=("Arial", 12), command=self.employee_signin).pack(pady=5)
        Button(self.master, text="Back", font=("Arial", 12), command=self.main_window).pack(pady=5)

    def employee_signin(self):
        domain = self.employee_username_entry.get()
        password = self.employee_password_entry.get()
        if domain == "employee" and password == "employee123":
            self.employee_dashboard()
        else:
            self.employee_signin_feedback.config(text="Invalid domain or password for employee.")

    def employee_dashboard(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        Label(self.master, text="Employee Dashboard", font=("Arial", 16, "bold")).pack(pady=20)

        Label(self.master, text="Available Rooms:").pack()
        self.available_rooms_listbox = Listbox(self.master, width=50)
        self.available_rooms_listbox.pack(pady=5)

        Label(self.master, text="Booked Rooms:").pack()
        self.booked_rooms_listbox = Listbox(self.master, width=50)
        self.booked_rooms_listbox.pack(pady=5)

        self.employee_feedback = Label(self.master, text="", fg="green")
        self.employee_feedback.pack(pady=5)

        frame = Frame(self.master)
        frame.pack(pady=10)

        add_room_frame = Frame(frame)
        add_room_frame.grid(row=0, column=0, padx=10)

        Label(add_room_frame, text="Add a Room:").grid(row=0, column=0, columnspan=2)
        Label(add_room_frame, text="Room Number:").grid(row=1, column=0)
        self.employee_room_number_entry = Entry(add_room_frame)
        self.employee_room_number_entry.grid(row=1, column=1, pady=5)

        Label(add_room_frame, text="Room Type:").grid(row=2, column=0)
        self.employee_room_type_entry = Entry(add_room_frame)
        self.employee_room_type_entry.grid(row=2, column=1, pady=5)

        Label(add_room_frame, text="Room Price (USD):").grid(row=3, column=0)
        self.employee_room_price_entry = Entry(add_room_frame)
        self.employee_room_price_entry.grid(row=3, column=1, pady=5)

        Button(add_room_frame, text="Add Room", font=("Arial", 12), command=self.add_room).grid(row=4, columnspan=2, pady=5)

        book_room_frame = Frame(frame)
        book_room_frame.grid(row=0, column=1, padx=10)

        Label(book_room_frame, text="Book a Room:").grid(row=0, column=0, columnspan=2)
        Label(book_room_frame, text="Room Number:").grid(row=1, column=0)
        self.employee_booking_room_number_entry = Entry(book_room_frame)
        self.employee_booking_room_number_entry.grid(row=1, column=1, pady=5)

        Label(book_room_frame, text="Customer Name:").grid(row=2, column=0)
        self.employee_booking_customer_name_entry = Entry(book_room_frame)
        self.employee_booking_customer_name_entry.grid(row=2, column=1, pady=5)

        Label(book_room_frame, text="Number of Nights:").grid(row=3, column=0)
        self.employee_booking_nights_entry = Entry(book_room_frame)
        self.employee_booking_nights_entry.grid(row=3, column=1, pady=5)

        Button(book_room_frame, text="Book Room", font=("Arial", 12), command=self.book_room_employee).grid(row=4, columnspan=2, pady=5)

        cancel_booking_frame = Frame(self.master)
        cancel_booking_frame.pack(pady=10)

        Label(cancel_booking_frame, text="Cancel a Booking:").grid(row=0, column=0, columnspan=2)
        Label(cancel_booking_frame, text="Room Number:").grid(row=1, column=0)
        self.employee_cancel_room_number_entry = Entry(cancel_booking_frame)
        self.employee_cancel_room_number_entry.grid(row=1, column=1, pady=5)

        Button(cancel_booking_frame, text="Cancel Booking", font=("Arial", 12), command=self.cancel_booking_employee).grid(row=2, columnspan=2, pady=5)

        self.update_room_lists()

    def cancel_booking_employee(self):
        try:
            room_number = int(self.employee_cancel_room_number_entry.get())
            message = self.hotel.cancel_booking(room_number)
            if "canceled" in message:
                self.employee_feedback.config(text=message, fg="green")
            else:
                self.employee_feedback.config(text=message, fg="red")
            self.update_room_lists()
        except ValueError:
            self.employee_feedback.config(text="Invalid room number.", fg="red")

    def add_room(self):
        try:
            room_number = int(self.employee_room_number_entry.get())
            room_type = self.employee_room_type_entry.get().upper()
            price = float(self.employee_room_price_entry.get())
            
            if room_type not in  ["SINGLE", "DOUBLE", "SUITE"] :
                return  self.employee_feedback.config(text = "Incorrect room type// Single-Double-Suite", fg= "red")
            message = self.hotel.add_room(room_number, room_type, price)
            self.employee_feedback.config(text=message, fg="green" if "success" in message else "red")
            self.update_room_lists()
        except ValueError:
            self.employee_feedback.config(text="Invalid input. Ensure room number and price are valid numbers.", fg="red")

    def book_room_employee(self):
        try:
            room_number = int(self.employee_booking_room_number_entry.get())
            customer_name = self.employee_booking_customer_name_entry.get()
            nights = int(self.employee_booking_nights_entry.get())
            if not customer_name:
                self.employee_feedback.config(text="Customer name cannot be empty.", fg="red")
                return
            if customer_name.isdigit():
                self.employee_feedback.config(text="Customer name cannot be numbers.", fg="red")
                return
            if nights <= 0:
                self.employee_feedback.config(text="Please enter a positive number for nights.", fg="red")
                return
            message = self.hotel.book_room(room_number, customer_name, nights)
            if "not available" in message:
                self.employee_feedback.config(text=message, fg="red")
            else:
                self.employee_feedback.config(text=message, fg="green")
            self.update_room_lists()
        except ValueError:
            self.employee_feedback.config(text="Invalid input. Ensure room number and nights are valid numbers.", fg="red")


    def update_room_lists(self):
        self.available_rooms_listbox.delete(0, END)
        for room_number, details in self.hotel.get_available_rooms().items():
            self.available_rooms_listbox.insert(END, f"Room {room_number}: {details['room_type']}, ${details['price']:,.2f}")
        
        self.booked_rooms_listbox.delete(0, END)
        for room_number, details in self.hotel.get_booked_rooms().items():
            self.booked_rooms_listbox.insert(END, f"Room {room_number}: {details['customer_name']} - {details['room_type']} for {details['nights']} nights")


if __name__ == "__main__":
    root = Tk()
    hotel = Hotel("Hotel of Petra")
    app = HotelApp(root, hotel)
    root.mainloop()