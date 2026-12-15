
import tkinter as tk

def show_speed(new_window, gasper, update_fuel):

    speed = 0
    max_speed = 1200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000030

    w_held = False
    s_held = False
    r_held = False

    # Speed display
    speed_label = tk.Label(
        new_window,
        text="Speed: 0 MPH",
        font=("Arial", 45, "bold"),
        fg="#40C4FF",
        bg="#101820"
    )
    speed_label.pack(pady=20)

    instruction = tk.Label(
        new_window,
        text="W = Accelerate | S = Brake | R = Refill",
        font=("Arial", 20),
        fg="white",
        bg="#101820"
    )
    instruction.pack(pady=10)

    fuel_status = tk.Label(
        new_window,
        text="",
        font=("Arial", 20, "bold"),
        fg="#40C4FF",
        bg="#101820"
    )
    fuel_status.pack(pady=10)

    def key_down(event):
        nonlocal w_held, s_held, r_held

        key = event.keysym.lower()

        if key == "w":
            w_held = True
        elif key == "s":
            s_held = True
        elif key == "r":
            r_held = True

    def key_up(event):
        nonlocal w_held, s_held, r_held

        key = event.keysym.lower()

        if key == "w":
            w_held = False
        elif key == "s":
            s_held = False
        elif key == "r":
            r_held = False

    new_window.bind("<KeyPress>", key_down)
    new_window.bind("<KeyRelease>", key_up)

    def update():

        nonlocal speed, gasper

        # Accelerate
        if w_held and gasper > 0:
            speed = min(speed + 1, max_speed)

        # Brake
        if s_held:
            speed = max(speed - 2, 0)
        if gasper == 0:
            speed = max(speed - .5, 0)

        # Use fuel based on speed
        if speed > 0:
            gasper -= (speed / 200)
            gasper = max(gasper, 0)

        # Refill only when stopped
        if r_held and speed == 0 and gasper < 100:
            gasper = min(gasper + 2, 100)

        # Update displays
        speed_label.config(
            text="Speed: " + str(int(speed)) + " MPH"
        )

        update_fuel(gasper)

        if r_held and speed == 0:
            fuel_status.config(
                text="REFILLING..."
            )
        elif r_held and speed > 0:
            fuel_status.config(
                text="STOP TO REFILL!",
                fg="red"
            )
        elif gasper <= 0:
            fuel_status.config(
                text="OUT OF GAS!",
                fg="red"
            )
#        elif gasper < 21:
#            gasper = 35
        else:
            fuel_status.config(
                text=""
            )

        new_window.after(100, update)

    update()
