
import tkinter as tk
from datetime import datetime

def show_time(new_window):

    def update_clock():
        now = datetime.now().strftime("%I:%M")
        clock.config(text=now)
        new_window.after(1, update_clock)

    clock = tk.Label(
        new_window,
        text="",
        font=("Arial", 60, "bold"),
        fg="white",
        bg="#101820"
    )

    clock.pack(pady=25)

    # Start the clock
    update_clock()
