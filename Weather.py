gas = tk.Label(
    new_window,
    text="The weather is",
    font=("Arial", 40, "bold"),
    fg="white",
    bg="#101820"
)
#raning cloudy thundering sunny snowing night
weather_choose = random.randint(1, 6)
if weather_choose == 1:
    current_weather = "raining"
if weather_choose == 2:
    current_weather = "cloudy"
if weather_choose == 3:
    current_weather = "thundering"
if weather_choose == 4:
    current_weather = "sunny"
if weather_choose == 5:
    current_weather = "snowing"
if weather_choose == 6:
    current_weather = "night"

gas = tk.Label(
    new_window,
    text= current_weather,
    font=("Arial", 40, "bold"),
    fg="white",
    bg="#101820"
)