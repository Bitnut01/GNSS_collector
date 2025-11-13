Bitnut01: create a good README.md aobut this porject

Workspace: Enable GPT-5 for all clients
[object Object]

Bitnut01: @workspace Enable: "Enable GPT-5 for all clients"

Workspace: Collecting workspace information```markdown
# GNSS Collector

Simple keyboard-triggered GNSS (u-blox NAV-PVT) logger. Press `k` to capture the current fix and append it to a CSV file.

## Features
- Opens serial port and waits for first valid `NAV-PVT` fix.
- Stores timestamp, raw latitude, longitude, ellipsoid height, height above MSL, horizontal and vertical accuracy.
- Debounced key press capture (`k`) for manual point logging.
- CSV output: `gnss_data.csv`.

## File Overview
- Core script: [gnss_collector.py](gnss_collector.py)
  - Functions: [`save_to_csv`](gnss_collector.py), [`get_single_gnss_reading`](gnss_collector.py), [`main_loop`](gnss_collector.py)
- Output data: [gnss_data.csv](gnss_data.csv) (created at runtime)
- Project config: [pyproject.toml](pyproject.toml)

## Requirements
Python 3.8+
Packages:
```
pip install pyserial pyubx2 keyboard
```

## Usage
1. Connect u-blox GNSS receiver (adjust `PORT` in [gnss_collector.py](gnss_collector.py), e.g. `COM4` / `/dev/ttyACM0`).
2. Run:
```
python gnss_collector.py
```
3. Wait for prompt: `Ready. Press 'k' to log a coordinate.`
4. Press `k` each time you want to log a fix.
5. Press `Ctrl+C` to exit.

## Output Format
CSV columns:
```
timestamp, latitude, longitude, height, hMSL, accuracy_h, accuracy_v
```
- latitude / longitude: raw u-blox integer values (scaled by 1e-7 if needed; currently not divided).
- height / hMSL: meters (mm → m conversion).
- accuracy_h / accuracy_v: meters.

## Adjustments
- To convert latitude/longitude to decimal degrees uncomment division by `1e7` in [`get_single_gnss_reading`](gnss_collector.py).
- Increase `READ_TIMEOUT` if fixes are slow.
- Change `BAUDRATE` to match receiver configuration.

## Notes
- Requires read permission for serial device.
- If you see timeout messages, verify antenna view and GNSS lock.
- Keyboard library may need admin privileges on some systems.

## License
Add a license of your choice (e.g. MIT) here.
```