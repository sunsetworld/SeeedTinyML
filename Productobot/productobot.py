import tkinter as tk
import serial
# Productobot
# by Sam Cox
count_time = 10

# Setup:
# Setup Tkinter
root = tk.Tk(baseName="Productobot", className="Pb")
root.mainloop()
# Intergrate Seeed Studio data to file

# Main loop
# If the Seeed is active, perform loop
# If seed detects inactivity, nudge the user to do work
# Otherwise, display calming images of plants, fish and trees
