import csv
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, time
from __init__ import RESOURCE_TYPES, VALID_TIME_RANGE, RESOURCE_CAPACITY

# -------------------------------
# MAIN APP
# -------------------------------
class UniSchedulerApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("UniScheduler")
        self.geometry("1100x700")
        self.minsize(1000, 650)
        self.configure(bg="#eef2f7")

        self.current_user = None

        self.style = ttk.Style(self)
        self.style.theme_use("clam")

        self.style.configure("TButton",
                             padding=8,
                             font=("Bahnschrift", 10))

        self.style.configure("Title.TLabel",
                             font=("Bahnschrift", 22, "bold"),
                             background="#eef2f7")

        self.style.configure("Sub.TLabel",
                             font=("Bahnschrift", 10),
                             background="#eef2f7")

        self.container = tk.Frame(self, bg="#eef2f7")
        self.container.pack(fill="both", expand=True)

        self.frames = {}

        for F in (LoginPage, RegisterPage, MainPage):
            frame = F(self.container, self)
            self.frames[F] = frame
            frame.place(relwidth=1, relheight=1)

        self.show_frame(LoginPage)

    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()

    def login(self, username):
        self.current_user = username
        self.frames[MainPage].update_welcome(username)
        self.show_frame(MainPage)


# -------------------------------
# LOGIN PAGE
# -------------------------------
class LoginPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#eef2f7")
        self.controller = controller

        # Center wrapper inside page
        wrapper = tk.Frame(self, bg="#eef2f7")
        wrapper.place(relx=0.5, rely=0.5, anchor="center")

        ttk.Label(
            wrapper,
            text="UniScheduler",
            style="Title.TLabel"
        ).pack(pady=20)

        ttk.Label(
            wrapper,
            text="University Room Booking System",
            style="Sub.TLabel"
        ).pack()

        card = tk.Frame(wrapper, bg="white", bd=1, relief="solid")
        card.pack(pady=30, ipadx=25, ipady=25)

        tk.Label(card, text="Username", bg="white").pack(anchor="w")
        self.user_entry = ttk.Entry(card, width=35)
        self.user_entry.pack(pady=8)

        tk.Label(card, text="Password", bg="white").pack(anchor="w")
        self.pass_entry = ttk.Entry(card, width=35, show="*")
        self.pass_entry.pack(pady=8)

        tk.Button(
            card,
            text="Login",
            command=self.do_login
        ).pack(pady=20)

        tk.Label(
            card,
            text="Usernames must be alphanumeric.\n Passwords must be at least 8 characters.",
            fg="gray",
            bg="white"
        ).pack()
        tk.Button(card,
          text="Register New User",
          command=lambda: controller.show_frame(RegisterPage)
          ).pack(pady=5)

    def do_login(self):
        from auth import (
            generate_user_db,
            hash_password,
            username_validation,
            password_validation,
        )
        import csv


        generate_user_db() # if db does not exist, this creates it

        username = self.user_entry.get()
        password = self.pass_entry.get()

        if not (username_validation(username)) or not(password_validation(password)):
            messagebox.showerror("Error", "Invalid username or password.")
            return None

        # -- find stored hash for username --------------------------
        with open("users.csv", "r") as f:
            hit = False
            reader = csv.reader(f)
            for row in reader:
                # -- if exists extract uuid from db -----------------
                if row[1] == username:
                    stored_hash, salt = row[-2], row[-1]

                    # returns (hash, salt), salt dumped
                    hashed_password, _ = hash_password(password, salt)
                    hit = True
                    if hashed_password == stored_hash:
                        self.controller.login(username)
                    else:
                        messagebox.showerror("Error", "Incorrect password.")
                        return None


            if not hit:
                messagebox.showerror("Error", "Username not found.")
                return None





