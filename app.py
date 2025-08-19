# app.py
# Main entry point for the DigitalClockApp project

import os
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from ui_frontend import DigitalClockGUI



# STATIC FOLDER HANDLING

# Automatically resolve static folder relative to this file
static_dir = Path(__file__).parent / "static"

# Create the directory if it does not exist
if not static_dir.exists():
    static_dir.mkdir(parents=True, exist_ok=True)



if __name__ == "__main__":
    # Start the Tkinter Digital Clock GUI
    DigitalClockGUI()