
# AURUMFX PRO - Wi-Fi Security Lab

## Project Overview

A beginner-friendly Python network security
monitoring project running on Kali Linux WSL2.

## Features

- Network interface detection
- Default gateway detection
- DNS resolution test
- Internet connectivity test
- TXT report generation
- CSV report generation
- JSON report generation
- Interactive security dashboard
- Automatic report listing

## Requirements

- Windows with WSL2
- Kali Linux
- Python 3
- Internet connection for connectivity tests

## Project Structure

AURUMFX-WIFI-LAB/
|
|-- network_info.py
|-- security_analyzer.py
|-- dashboard.py
|-- README.md
|
|-- reports/
    |-- TXT reports
    |-- CSV reports
    |-- JSON reports

## How to Run

Open Kali Linux terminal.

Navigate to the project:

    cd ~/AURUMFX-WIFI-LAB

Run network information:

    python3 network_info.py

Run security analyzer:

    python3 security_analyzer.py

Run dashboard:

    python3 dashboard.py

## Report Location

All reports are saved in:

    reports/

## Disclaimer

Use this project only on systems and
networks you own or have permission to inspect.

This project monitors the network configuration
visible to Kali WSL2.

It does not perform wireless penetration
testing or router security audits.
