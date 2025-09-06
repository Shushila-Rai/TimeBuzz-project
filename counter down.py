import tkinter as tk
from tkinter import messagebox
import time
import threading
import pygame

class CountdownTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("Countdown Timer")
        self.root.configure(bg="black")

        # Timer variables
        self.running = False
        self.paused = False
        self.time_left = 0

        # Display
        self.label = tk.Label(root, text="00:00:00", font=("Arial", 40), fg="red", bg="black")
        self.label.pack(pady=20)

        # Buttons in one row
        btn_frame = tk.Frame(root, bg="black")
        btn_frame.pack(pady=10)

        self.start_btn = tk.Button(btn_frame, text="▶ Start", font=("Arial", 12), command=self.set_time)
        self.start_btn.grid(row=0, column=0, padx=5)

        self.stop_btn = tk.Button(btn_frame, text="⏹ Stop Alarm", font=("Arial", 12), command=self.stop_alarm)
        self.stop_btn.grid(row=0, column=1, padx=5)

        self.pause_btn = tk.Button(btn_frame, text="⏸ Pause", font=("Arial", 12), command=self.pause_timer)
        self.pause_btn.grid(row=0, column=2, padx=5)

        self.reset_btn = tk.Button(btn_frame, text="🔄 Reset", font=("Arial", 12), command=self.reset_timer)
        self.reset_btn.grid(row=0, column=3, padx=5)


    def set_time(self):
        input_win = tk.Toplevel(self.root)
        input_win.title("Set Time")
        input_win.geometry("400x250")
        input_win.configure(bg="black")

        tk.Label(input_win, text="Enter Hours:", font=("Arial", 14), fg="white", bg="black").pack(pady=5)
        hours_entry = tk.Entry(input_win, font=("Arial", 16), width=10, justify="center")
        hours_entry.pack()

        tk.Label(input_win, text="Enter Minutes:", font=("Arial", 14), fg="white", bg="black").pack(pady=5)
        mins_entry = tk.Entry(input_win, font=("Arial", 16), width=10, justify="center")
        mins_entry.pack()

        tk.Label(input_win, text="Enter Seconds:", font=("Arial", 14), fg="white", bg="black").pack(pady=5)
        secs_entry = tk.Entry(input_win, font=("Arial", 16), width=10, justify="center")
        secs_entry.pack()

        def submit():
            try:
                hrs = int(hours_entry.get() or 0)
                mins = int(mins_entry.get() or 0)
                secs = int(secs_entry.get() or 0)

                # Validation
                if hrs > 24 or mins > 59 or secs > 59:
                    messagebox.showerror("Invalid", "Please enter valid time! (Max 24 hrs, 59 mins, 59 secs)")
                    return

                self.time_left = hrs * 3600 + mins * 60 + secs
                if self.time_left == 0:
                    messagebox.showerror("Invalid", "Time must be greater than 0!")
                    return

                input_win.destroy()
                self.start_timer()
            except ValueError:
                messagebox.showerror("Invalid", "Please enter only numbers!")

        tk.Button(input_win, text="OK", font=("Arial", 14), bg="green", fg="white", command=submit).pack(pady=15)

    # --- Timer Logic ---
    def start_timer(self):
        if not self.running:
            self.running = True
            self.paused = False
            threading.Thread(target=self.update_timer, daemon=True).start()

    def update_timer(self):
        while self.time_left > 0 and self.running:
            if not self.paused:
                mins, secs = divmod(self.time_left, 60)
                hrs, mins = divmod(mins, 60)
                self.label.config(text=f"{hrs:02}:{mins:02}:{secs:02}")
                time.sleep(1)
                self.time_left -= 1

        if self.time_left == 0 and self.running:
            self.label.config(text="00:00:00")
            self.play_alarm()

    def play_alarm(self):
        pygame.mixer.init()
        pygame.mixer.music.load("alarm.mp3")
        pygame.mixer.music.play(-1)

    def stop_alarm(self):
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()

    def pause_timer(self):
        if self.running:
            self.paused = not self.paused

    def reset_timer(self):
        self.running = False
        self.paused = False
        self.time_left = 0
        self.label.config(text="00:00:00")
        self.stop_alarm()


# Run App
root = tk.Tk()
app = CountdownTimer(root)
root.mainloop()
