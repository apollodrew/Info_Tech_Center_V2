def open_new_window():
    new_window = tk.Toplevel(window)
    new_window.title("Dashboard")
    new_window.geometry("1920x1080")
    new_window.configure(bg="#101820")

    # Hide the old window
    window.withdraw()

    # Close the old window when the new one closes
    new_window.protocol("WM_DELETE_WINDOW", window.destroy)

    # Add content to the new window
    new_label = tk.Label(
        new_window,
        text="WELCOME TO YOUR DASHBOARD",
        font=("Arial", 80, "bold"),
        fg="white",
        bg="#101820"
    )
    #                                       put weather here
    new_label.pack(pady=100)

    gas = tk.Label(
        new_window,
        text="Gas = "+ str(gasper) +"%",
        font=("Arial", 20, "bold"),
        fg="white",
        bg="#101820"
    )

    gas.pack(pady = 10)

    if gasper < 21:
        gaslow = tk.Label(
            new_window,
            text="gas needs refilled",
            font=("Arial", 30, "bold"),
            fg="white",
            bg="#101820"
    )  
        gaslow.pack(pady = 10)