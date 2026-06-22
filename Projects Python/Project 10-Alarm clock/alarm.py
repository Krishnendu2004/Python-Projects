import datetime
from playsound import playsound
import tkinter as tk
from PIL import Image, ImageTk
import threading

alarmHour = int(input("Enter Hour: "))
alarmMin = int(input("Enter Minutes: "))
alarmAm = input("AM/PM: ").upper()

if alarmAm == "PM" and alarmHour != 12:
    alarmHour += 12

while True:
    now = datetime.datetime.now()

    if alarmHour == now.hour and alarmMin == now.minute:
        print("Wake Up!")

        # Create window
        root = tk.Tk()
        root.title("ALARM")
        root.geometry("500x500")

        # Load image
        img = Image.open(
    r"C:\Users\Babu Menon\Desktop\Programming Languages\Python\Projects Python\Project 10-Alarm clock\clock.jpg"
)
        img = img.resize((400, 400))
        photo = ImageTk.PhotoImage(img)

        label = tk.Label(root, image=photo)
        label.pack(pady=10)

        text = tk.Label(
            root,
            text="⏰ WAKE UP! ⏰",
            font=("Arial", 24, "bold")
        )
        text.pack()

        # Play sound in separate thread
        threading.Thread(
            target=lambda: playsound(
                r"C:\Users\Babu Menon\Desktop\Programming Languages\Python\Projects Python\Project 10-Alarm clock\alarm.mp3"
            )
        ).start()

        root.mainloop()
        break