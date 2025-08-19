# backend.py
# Logic for clock, alarm, stopwatch, countdown and extra features

import time
import psutil
import random
import threading
import requests
from datetime import datetime
import tkinter.messagebox as msg

# - CLOCK -

def get_current_time(is_24_hour=True):
    now = datetime.now()
    return now.strftime("%H:%M:%S") if is_24_hour else now.strftime("%I:%M:%S %p")

def get_current_date():
    return datetime.now().strftime("%d %B %Y")

def get_current_day():
    return datetime.now().strftime("%A")

# - BATTERY -

def get_battery_status():
    battery = psutil.sensors_battery()
    return f"{battery.percent}%"

# - QUOTE-

def get_motivational_quote():
    quotes = [
        "Believe you can and you're halfway there.",
        "Push yourself, because nobody else is going to do it for you.",
        "Success doesn’t just find you. You have to go out and get it.",
        "Dream it. Wish it. Do it."
    ]
    return random.choice(quotes)

# - FUN FACT -

def get_fun_fact():
    facts = [
        "Honey never spoils.",
        "Bananas are berries, but strawberries aren’t.",
        "Octopuses have three hearts!",
        "Cats have fewer toes on their back paws."
    ]
    return random.choice(facts)

# - WEATHER -

CITY = "Pune"
API_KEY = "PUT_YOUR_API_KEY_HERE"  # <--- replace with your OpenWeatherMap API key
URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

def get_weather_data():
    try:
        response = requests.get(URL)
        data = response.json()
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        return f"Weather in {CITY}: {temp}°C, {desc}"
    except Exception:
        return "Error retrieving weather..."

# - ALARM -

def set_alarm(alarm_time):
    threading.Thread(target=alarm_thread, args=(alarm_time,), daemon=True).start()

def alarm_thread(alarm_time):
    while True:
        current_time = datetime.now().strftime("%H:%M")
        if current_time == alarm_time:
            msg.showinfo("Alarm", "Alarm Time Reached!")
            break
        time.sleep(1)

# - STOPWATCH -

def start_stopwatch(gui):
    if not gui.stopwatch_running:
        gui.stopwatch_running = True
        threading.Thread(target=run_stopwatch, args=(gui,), daemon=True).start()

def run_stopwatch(gui):
    start_time = time.time()
    while gui.stopwatch_running:
        elapsed = int(time.time() - start_time)
        hours = elapsed // 3600
        minutes = (elapsed % 3600) // 60
        seconds = elapsed % 60
        gui.stopwatch_label.config(text=f"{hours:02d}:{minutes:02d}:{seconds:02d}")
        time.sleep(1)

def stop_stopwatch(gui):
    gui.stopwatch_running = False

def reset_stopwatch(gui):
    gui.stopwatch_running = False
    gui.stopwatch_label.config(text="00:00:00")

# - COUNTDOWN TIMER -

def update_countdown(gui):
    try:
        gui.countdown_seconds = int(gui.countdown_entry.get())
    except ValueError:
        msg.showerror("Error", "Please enter a valid number of seconds")
        return

    threading.Thread(target=countdown_thread, args=(gui,), daemon=True).start()

def countdown_thread(gui):
    seconds = gui.countdown_seconds
    while seconds >= 0:
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        gui.countdown_label.config(text=f"{hours:02d}:{minutes:02d}:{secs:02d}")
        time.sleep(1)
        seconds -= 1
    msg.showinfo("Timer", "Countdown finished!")