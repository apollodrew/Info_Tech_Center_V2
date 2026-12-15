
import tkinter as tk

def show_fuel(new_window, gasper):

    gas = tk.Label(
        new_window,
        text="Gas = " + str(int(gasper)) + "%",
        font=("Arial", 30, "bold"),
        fg="white",
        bg="#101820"
    )

    gas.pack(pady=10)

    gaslow = tk.Label(
        new_window,
        text="",
        font=("Arial", 25, "bold"),
        fg="red",
        bg="#101820"
    )

    gaslow.pack(pady=5)

    def update_fuel(new_gas):
        gas.config(
            text="Gas = " + str(int(new_gas)) + "%"
        )

        if new_gas < 21:
            gaslow.config(text="Gas needs refilled!")
        else:
            gaslow.config(text="")

    return update_fuel
