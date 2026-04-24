import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("UniScheduler Login")
root.geometry("600x400")
root.configure(bg="#f4f6f8")

# Title
title = tk.Label(root, text="UniScheduler", font=("Arial", 24, "bold"), bg="#f4f6f8")
title.pack(pady=20)

subtitle = tk.Label(root, text="University Room Booking System", font=("Arial", 12), bg="#f4f6f8")
subtitle.pack()

# Login Frame
frame = tk.Frame(root, bg="white", padx=30, pady=30)
frame.pack(pady=30)

tk.Label(frame, text="Username", bg="white").grid(row=0, column=0, sticky="w")
username = ttk.Entry(frame, width=30)
username.grid(row=1, column=0, pady=5)

tk.Label(frame, text="Password", bg="white").grid(row=2, column=0, sticky="w")
password = ttk.Entry(frame, width=30, show="*")
password.grid(row=3, column=0, pady=5)

login_btn = ttk.Button(frame, text="Login")
login_btn.grid(row=4, column=0, pady=15)

root.mainloop()