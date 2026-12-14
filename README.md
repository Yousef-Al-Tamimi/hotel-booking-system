# Hotel Booking System (Python)

A desktop hotel management app built with Python and Tkinter. It has two roles: customers can book rooms, and employees can manage rooms and bookings. Data is saved to text files, so it is kept between runs.

## Features

**Customer**
- Sign in and see the available rooms
- Book a room for a number of nights

**Employee**
- See available and booked rooms side by side
- Add new rooms (Single, Double, Suite) with a price
- Book a room for a guest or cancel a booking

**General**
- Input validation (empty names, numbers only where needed, positive prices and nights)
- Room data saved to `hotel_data.txt`
- A checkout file (`customer_checkout.txt`) generated automatically with each guest's check-out date and total cost

## Tech

Python 3 · Tkinter · Object-oriented design (`Hotel` class for the logic, `HotelApp` class for the interface)

## Run

```bash
python hotel_booking.py
```

Demo logins:

| Role | Username | Password |
|---|---|---|
| Customer | any email ending in `@customer.com` | `customer123` |
| Employee | `employee` | `employee123` |

> This is a university project. The logins are hard-coded demo accounts, not real authentication.
