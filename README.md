
# AURUMFX PRO - Wi-Fi Security Lab

## Project Overview

A beginner-friendly Python network security monitoring project running on Windows and Kali Linux WSL2.

The project also includes a separate Streamlit cloud demonstration dashboard.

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
- Cloud demonstration dashboard

## Requirements

### Local Version

- Windows with WSL2
- Kali Linux
- Python 3
- Internet connection for connectivity tests

### Cloud Demo

- Python 3
- Streamlit

## Project Structure

```text
AURUMFX-WIFI-LAB/
|
|-- app.py
|-- network_info.py
|-- security_analyzer.py
|-- wifi_analyzer.py
|-- dashboard.py
|-- requirements.txt
|-- README.md
|
|-- cloud/
    |-- app.py
    |-- requirements.txt
```

## How to Run the Local Version

Open Kali Linux terminal.

Navigate to the project:

```bash
cd ~/AURUMFX-WIFI-LAB
```

Run network information:

```bash
python3 network_info.py
```

Run security analyzer:

```bash
python3 security_analyzer.py
```

Run dashboard:

```bash
python3 dashboard.py
```

## How to Run the Cloud Demo Locally

Open PowerShell in the project folder.

Install dependencies:

```powershell
pip install -r cloud/requirements.txt
```

Start the cloud demo:

```powershell
python -m streamlit run cloud/app.py
```

## Cloud Deployment

The cloud demonstration can be deployed using Streamlit Community Cloud.

Deployment configuration:

- Repository: AURUMFX-WIFI-LAB
- Branch: main
- Main file path: cloud/app.py
- Requirements file: cloud/requirements.txt

## Report Location

Local reports are saved in:

```text
reports/
```

## Important Cloud Limitation

The cloud demo runs on a remote server. It cannot scan a visitor's laptop, Wi-Fi adapter, or local network.

Live Wi-Fi and network analysis remain available only in the local version.

## Disclaimer

Use this project only on systems and networks you own or have permission to inspect.

This project is intended for network security learning and authorized monitoring.
