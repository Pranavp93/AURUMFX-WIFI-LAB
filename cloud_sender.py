
import os
import time
import platform
from pathlib import Path
from datetime import datetime, timezone

from getpass import getpass
from supabase import create_client
from network_info import test_dns, test_internet
from security_analyzer import check_https, check_gateway


BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR / ".env"
INTERVAL_SECONDS = 60


def load_env():
    if not ENV_FILE.exists():
        raise FileNotFoundError(".env file not found")

    for line in ENV_FILE.read_text().splitlines():
        line = line.strip()

        if line and not line.startswith("#") and "=" in line:
            name, value = line.split("=", 1)
            os.environ[name.strip()] = (
                value.strip().strip('"').strip("'")
            )


def collect_safe_data():
    dns = test_dns()
    internet = test_internet()
    https = check_https()
    gateway = check_gateway()

    return {
        "project": "AURUMFX PRO",
        "module": "Live Monitoring",
        "mode": "LIVE",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "operating_system": platform.system(),
        "connection_status": (
            "ONLINE" if internet["status"] == "PASS" else "OFFLINE"
        ),
        "checks": {
            "dns": dns["status"],
            "internet": internet["status"],
            "https_tls": https["status"],
            "gateway": gateway["status"]
        },
        "security_status": "CONNECTIVITY_CHECKS_ONLY"
    }


def main():
    load_env()

    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_PUBLISHABLE_KEY")

    if not url or not key:
        raise ValueError("Supabase settings missing in .env")

    email = input("Supabase account email: ").strip()
    password = getpass("Supabase account password: ")

    supabase = create_client(url, key)

    login = supabase.auth.sign_in_with_password({
        "email": email,
        "password": password
    })

    if not login.user or not login.session:
        raise RuntimeError("Supabase login failed")

    user_id = login.user.id

    print("\nAURUMFX PRO LIVE MONITORING")
    print("Authenticated: YES")
    print("Upload interval: 60 seconds")
    print("Private network details: EXCLUDED")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:
            payload = collect_safe_data()

            response = (
                supabase.table("live_monitoring")
                .insert({
                    "user_id": user_id,
                    "payload": payload
                })
                .execute()
            )

            print(
                datetime.now().strftime("%H:%M:%S"),
                "| Upload SUCCESS |",
                "Connection:", payload["connection_status"],
                "| Rows:", len(response.data)
            )

            time.sleep(INTERVAL_SECONDS)

    except KeyboardInterrupt:
        print("\nLive monitoring stopped.")

    finally:
        supabase.auth.sign_out()


if __name__ == "__main__":
    main()
