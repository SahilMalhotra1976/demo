import serial
import time
from datetime import datetime


PORT = '/dev/tty.usbmodem11301'  
BAUD_RATE = 9600
FILENAME = "lsm6ds3_data.csv"  
try:
    ser = serial.Serial(PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    print(f"Connected to {PORT} at {BAUD_RATE} baud.")
except serial.SerialException:
    print(f"Error: Could not open serial port {PORT}.")
    exit()

# === Open file for appending ===
with open(FILENAME, "a") as file:
    print("Logging started. Press Ctrl+C to stop.")

    try:
        while True:
            line = ser.readline().decode('utf-8').strip()

            if line:
               
                timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

                file.write(f"{timestamp},{line}\n")
                file.flush()

                print(f"{timestamp},{line}")

    except KeyboardInterrupt:
        print("\nData collection stopped by user.")

ser.close()
print(f"Data saved to {FILENAME}.")
