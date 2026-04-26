import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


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

        for F in (LoginPage, MainPage):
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
            text="Use any username/password for prototype",
            fg="gray",
            bg="white"
        ).pack()

    def do_login(self):
        user = self.user_entry.get().strip()

        if user == "":
            messagebox.showerror("Error", "Please enter username.")
            return

        self.controller.login(user)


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
        """
        self.make_sidebar_button("Dashboard", self.show_dashboard)
        self.make_sidebar_button("Booking", self.show_booking)
        self.make_sidebar_button("Search", self.show_search)
        self.make_sidebar_button("Timetable", self.show_timetable)
        self.make_sidebar_button("Logout", self.logout)

        self.dashboard = tk.Frame(self.content, bg="#eef2f7")
        self.booking = tk.Frame(self.content, bg="#eef2f7")
        self.search = tk.Frame(self.content, bg="#eef2f7")
        self.timetable = tk.Frame(self.content, bg="#eef2f7")
        """
#-------------------------------- Work in progess----------------------------
    def make_sidebar_button(self, text, command):
     

    def update_welcome(self, username):
        

    def show_dashboard(self):
        

    def show_booking(self):
        

    def show_search(self):
       

    def show_timetable(self):
        

    def logout(self):
       

"""
# -------------------------------
# RUN APP
# -------------------------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("UniScheduler")
        self.geometry("600x500")

        # Center window on screen
        self.eval('tk::PlaceWindow . center')

        style = ttk.Style()
        style.configure("Title.TLabel", font=("Arial", 22, "bold"))
        style.configure("Sub.TLabel", font=("Arial", 11))

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)

        # Allow frame to expand fully
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}

        frame = LoginPage(container, self)
        self.frames[LoginPage] = frame
        frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(LoginPage)

    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()

    def login(self, user):
        messagebox.showinfo("Login", f"Welcome {user}")


if __name__ == "__main__":
    app = App()
    app.mainloop()
"""

# -------------------------------
# RUN APP
# -------------------------------
if __name__ == "__main__":
    app = UniSchedulerApp()
    app.mainloop()
