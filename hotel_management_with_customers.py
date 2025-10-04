class HotelManagementSystem:
    def __init__(self):
        self.room_file = "rooms.txt"
        self.customer_file = "customers.txt"
        self.admin_password = "admin123"

    def add_room(self, room_number, room_type, price):
        with open(self.room_file, "a") as file:
            file.write(f"ROOM,{room_number},{room_type},{price},Available\n")
        print(f"Room {room_number} added successfully.")

    def save_customer(self, customer_name, room_number):
        with open(self.customer_file, "a") as file:
            file.write(f"{customer_name},{room_number}\n")

    def remove_customer(self, customer_name):
        updated_lines = []
        with open(self.customer_file, "r") as file:
            lines = file.readlines()

        for line in lines:
            if not line.startswith(customer_name + ","):
                updated_lines.append(line)

        with open(self.customer_file, "w") as file:
            file.writelines(updated_lines)

    def book_room(self, customer_name, room_number):
        booked = False
        with open(self.room_file, "r") as file:
            lines = file.readlines()

        with open(self.room_file, "w") as file:
            for line in lines:
                if line.startswith("ROOM") and line.split(",")[1] == room_number and "Available" in line:
                    parts = line.strip().split(",")
                    parts[-1] = "Occupied"
                    file.write(",".join(parts) + "\n")
                    booked = True
                else:
                    file.write(line)

        if booked:
            self.save_customer(customer_name, room_number)
            print(f"Room {room_number} booked successfully for {customer_name}!")
        else:
            print("Room is either not available or already booked.")

    def checkout(self, customer_name):
        updated_lines = []
        removed = False
        customer_room = None

        with open(self.customer_file, "r") as file:
            customer_lines = file.readlines()

        for line in customer_lines:
            if line.startswith(customer_name + ","):
                customer_room = line.strip().split(",")[1]
                removed = True
            else:
                updated_lines.append(line)

        with open(self.customer_file, "w") as file:
            file.writelines(updated_lines)

        if not customer_room:
            print("Customer not found.")
            return

        with open(self.room_file, "r") as file:
            room_lines = file.readlines()

        with open(self.room_file, "w") as file:
            for line in room_lines:
                if line.startswith("ROOM") and line.split(",")[1] == customer_room:
                    parts = line.strip().split(",")
                    parts[-1] = "Available"
                    file.write(",".join(parts) + "\n")
                else:
                    file.write(line)

        if removed:
            print(f"{customer_name} has checked out from room {customer_room}.")

    def view_rooms(self):
        print("\n--- Room List ---")
        with open(self.room_file, "r") as file:
            for line in file:
                if line.startswith("ROOM"):
                    print(line.strip())


    def admin_login(self):
        password = input("Enter admin password: ")
        return password == self.admin_password

    def admin_menu(self):
        while True:
            print("\nAdmin Menu:")
            print("1. Add Room")
            print("2. View Rooms")
            print("4. Logout")
            choice = input("Choose an option: ")
            if choice == '1':
                room_number = input("Enter room number: ")
                room_type = input("Enter room type: ")
                price = input("Enter room price: ")
                self.add_room(room_number, room_type, price)
            elif choice == '2':
                self.view_rooms()
            elif choice == '3':
                self.view_bookings()
            elif choice == '4':
                break
            else:
                print("Invalid choice.")

    def customer_menu(self):
        while True:
            print("\nCustomer Menu:")
            print("1. Book Room")
            print("2. Checkout")
            print("3. View Rooms")
            print("4. Exit")
            choice = input("Choose an option: ")
            if choice == '1':
                customer_name = input("Enter your name: ")
                room_number = input("Enter room number to book: ")
                self.book_room(customer_name, room_number)
            elif choice == '2':
                customer_name = input("Enter your name: ")
                self.checkout(customer_name)
            elif choice == '3':
                self.view_rooms()
            elif choice == '4':
                break
            else:
                print("Invalid choice.")

    def run(self):
        while True:
            print("\n--- Welcome to the Hotel Management System ---")
            print("1. Admin Login")
            print("2. Customer Menu")
            print("3. Exit")
            choice = input("Choose an option: ")
            if choice == '1':
                if self.admin_login():
                    self.admin_menu()
                else:
                    print("Invalid password.")
            elif choice == '2':
                self.customer_menu()
            elif choice == '3':
                print("Exiting system. Goodbye!")
                break
            else:
                print("Invalid choice.")

if __name__ == "__main__":
    hms = HotelManagementSystem()
    hms.run()
