import tkinter as tk

root = tk.Tk()

def on_key(event):
    if event.keysym == "w":
        print("Moving forward")

    elif event.keysym == "a":
        print("Moving left")

    elif event.keysym == "s":
        print("Moving backward")

    elif event.keysym == "d":
        print("Moving right")

    elif event.keysym == "space":
        print("Jump!")

root.bind("<KeyPress>", on_key)

root.mainloop()