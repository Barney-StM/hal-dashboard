# HAL Dashboard v1.0

A local, fullscreen system-monitoring dashboard inspired by HAL 9000.

Designed for a tall secondary display, with large at-a-glance CPU, GPU, and RAM telemetry plus visual warning states.

## Features

- CPU temperature and load
- GPU temperature, load, and power
- RAM usage
- DIMM temperatures
- Large clock
- Amber warning state
- Red critical-alert state
- Fullscreen kiosk display
- Local-only Flask server
- CoolerControl metrics integration

![HAL Dashboard running on a HYTE Y70 Touch](docs/hal-dashboard.jpg)
## Credits

Created by **Dwayne “Barney” Ward & StM**.

A human–AI collaborative project.

## Requirements

- Linux
- Python 3
- CoolerControl
- A CoolerControl read-only access token
- Firefox or another browser with kiosk/fullscreen support

## Setup

Create a Python virtual environment and install the dependency:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

### Configure CoolerControl access

Open the CoolerControl web interface and create a read-only API access token.

Create the HAL Dashboard configuration directory:

```bash
mkdir -p ~/.config/hal-dashboard
```

Create the token file:

```bash
nano ~/.config/hal-dashboard/coolercontrol-token
```

Paste only the CoolerControl access token into the file. Do not include quotation marks or any other text.

Save and exit Nano with `Ctrl+O`, `Enter`, then `Ctrl+X`.

Protect the token file:

```bash
chmod 600 ~/.config/hal-dashboard/coolercontrol-token
```

Test the collector:

```bash
./collect.py
```

Start the dashboard server:

```bash
.venv/bin/python server.py
```

Open the dashboard at:

```text
http://127.0.0.1:8765
```

## Project structure

- `collect.py` — gathers CoolerControl metrics and Linux memory usage
- `server.py` — serves the dashboard and local JSON API
- `static/index.html` — HAL dashboard interface
- `requirements.txt` — Python dependency list

## Notes

This project was originally built for a HYTE Y70 Touch display running at 1100×3840 in portrait orientation.

Thresholds and layout can be edited in `static/index.html`.

## License

This project is licensed under the MIT License. See `LICENSE` for details.
