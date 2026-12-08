import tkinter as tk
import serial
import time
# Productobot
# by Sam Cox
count_time = 10
# Setup:
# Intergrate Seeed Studio data to file
ser = serial.Serial('/dev/cu.usbmodem1101')
print(ser.name)

# # Setup Tkinter
# root = tk.Tk(baseName="Productobot", className="Pb")
# root.mainloop()


# Main loop
# If the Seeed is active, perform loop
# If seed detects inactivity, nudge the user to do work
# Otherwise, display calming images of plants, fish and trees
while (ser.is_open):
    w = ser.read()
    print(w)
    time.sleep(2)
    