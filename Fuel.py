
import tkinter as tk

def show_fuel(new_window, gasper):

    gas = tk.Label(
        new_window,
        text="Gas = " + str(gasper) + "%",
        font=("Arial", 30, "bold"),
        fg="white",
        bg="#101820"
    )

    gas.pack(pady=10)

    if gasper < 21:

        gaslow = tk.Label(
            new_window,
            text="Gas needs refilled",
            font=("Arial", 30, "bold"),
            fg="white",
            bg="#101820"
        )

        gaslow.pack(pady=10)
