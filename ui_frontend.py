# frontend.py
# GUI layout and navigation + extra features

import tkinter as tk
from tkinter import ttk
from backend import (
    get_current_time,
    get_current_date,
    get_current_day,
    get_battery_status,
    get_motivational_quote,
    get_fun_fact,
    get_weather_data,
    start_stopwatch,
    stop_stopwatch,
    reset_stopwatch,
    update_countdown,
    set_alarm,
)

class DigitalClockGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Digital Clock App")

        # State variables
        self.dark_mode = False
        self.is_24_hour = True
        self.stopwatch_running = False
        self.countdown_seconds = 0

        # Frames
        self.clock_frame = tk.Frame(self.root)
        self.alarm_frame = tk.Frame(self.root)
        self.stopwatch_frame = tk.Frame(self.root)
        self.countdown_frame = tk.Frame(self.root)
        self.weather_frame = tk.Frame(self.root)

        # Navigation buttons
        button_frame = tk.Frame(self.root, pady=10)
        button_frame.pack()

        tk.Button(button_frame, text="Clock", command=self.show_clock).pack(side="left", padx=5)
        tk.Button(button_frame, text="Alarm", command=self.show_alarm).pack(side="left", padx=5)
        tk.Button(button_frame, text="Stopwatch", command=self.show_stopwatch).pack(side="left", padx=5)
        tk.Button(button_frame, text="Timer", command=self.show_countdown).pack(side="left", padx=5)
        tk.Button(button_frame, text="Weather", command=self.show_weather).pack(side="left", padx=5)

        # Toggle buttons
        self.format_button = tk.Button(button_frame, text="Switch to 12Hr Format", command=self.toggle_time_format)
        self.format_button.pack(side="left", padx=5)
        self.theme_button = tk.Button(button_frame, text="Enable Dark Mode", command=self.toggle_mode)
        self.theme_button.pack(side="left", padx=5)

        self.create_clock_ui()
        self.create_alarm_ui()
        self.create_stopwatch_ui()
        self.create_countdown_ui()
        self.create_weather_ui()

        self.show_clock()  # default
        self.update_clock_labels()
        self.apply_theme()

        self.root.mainloop()

    
    # UI Creation
    

    def create_clock_ui(self):
        self.time_label = tk.Label(self.clock_frame, font=("Helvetica", 48))
        self.date_label = tk.Label(self.clock_frame, font=("Helvetica", 16))
        self.day_label = tk.Label(self.clock_frame, font=("Helvetica", 16))
        self.quote_label = tk.Label(self.clock_frame, font=("Helvetica", 12), wraplength=400)
        self.fact_label = tk.Label(self.clock_frame, font=("Helvetica", 12), wraplength=400)
        self.battery_label = tk.Label(self.clock_frame, font=("Helvetica", 12))

        self.time_label.pack()
        self.date_label.pack()
        self.day_label.pack()
        self.quote_label.pack(pady=5)
        self.fact_label.pack(pady=5)
        self.battery_label.pack(pady=5)

    def create_alarm_ui(self):
        tk.Label(self.alarm_frame, text="Set Alarm (HH:MM)").pack()
        self.alarm_entry = tk.Entry(self.alarm_frame)
        self.alarm_entry.pack()
        tk.Button(self.alarm_frame, text="Set Alarm", command=lambda: set_alarm(self.alarm_entry.get())).pack(pady=5)

    def create_stopwatch_ui(self):
        self.stopwatch_label = tk.Label(self.stopwatch_frame, font=("Helvetica", 36), text="00:00:00")
        self.stopwatch_label.pack(pady=10)
        tk.Button(self.stopwatch_frame, text="Start", command=lambda: start_stopwatch(self)).pack(side="left", padx=5)
        tk.Button(self.stopwatch_frame, text="Stop", command=lambda: stop_stopwatch(self)).pack(side="left", padx=5)
        tk.Button(self.stopwatch_frame, text="Reset", command=lambda: reset_stopwatch(self)).pack(side="left", padx=5)

    def create_countdown_ui(self):
        tk.Label(self.countdown_frame, text="Enter seconds:").pack()
        self.countdown_entry = tk.Entry(self.countdown_frame)
        self.countdown_entry.pack()
        self.countdown_label = tk.Label(self.countdown_frame, font=("Helvetica", 36), text="00:00:00")
        self.countdown_label.pack(pady=10)
        tk.Button(self.countdown_frame, text="Start Timer",
                  command=lambda: update_countdown(self)).pack()

    def create_weather_ui(self):
        self.weather_label = tk.Label(self.weather_frame, font=("Helvetica", 16))
        self.weather_label.pack(pady=20)
        tk.Button(self.weather_frame, text="Refresh Weather", command=self.update_weather).pack(pady=5)

    
    # Navigation
    

    def hide_frames(self):
        for frame in (self.clock_frame, self.alarm_frame, self.stopwatch_frame, self.countdown_frame, self.weather_frame):
            frame.pack_forget()

    def show_clock(self):
        self.hide_frames()
        self.clock_frame.pack()

    def show_alarm(self):
        self.hide_frames()
        self.alarm_frame.pack()

    def show_stopwatch(self):
        self.hide_frames()
        self.stopwatch_frame.pack()

    def show_countdown(self):
        self.hide_frames()
        self.countdown_frame.pack()

    def show_weather(self):
        self.hide_frames()
        self.weather_frame.pack()
        self.update_weather()

    
    # Updaters
    

    def update_clock_labels(self):
        self.time_label.config(text=get_current_time(self.is_24_hour))
        self.date_label.config(text=get_current_date())
        self.day_label.config(text=get_current_day())
        self.quote_label.config(text=f"Quote: {get_motivational_quote()}")
        self.fact_label.config(text=f"Fun Fact: {get_fun_fact()}")
        self.battery_label.config(text=f"Battery: {get_battery_status()}")
        self.time_label.after(1000, self.update_clock_labels)

    def update_weather(self):
        weather_text = get_weather_data()
        self.weather_label.config(text=weather_text)

    
    # Theme / Format
    

    def toggle_time_format(self):
        self.is_24_hour = not self.is_24_hour
        self.format_button.config(
            text="Switch to 12Hr Format" if self.is_24_hour else "Switch to 24Hr Format"
        )

    def toggle_mode(self):
        self.dark_mode = not self.dark_mode
        self.theme_button.config(
            text="Disable Dark Mode" if self.dark_mode else "Enable Dark Mode"
        )
        self.apply_theme()

    def apply_theme(self):
        bg = "#1c1c1c" if self.dark_mode else "#ffffff"
        fg = "#ffffff" if self.dark_mode else "#000000"

        self.root.configure(bg=bg)
        for frame in (self.clock_frame, self.alarm_frame, self.stopwatch_frame,
                      self.countdown_frame, self.weather_frame):
            frame.configure(bg=bg)
            for widget in frame.winfo_children():
                try:
                    widget.configure(bg=bg, fg=fg)
                except:
                    pass

        self.theme_button.configure(bg=bg, fg=fg, activebackground=bg)
        self.format_button.configure(bg=bg, fg=fg, activebackground=bg)