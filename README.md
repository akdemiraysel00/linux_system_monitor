# Linux System Monitor

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

Linux System Monitor is a modular system monitoring
application developed with Python for Linux environments.

It provides system resource monitoring, live visualization,
process analysis, threshold-based alerts, and local
storage of monitoring data.

## Features

- Detailed system information
- CPU usage and performance monitoring
- Per-core CPU utilization
- RAM and swap monitoring
- Disk usage and I/O statistics
- Network throughput monitoring
- Process and thread analysis
- Live terminal monitoring
- Graphical desktop dashboard
- Live resource and network charts
- Threshold-based resource alerts
- SQLite data persistence
- Rotating application logs
- Automated tests

## Dashboard Preview

![Linux System Monitor Dashboard](screenshots/dashboard.png)

## Technologies

- Python
- Psutil
- CustomTkinter
- Matplotlib
- SQLite
- Threading
- Pytest
- Linux

## Installation

Clone the repository:

```bash
git clone https://github.com/akdemiraysel00/linux_system_monitor.git
cd linux_system_monitor
```

Install Tkinter on Debian-based Linux distributions:

```bash
sudo apt install python3-tk python3-venv
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Detailed system report:

```bash
python main.py
```

Live terminal monitoring:

```bash
python main.py --live
```

Graphical dashboard:

```bash
python main.py --gui
```

## Architecture

The application uses a modular architecture that
separates resource monitoring, graphical visualization,
data storage, and application logging.

A worker thread collects monitoring data while the main
thread manages the graphical user interface.

## Testing

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

## Data Storage

The graphical dashboard stores resource measurements
in a local SQLite database and records application
events using rotating log files.

Runtime data is excluded from version control.

## Limitations

- Designed primarily for Linux environments.
- Some hardware metrics may be unavailable in virtual machines.
- Network statistics represent aggregate interface activity.
- Monitoring uses periodic sampling rather than hard real-time guarantees.
- Database history grows while the dashboard is running.

## Author

Aysel Akdemir

Computer Engineering Student

Interested in cybersecurity, artificial intelligence,
communication technologies, and software engineering.

## License

This project is licensed under the MIT License.
