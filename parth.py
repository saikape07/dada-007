import tkinter as tk
from tkinter import ttk
import re

# Function to check password strength
def check_strength(event=None):
    password = entry.get()
    strength = 0

    # Rules for password strength
    if len(password) >= 6:
        strength += 1
    if len(password) >= 10:
        strength += 1
    if re.search("[a-z]", password):
        strength += 1
    if re.search("[A-Z]", password):
        strength += 1
    if re.search("[0-9]", password):
        strength += 1
    if re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1

    # Update progress bar & label
    progress["value"] = (strength / 6) * 100

    if strength <= 2:
        result_label.config(text="Weak 🔴", fg="red")
    elif strength <= 4:
        result_label.config(text="Medium 🟡", fg="orange")
    else:
        result_label.config(text="Strong 🟢", fg="green")

# ---- GUI Setup ----
root = tk.Tk()
root.title("Password Strength Visualizer")
root.geometry("400x200")
root.resizable(False, False)

# Label
tk.Label(root, text="Enter your password:", font=("Arial", 12)).pack(pady=10)

# Password Entry
entry = tk.Entry(root, show="*", width=30, font=("Arial", 12))
entry.pack(pady=5)
entry.bind("<KeyRelease>", check_strength)  # Live check on typing

# Progress Bar
progress = ttk.Progressbar(root, length=250, mode="determinate")
progress.pack(pady=10)

# Result Label
result_label = tk.Label(root, text="Type a password...", font=("Arial", 12))
result_label.pack(pady=10)

# Run App
root.mainloop()
