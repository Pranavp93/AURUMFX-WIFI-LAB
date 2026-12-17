# AURUMFX PRO – Network Security Monitoring Lab

A beginner-friendly Python network security monitoring project running on Windows and Kali Linux WSL2.

The project provides local network information, Wi-Fi analysis, basic connectivity security checks, report management, and a separate Streamlit cloud demonstration dashboard.

## Features

- Network interface and gateway information
- DNS resolution test
- Internet connectivity test
- Wi-Fi adapter information collected from Windows
- Basic HTTPS/TLS connection test
- Security analysis dashboard
- TXT, CSV, and JSON report generation
- Report inventory, filtering, and preview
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
|-- wifi_analyzer.py
|-- security_analyzer.py
|-- dashboard.py
|-- report_manager.py
|-- requirements.txt
|-- README.md
|
|-- cloud/
|   |-- app.py
|   |-- requirements.txt
|
|-- reports/
|
|-- .vscode/
```

## How to Run the Local Version

Open Kali Linux terminal.

Navigate to the project:

```bash
cd /mnt/c/Users/Admin/OneDrive/Desktop/AURUMFX-WIFI-LAB
```

Run network information:

```bash
python3 network_info.py
```

Run Wi-Fi Analyzer:

```bash
python3 wifi_analyzer.py
```

Run Security Analyzer:

```bash
python3 security_analyzer.py
```

Run Security Dashboard:

```bash
python3 dashboard.py
```

Run Report Manager:

```bash
python3 report_manager.py
```

## How to Run the Cloud Demo Locally

Open PowerShell in the project folder.

Install cloud dependencies:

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

Supported formats:

- TXT
- CSV
- JSON

## Important Cloud Limitation

The cloud demo runs on a remote server. It cannot directly scan a visitor's laptop, physical Wi-Fi adapter, or local network.

Live Wi-Fi and network analysis remain available only in the local version.

## Security Disclaimer

This project is intended for educational purposes and authorized network monitoring only.

The security analyzer performs basic connectivity checks. A successful result does not guarantee that a computer or network is completely secure.

Only inspect networks and devices you own or have explicit permission to test.
