
import tkinter as tk
import random
import Fuel
import Weather
import Time
import Speed

window = tk.Tk()

window.title("Car Welcome Screen")
window.geometry("1920x1080")
window.configure(bg="#101820")

gasper = random.randint(0, 100)

welcome_label = tk.Label(
    window,
    text="WELCOME",
    font=("Arial", 100, "bold"),
    fg="white",
    bg="#101820"
)

welcome_label.pack(pady=30)

driver_label = tk.Label(
    window,
    text="Your journey starts here!",
    font=("Arial", 50),
    fg="#40C4FF",
    bg="#101820"
)

driver_label.pack(pady=20)

start_button = tk.Button(
    window,
    text="START YOUR JOURNEY",
    font=("Arial", 64, "bold"),
    bg="#1687C9",
    fg="white",
    command=lambda: open_dashboard()
)

start_button.pack(pady=120)


def open_dashboard():
    dashboard = tk.Toplevel(window)

    dashboard.title("Dashboard")
    dashboard.geometry("1920x1080")
    dashboard.configure(bg="#101820")

    window.withdraw()

    dashboard.protocol("WM_DELETE_WINDOW", window.destroy)
    Time.show_time(dashboard)
    title = tk.Label(
        dashboard,
        text="WELCOME TO YOUR DASHBOARD",
        font=("Arial", 80, "bold"),
        fg="white",
        bg="#101820"
    )

    title.pack(pady=60)
    
    # FUEL
    update_fuel = Fuel.show_fuel(dashboard, gasper)
    # SPEED
    Speed.show_speed(dashboard, gasper, update_fuel)
    # WEATHER
    Weather.show_weather(dashboard)

window.mainloop()