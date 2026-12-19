# AURUMFX PRO – Network Security Monitoring Lab

A beginner-friendly Python network security monitoring and learning project running on Windows and Kali Linux WSL2, with a deployable Streamlit Cloud dashboard and Supabase backend.

AURUMFX PRO provides local network information, Wi-Fi analysis, basic connectivity checks, report management, and authenticated live monitoring.

## Features

### Local Monitoring
- Network interface and gateway information
- DNS resolution test
- Internet connectivity test
- Wi-Fi adapter information collected from Windows
- Basic HTTPS/TLS connection test
- Security analysis dashboard
- TXT, CSV, and JSON report generation
- Report inventory, filtering, and preview

### Cloud Live Monitoring
- Supabase email/password authentication
- Authenticated data uploads
- Live connectivity status from the local monitoring computer
- Streamlit Community Cloud dashboard
- Latest monitoring record and timestamp
- Stale-data warning
- Row Level Security (RLS) for user-specific data access

## Architecture

```text
Windows / Kali Linux WSL2
          |
          v
   Local Monitoring Sender
      cloud_sender.py
          |
          | HTTPS
          v
   Supabase Authentication
          |
          v
   Supabase Database
    live_monitoring
          |
          v
   Streamlit Community Cloud
       cloud/app.py
          |
          v
   Authenticated Dashboard
```

The local sender uploads selected connectivity results every 60 seconds.

The cloud dashboard reads the latest authenticated monitoring record. Refresh the dashboard to retrieve newer records.

## Requirements

### Local Environment
- Windows with WSL2
- Kali Linux
- Python 3
- Internet connection

### Cloud Environment
- Streamlit Community Cloud
- Supabase project
- Supabase authentication user
- Supabase database table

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
|-- cloud_sender.py
|-- requirements.txt
|-- README.md
|
|-- cloud/
|   |-- app.py
|   |-- requirements.txt
```

Local configuration, diagnostic scripts, generated reports, virtual environments, and editor settings are kept outside the public project files.

## Local Setup

Open Kali Linux terminal and navigate to the project:

```bash
cd /path/to/AURUMFX-WIFI-LAB
```

Create and activate the Linux virtual environment:

```bash
python3 -m venv .venv-kali
source .venv-kali/bin/activate
```

Install project dependencies:

```bash
python -m pip install -r requirements.txt
```

Install the cloud sender dependencies:

```bash
python -m pip install streamlit supabase
```

## Run Local Monitoring Modules

Network information:

```bash
python network_info.py
```

Wi-Fi analyzer:

```bash
python wifi_analyzer.py
```

Security analyzer:

```bash
python security_analyzer.py
```

Security dashboard:

```bash
python dashboard.py
```

Report manager:

```bash
python report_manager.py
```

## Supabase Configuration

Create a Supabase project and configure:

1. Authentication email/password provider.
2. An authentication user for monitoring.
3. A database table named `live_monitoring`.
4. Row Level Security (RLS).
5. Policies allowing authenticated users to insert and read only their own records.

Expected table fields:

- `id`
- `user_id`
- `created_at`
- `payload`

The local sender uses the Supabase project URL and publishable key.

### Local Environment Variables

Create a `.env` file in the project root:

```env
SUPABASE_URL=YOUR_SUPABASE_PROJECT_URL
SUPABASE_PUBLISHABLE_KEY=YOUR_SUPABASE_PUBLISHABLE_KEY
```

The sender requests the Supabase account email and password interactively when it starts.

Never commit `.env` or publish passwords, secret keys, or service-role keys.

## Start Live Monitoring Sender

Activate the Kali virtual environment and run:

```bash
python cloud_sender.py
```

Enter the Supabase account email and password when prompted.

The sender uploads selected information every 60 seconds.

To stop monitoring:

```text
Ctrl + C
```

### Uploaded Information

The sender uploads:

- Project and module name
- Timestamp
- Operating system
- Internet connection status
- DNS check status
- HTTPS/TLS check status
- Gateway check status
- Monitoring mode

### Excluded Private Information

The sender intentionally excludes:

- Wi-Fi SSID
- MAC address
- Private IP address
- Hostname
- Gateway IP address
- Detailed network interface information

## Run Cloud Dashboard Locally

Create `.streamlit/secrets.toml` in the project root:

```toml
SUPABASE_URL = "YOUR_SUPABASE_PROJECT_URL"
SUPABASE_PUBLISHABLE_KEY = "YOUR_SUPABASE_PUBLISHABLE_KEY"
```

Install cloud dependencies:

```bash
python -m pip install -r cloud/requirements.txt
```

Start Streamlit:

```bash
python -m streamlit run cloud/app.py
```

Open the local URL displayed by Streamlit and log in with the Supabase authentication user.

## Streamlit Community Cloud Deployment

Deployment configuration:

- Repository: `AURUMFX-WIFI-LAB`
- Branch: `main`
- Main file path: `cloud/app.py`
- Requirements file: `cloud/requirements.txt`

Add the following values in Streamlit Community Cloud App Settings → Secrets:

```toml
SUPABASE_URL = "YOUR_SUPABASE_PROJECT_URL"
SUPABASE_PUBLISHABLE_KEY = "YOUR_SUPABASE_PUBLISHABLE_KEY"
```

After deployment, log in through the cloud dashboard.

Run `cloud_sender.py` on the local monitoring computer to send live records.

## Monitoring Status and Limitations

The dashboard displays the latest uploaded monitoring record.

A stale-data warning appears when the latest record is older than 180 seconds.

The local sender uploads every 60 seconds. The dashboard may need a manual refresh to display newer records.

The cloud dashboard does not directly scan a visitor's computer or physical Wi-Fi adapter.

Connectivity checks are not a complete security audit or vulnerability assessment.

A successful connectivity check does not guarantee that a computer or network is secure.

## Database and Data Retention

Each monitoring upload creates a new database record.

Older records may accumulate over time. Configure an appropriate retention policy and monitor database usage.

Row Level Security must remain enabled. Do not grant public anonymous access to private monitoring records.

Never expose the Supabase service-role key in client-side code or public repositories.

## Report Location

Local reports are saved in:

```text
reports/
```

Supported formats:

- TXT
- CSV
- JSON

Generated reports may contain private information and should not be published without review.

## Security Disclaimer

AURUMFX PRO is intended for educational purposes and authorized network monitoring only.

Only monitor systems and networks you own or have explicit permission to inspect.

Protect account credentials and API keys. Keep private configuration files outside Git tracking.

**Project:** AURUMFX PRO
**Cloud Dashboard:** Streamlit Community Cloud
**Database and Authentication:** Supabase
**Local Environment:** Windows / Kali Linux WSL2

## Security Verification Status

The following checks have been performed:

- Python compilation and dependency checks.
- Supabase email/password authentication test.
- Authenticated monitoring data upload and retrieval.
- Row Level Security configuration and INSERT/SELECT policy review.
- Git ignore and selected secret-pattern checks.

The following verification remains pending:

- Two-user Row Level Security isolation testing.
- Independent production security assessment.
- Comprehensive secret scanning.

RLS policies have been reviewed, but cross-user data isolation has not yet been independently tested. Do not treat this project as production security-certified.
