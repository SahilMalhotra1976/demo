import pandas as pd
import matplotlib.pyplot as plt

# === Read CSV ===
df = pd.read_csv("lsm6ds3_data.csv", header=None)
df.columns = ["Timestamp", "X", "Y", "Z"]

# Convert numeric timestamp to datetime
df["Timestamp"] = pd.to_datetime(df["Timestamp"], format="%Y%m%d%H%M%S")

# === Plot data ===
plt.figure(figsize=(10, 6))
plt.plot(df["Timestamp"], df["X"], label="X-axis")
plt.plot(df["Timestamp"], df["Y"], label="Y-axis")
plt.plot(df["Timestamp"], df["Z"], label="Z-axis")

plt.xlabel("Time")
plt.ylabel("Acceleration (g)")
plt.title("Accelerometer Data (X, Y, Z)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