# -------------------------------
# REGISTER PAGE
# -------------------------------
class RegisterPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#eef2f7")
        self.controller = controller

        wrapper = tk.Frame(self, bg="#eef2f7")
        wrapper.place(relx=0.5, rely=0.5, anchor="center")

        ttk.Label(wrapper,
                  text="Register User",
                  style="Title.TLabel").pack(pady=20)

        card = tk.Frame(wrapper, bg="white", bd=1, relief="solid")
        card.pack(ipadx=25, ipady=25)

        tk.Label(card, text="Full Name", bg="white").pack(anchor="w")
        self.name_entry = ttk.Entry(card, width=35)
        self.name_entry.pack(pady=5)

        tk.Label(card, text="Username", bg="white").pack(anchor="w")
        self.user_entry = ttk.Entry(card, width=35)
        self.user_entry.pack(pady=5)

        tk.Label(card, text="Password", bg="white").pack(anchor="w")
        self.pass_entry = ttk.Entry(card, width=35, show="*")
        self.pass_entry.pack(pady=5)

        tk.Label(card, text="Role", bg="white").pack(anchor="w")
        self.role = ttk.Combobox(card,
                                 values=["Student", "Lecturer", "Admin"],
                                 state="readonly",
                                 width=32)
        self.role.pack(pady=5)

        tk.Button(card,
                  text="Create User",
                  command=self.register_user).pack(pady=10)

        tk.Button(card,
                  text="Back to Login",
                  command=lambda: controller.show_frame(LoginPage)
                  ).pack()

    def register_user(self):
        from auth import (
            hash_password,
            username_validation,
            password_validation,
            register_user,
            generate_user_db
        )
        import csv

        name = self.name_entry.get().strip()
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()
        role = self.role.get()

        if not (username_validation(username)) or not(password_validation(password)):
            messagebox.showerror("Error", "Invalid username or password.")
            return None

        generate_user_db()

        # -- Check if username in db --------------------------------
        with open("users.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                # -- if exists raise error --------------------------
                if row[1] == username:
                    messagebox.showerror("Error", "Username already exists.")
                    return None

        hashed_password, salt = hash_password(password)
        register_user(name, username, role, hashed_password, salt)
        messagebox.showinfo("Success",
                            "User Registered Successfully.")


# -------------------------------
# MAIN PAGE WITH SIDEBAR
# -------------------------------
class MainPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#eef2f7")
        self.controller = controller

        self.sidebar = tk.Frame(self, bg="#1f2937", width=220)
        self.sidebar.pack(side="left", fill="y")

        self.content = tk.Frame(self, bg="#eef2f7")
        self.content.pack(side="right", fill="both", expand=True)

        self.welcome = tk.Label(self.sidebar,
                                text="",
                                bg="#1f2937",
                                fg="white",
                                font=("Bahnschrift", 16, "bold"),
                                justify="center")
        self.welcome.pack(pady=20, padx=15)

        self.make_sidebar_button("Dashboard", self.show_dashboard)
        self.make_sidebar_button("Booking", self.show_booking)
        self.make_sidebar_button("Manage Bookings", self.show_manage)
        self.make_sidebar_button("Search", self.show_search)
        # self.make_sidebar_button("Timetable", self.show_timetable)
        self.make_sidebar_button("Logout", self.logout)

        self.dashboard = Dashboard(self.content, self.controller)
        self.booking = BookingPage(self.content)
        self.manage = ManageBookingsPage(self.content, self.controller)
        self.search = SearchPage(self.content)
        # self.timetable = TimetablePage(self.content)

        for frame in (self.dashboard, self.booking, self.manage, self.search, ):
            frame.place(relwidth=1, relheight=1)

        self.show_dashboard()
#-------------------------------- Side Bar Complete -----------------------------
    def make_sidebar_button(self, text, command):
        btn = tk.Button(self.sidebar,
                        text=text,
                        command=command,
                        bg="#374151",
                        fg="white",
                        relief="flat",
                        height=2)
        btn.pack(fill="x", padx=15, pady=5)

    def update_welcome(self, username):
        self.welcome.config(text=f"Welcome\n{username}")

    def show_dashboard(self):
        self.dashboard.load_user_bookings()
        self.dashboard.tkraise()

    def show_booking(self):
        self.booking.tkraise()

    def show_manage(self):
        self.manage.load_bookings()
        self.manage.tkraise()

    def show_search(self):
        self.search.tkraise()

    # def show_timetable(self):
    #     self.timetable.tkraise()

    def logout(self):
        self.controller.show_frame(LoginPage)


# -------------------------------
# DASHBOARD
# -------------------------------
class Dashboard(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#eef2f7")
        self.controller = controller

        tk.Label(self,
                 text="Dashboard",
                 font=("Bahnshcrift", 22, "bold"),
                 bg="#eef2f7").pack(pady=25)

        cards = tk.Frame(self, bg="#eef2f7")
        cards.pack()

        available_rooms = ""
        upcoming_bookings = ""

        self.make_card(cards, "Upcoming Bookings", upcoming_bookings)
        self.make_card(cards, "Available Rooms Today", available_rooms)
        self.make_card(cards, "System Status", "Online")

        tk.Label(
            self,
            text="My Bookings",
            font=("Bahnschrift", 14, "bold"),
            bg="#eef2f7"
        ).pack(pady=15)

        self.tree = ttk.Treeview(
            self,
            columns=("date", "time", "room", "attendees"),
            show="headings",
            height=6
        )

        self.tree.heading("date", text="Date")
        self.tree.heading("time", text="Time")
        self.tree.heading("room", text="Room")
        self.tree.heading("attendees", text="Attendees")

        self.tree.pack(pady=10)

        ttk.Button(
            self,
            text="Delete Selected",
            command=self.delete_booking
        ).pack()

    def make_card(self, parent, title, value):
        card = tk.Frame(parent, bg="white", width=220, height=130,
                        bd=1, relief="solid")
        card.pack(side="left", padx=15, pady=15)

        tk.Label(card, text=title,
                 font=("Bahnshcrift", 12),
                 bg="white").pack(pady=15)

        label = tk.Label(card, text=value,
                 font=("Bahnshcrift", 22, "bold"),
                 fg="#2563eb",
                 bg="white")
        label.pack()

        if title == "Upcoming Bookings":
            self.booking_label = label

    def load_user_bookings(self):
        self.tree.delete(*self.tree.get_children())

        user = self.controller.current_user
        count = 0

        try:
            with open("bookings.csv", "r") as file:
                reader = csv.reader(file)
                next(reader)

                for row in reader:
                    if row[0] == user:
                        self.tree.insert("", tk.END,values = (row[1], row[2], row[3], row[4]))
                        count += 1

        except:
            pass

        self.booking_label.config(text=str(count))

    def delete_booking(self):
        selected = self.tree.selection()

        if not selected:
            return

        item = self.tree.item(selected[0])["values"]
        user = self.controller.current_user

        rows = []

        with open("bookings.csv", "r") as file:
            reader = csv.reader(file)
            header = next(reader)

            for row in reader:
                if row[0] == user and row[1:] == list(map(str, item)):
                    continue
                rows.append(row)

        with open("bookings.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(rows)

        self.load_user_bookings()
# -------------------------------
# BOOKING PAGE
# -------------------------------
class BookingPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#eef2f7")

        tk.Label(self,
                 text="Book a Resource",
                 font=("Bahnshrift", 20, "bold"),
                 bg="#eef2f7").pack(pady=20)

        form = tk.Frame(self, bg="white", bd=1, relief="solid")
        form.pack(padx=30, pady=10, fill="x")

        self.make_label(form, "Resource Type")
        self.resource = ttk.Combobox(form,
                                     values=RESOURCE_TYPES)
        self.resource.pack(pady=5)

        self.make_label(form, "Date (DD/MM/YYYY)")
        self.date = ttk.Entry(form)
        self.date.pack(pady=5)

        self.make_label(form, "Time Slot")
        self.time = ttk.Combobox(form,
                                 values=["09:00",
                                         "10:00",
                                         "11:00",
                                         "12:00",
                                         "13:00",
                                         "14:00",
                                         "15:00",
                                         "16:00",
                                         "17:00"])
        self.time.pack(pady=5)

        self.make_label(form, "Attendees")
        self.people = ttk.Entry(form)
        self.people.pack(pady=5)

        ttk.Button(form,
                   text="Confirm Booking",
                   command=self.book).pack(pady=20)

    def make_label(self, parent, text):
        tk.Label(parent, text=text,
                 bg="white").pack(pady=(10, 0))

    def book(self):
        import os
        from datetime import datetime, time


        if self.resource.get() == "":
            messagebox.showerror("Error", "Select a resource.")
            return
        user = self.master.master.controller.current_user
        date = self.date.get()
        time_slot = self.time.get()
        room = self.resource.get()
        attendees = self.people.get().strip()

        # == sanity checks ==========================================
        # Reject erronious form inputs and checks for duplicate bookings

        # -- check date ---------------------------------------------
        try:
            submitted_date = datetime.strptime(date, "%d/%m/%Y")
        except ValueError:
            messagebox.showerror("Error", "Invalid date format. Use DD/MM/YYYY.")
            return None
        if submitted_date < datetime.now():
            messagebox.showerror("Error", "Cannot book a past date.")
            return None


        # -- check time ---------------------------------------------
        try:
            datetime.strptime(time_slot, "%H:00")
        except ValueError:
            messagebox.showerror("Error", "Invalid time format. Use HH:00.")
            return None
        start, end = VALID_TIME_RANGE
        if not (start <= int(time_slot[:2]) <= end):
            messagebox.showerror("Error", f"Time must be between {start}:00 and {end}:00.")
            return None

        # -- check resources ----------------------------------------
        if room not in RESOURCE_TYPES:
            messagebox.showerror("Error", "Invalid resource.")
            return None

        # -- check capacity ----------------------------------------
        try:
            attendees = int(attendees)
        except ValueError:
            messagebox.showerror("Error", "Invalid number of attendees.")
            return None
        if RESOURCE_CAPACITY[room] < attendees:
            messagebox.showerror("Error",
                f"Room capacity exceeded. Maximum {RESOURCE_CAPACITY[room]} attendees.")
            return None


        # -- Initialize booking DB if non existant -----------------
        if not os.path.isfile("bookings.csv"):
            with open("bookings.csv", "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "user_id",
                    "date",
                    "time",
                    "room_type",
                    "attendees"
                ])

        # -- check for double bookings
        with open("bookings.csv", "r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == user and row[1] == date and row[2] == time_slot and row[3] == room:
                    messagebox.showerror("Error", "Double booking detected.")
                    return None

        # -- add booking to DB -------------------------------------
        with open("bookings.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                user,
                date,
                time_slot,
                room,
                attendees
            ])

        messagebox.showinfo("Success",
                            "Booking Confirmed!")

class ManageBookingsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg = "#eef2f7")

        tk.Label(
            self,
            text="Manage Bookings",
            font=("Bahnschrift", 20, "bold"),
            bg="#eef2f7"
        ).pack(pady=20)

        top = tk.Frame(self, bg="#eef2f7")
        top.pack()

        self.search_box = ttk.Entry(top, width=30)
        self.search_box.pack(side="left", padx=5)

        ttk.Button(
            top,
            text="Search User",
            command=self.search_bookings
        ).pack(side="left",padx=5)

        ttk.Button(
            top,
            text="Refresh",
            command=self.load_bookings
        ).pack(side="left",padx=5)

        self.tree = ttk.Treeview(
            self,
            columns=("user", "date", "time", "room", "attendees"),
            show="headings",
            height=18
        )

        self.tree.heading("user", text="User ID")
        self.tree.heading("date", text="Date")
        self.tree.heading("time", text="Time")
        self.tree.heading("room", text="Room")
        self.tree.heading("attendees", text="Attendees")

        self.tree.pack(fill="both", expand=True, padx=20, pady=20)

        ttk.Button(
            self,
            text="Delete Selected",
            command=self.delete_booking
        ).pack(pady=10)

    def load_bookings(self):
        import csv
        self.tree.delete(*self.tree.get_children())

        try:
            with open("bookings.csv", "r") as file:
                reader = csv.reader(file)
                next(reader)

                for row in reader:
                    self.tree.insert("", tk.END, values=row)

        except:
            pass

    def search_bookings(self):
        query = self.search_box.get().lower()

        self.tree.delete(*self.tree.get_children())

        try:
            with open("bookings.csv", "r") as file:
                reader = csv.reader(file)
                next(reader)

                for row in reader:
                    if query in row[0].lower():
                        self.tree.insert("", tk.END, values=row)

        except:
            pass

    def delete_booking(self):
        selected = self.tree.selection()

        if not selected:
            return None

        # -- check user credentials ---------------------------------
        user = self.master.master.controller.current_user

        with open("users.csv", "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                if row[0] == user:
                    if row[2] != "admin":
                        messagebox.showerror("Error", "You do not have permission to delete bookings.")
                        return None

        item = self.tree.item(selected[0])["values"]

        rows = []

        with open("bookings.csv", "r") as file:
            reader = csv.reader(file)
            header = next(reader)

            for row in reader:
                if row != list(map(str, item)):
                    rows.append(row)

        with open("bookings.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(rows)

        messagebox.showinfo("Success", "Booking deleted successfully.")

        self.load_bookings()


# -------------------------------
# SEARCH PAGE
# -------------------------------
class SearchPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#eef2f7")

        tk.Label(self,
                 text="Search Resources",
                 font=("Bahnshrift", 20, "bold"),
                 bg="#eef2f7").pack(pady=20)

        top = tk.Frame(self, bg="#eef2f7")
        top.pack()

        self.search_box = ttk.Entry(top, width=40)
        self.search_box.pack(side="left", padx=5)

        ttk.Button(top,
                   text="Search",
                   command=self.search).pack(side="left")

        self.results = tk.Listbox(self, width=80, height=20)
        self.results.pack(pady=20)

    def search(self):
        query = self.search_box.get()

        self.results.delete(0, tk.END)

        sample = [
            "Room A101 - Capacity 20",
            "Computer Lab B204 - Capacity 30",
            "Meeting Room C301 - Capacity 10"
        ]

        for item in sample:
            if query.lower() in item.lower():
                self.results.insert(tk.END, item)


# # -------------------------------
# # TIMETABLE PAGE
# # -------------------------------
# class TimetablePage(tk.Frame):
#     def __init__(self, parent):
#         super().__init__(parent, bg="#eef2f7")

#         tk.Label(self,
#                  text="Weekly Timetable",
#                  font=("Bahnshrift", 20, "bold"),
#                  bg="#eef2f7").pack(pady=20)

#         grid = tk.Frame(self, bg="white")
#         grid.pack(pady=10)

#         days = ["Time", "Mon", "Tue", "Wed", "Thu", "Fri"]

#         for col, day in enumerate(days):
#             tk.Label(grid,
#                      text=day,
#                      width=15,
#                      bg="#2563eb",
#                      fg="white").grid(row=0, column=col)

#         times = ["09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00"]

#         for row, time in enumerate(times, start=1):
#             tk.Label(grid,
#                      text=time,
#                      width=15,
#                      bg="#f3f4f6").grid(row=row, column=0)

#             for col in range(1, 6):
#                 cell = tk.Label(grid,
#                                 text="Available",
#                                 width=15,
#                                 height=2,
#                                 bg="#bbf7d0")
#                 cell.grid(row=row, column=col, padx=1, pady=1)


# -------------------------------
# RUN APP
# -------------------------------
if __name__ == "__main__":
    app = UniSchedulerApp()
    app.mainloop()
