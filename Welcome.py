import tkinter as tk

# Create the main window
window = tk.Tk()

window.title("Car Welcome Screen")
window.geometry("1920x1080")
window.configure(bg="#101820")
import random
gasper = random.randint(0, 100)
# Function to open the new window

#                                       put gasoline here

# Welcome message
welcome_label = tk.Label(
    window,
    text="WELCOME",
    font=("Arial", 100, "bold"),
    fg="white",
    bg="#101820"
)

welcome_label.pack(pady=30)


# Driver message
driver_label = tk.Label(
    window,
    text="Your journey starts here!",
    font=("Arial", 50),
    fg="#40C4FF",
    bg="#101820"
)

driver_label.pack(pady=20)


# Start button
start_button = tk.Button(
    window,
    text="START YOUR JOURNEY",
    font=("Arial", 64, "bold"),
    bg="#1687C9",
    fg="white",
    padx=0,
    pady=0,
    #                                       command = open_new_window
)

start_button.pack(pady=120)


# Keep the window running
window.mainloop()