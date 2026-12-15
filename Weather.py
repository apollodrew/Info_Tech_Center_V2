
import tkinter as tk
import random

def show_weather(new_window):

    weather_title = tk.Label(
        new_window,
        text="The weather is",
        font=("Arial", 40, "bold"),
        fg="white",
        bg="#101820"
    )

    weather_title.pack(pady=20)

    weather_choose = random.randint(1, 6)

    if weather_choose == 1:
        current_weather = "Raining"

    elif weather_choose == 2:
        current_weather = "Cloudy"

    elif weather_choose == 3:
        current_weather = "Thundering"

    elif weather_choose == 4:
        current_weather = "Sunny"

    elif weather_choose == 5:
        current_weather = "Snowing"

    elif weather_choose == 6:
        current_weather = "Night"

    weather = tk.Label(
        new_window,
        text=current_weather,
        font=("Arial", 40, "bold"),
        fg="white",
        bg="#101820"
    )

    weather.pack(pady=10)
