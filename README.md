# Weather Forecast

A tiny CLI tool that fetches a text-based weather forecast for a given city using the wttr.in service.

## Features

- Simple command-line prompt for the city name.
- Uses `requests` to fetch a human-friendly terminal forecast from `https://wttr.in`.
- Minimal dependencies and no API key required.

## Requirements

- Python 3.7+
- `requests` Python package

You can install the dependency with pip from the project root:

```powershell
pip install -r ..\requirements.txt
# or if you prefer:
python -m pip install requests
```

> Note: This repository includes a top-level `requirements.txt` listing `opencv-python` for the pencil sketch project. The `weather_forecast` script only needs `requests`.

## Usage

From the `weather_forecast` folder run:

```powershell
python .\main.py
```

The script will prompt:

```
Enter the city name for weather forecast:
```

Type a city (e.g., `London`, `New York`, `Mumbai`) and press Enter. The script will print a text-based forecast retrieved from `wttr.in`.

Example:

```
Enter the city name for weather forecast: London

Weather report for London:
... (ASCII/Unicode text from wttr.in) ...
```



