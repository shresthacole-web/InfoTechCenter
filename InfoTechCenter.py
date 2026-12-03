

import tkinter as tk
from datetime import datetime

# Create the main window
root = tk.Tk()
root.title("Car Welcome Screen")

# Full screen
root.attributes("-fullscreen", True)

# Background color
root.configure(bg="#101820")

# Welcome title
welcome = tk.Label(
    root,
    text="WELCOME ABOARD",
    font=("Arial", 42, "bold"),
    fg="white",
    bg="#101820"
)
welcome.pack(pady=70)

# Passenger message
passenger = tk.Label(
    root,
    text="We're glad you're here!",
    font=("Arial", 24),
    fg="#00CFFF",
    bg="#101820"
)
passenger.pack(pady=20)

# Display current time
def update_time():
    current_time = datetime.now().strftime("%I:%M %p")
    clock.config(text=current_time)
    root.after(1000, update_time)

clock = tk.Label(
    root,
    text="",
    font=("Arial", 32),
    fg="white",
    bg="#101820"
)
clock.pack(pady=30)

update_time()

# Start button
def start():
    welcome.config(text="ENJOY YOUR RIDE!")
    passenger.config(text="Sit back and enjoy the journey.")

start_button = tk.Button(
    root,
    text="START",
    font=("Arial", 20, "bold"),
    bg="#00CFFF",
    fg="#101820",
    command=start,
    padx=40,
    pady=15
)
start_button.pack(pady=40)

# Exit fullscreen with Escape
root.bind("<Escape>", lambda event: root.destroy())

root.mainloop()
