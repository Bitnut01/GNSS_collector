import serial
import csv
import time
import keyboard
from pyubx2 import UBXReader, UBXMessageError

# -------- Configuration --------
PORT = "COM5"  # Adjust for your system (e.g., /dev/ttyACM0 on Linux)
BAUDRATE = 9600
CSV_FILE = "gnss_data.csv"
READ_TIMEOUT = 5  # Seconds to wait for a valid GNSS message
# --------------------------------

def save_to_csv(data, lat, lon, h, hmsl, acch, accv):
    """Appends a GNSS record to the CSV file."""
    with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([time.strftime("%Y-%m-%d %H:%M:%S"),data, lat, lon, h, hmsl, acch, accv])

def get_single_gnss_reading():
    """
    Connects to the GNSS device, reads until a valid coordinate is found,
    and then disconnects.
    """
    print("\nConnecting to GNSS... waiting for a valid fix...")
    try:
        with serial.Serial(PORT, BAUDRATE, timeout=READ_TIMEOUT) as serial_conn:
            ubr = UBXReader(serial_conn)
            for (raw_data, parsed_data) in ubr:
                # We want the first valid NAV-PVT message we see
                if parsed_data.identity == "NAV-PVT" and parsed_data.lat is not None:
                    lat = parsed_data.lat #/ 1e7
                    lon = parsed_data.lon #/ 1e7
                    h = parsed_data.height / 1000
                    hMSL = parsed_data.hMSL / 1000
                    acc_h = parsed_data.hAcc / 1000  # Convert mm ➜ m
                    acc_v = parsed_data.vAcc / 1000
                    return lat, lon, h, hMSL, acc_h, acc_v
    except (serial.SerialException, UBXMessageError) as e:
        print(f"  Error communicating with device: {e}")
        return None, None, None, None, None, None
    
    # If the loop finishes because of a timeout
    print("  Timeout: No valid GNSS data received.")
    return None, None, None, None, None, None

def main_loop():
    """Waits for 'k' key press and triggers data collection."""
    print("Ready. Press 'k' to log a coordinate. Press Ctrl+C to exit.")
    while True:
        try:
            # Wait for the 'k' key to be pressed
            if keyboard.is_pressed("k"):
                
                data = input("Give name of the object: ")
                lat, lon, h, hMSL, acc_h, acc_v = get_single_gnss_reading()
                
                if lat is not None:
                    save_to_csv(data, lat, lon, h, hMSL, acc_h, acc_v)
                    print(
                        f"✅ Saved: Obj={data}, Lat={lat:.7f}, Lon={lon:.7f}, H={h:.2f}, hMSL={hMSL:.2f} Acc_H={acc_h:.2f} m, Acc_V={acc_v:.2f}"
                    )
                else:
                    print("❌ Could not save. No valid data received from GNSS.")
                
                print("\nReady. Press 'k' to log a coordinate...")
                # Debounce: wait a moment to prevent multiple logs from one key press
                time.sleep(0.5)

            # Keep the loop from consuming 100% CPU
            time.sleep(0.05)

        except KeyboardInterrupt:
            print("\nExiting gracefully.")
            break

if __name__ == "__main__":
    # Create and write header to the CSV file if it's new
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["timestamp", "object", "latitude", "longitude", "height","hMSL","accuracy_h","accuracy_v"])
    
    main_loop()