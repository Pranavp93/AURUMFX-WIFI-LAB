
import csv
import json
import platform
import re
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)


def get_windows_wifi():
    if platform.system() == "Linux":
        command = [
            "cmd.exe", "/c", "netsh",
            "wlan", "show", "interfaces"
        ]
    else:
        command = [
            "netsh", "wlan", "show", "interfaces"
        ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=20,
            errors="replace"
        )

        output = result.stdout

        if result.returncode != 0 or "There is" not in output:
            return None

        patterns = {
            "adapter": r"^\s*Description\s*:\s*(.+)$",
            "state": r"^\s*State\s*:\s*(.+)$",
            "ssid": r"^\s*SSID\s*:\s*(.+)$",
            "bssid": r"^\s*AP BSSID\s*:\s*(.+)$",
            "channel": r"^\s*Channel\s*:\s*(.+)$",
            "band": r"^\s*Band\s*:\s*(.+)$",
            "signal": r"^\s*Signal\s*:\s*(.+)$",
            "security": r"^\s*Authentication\s*:\s*(.+)$",
            "cipher": r"^\s*Cipher\s*:\s*(.+)$",
            "radio": r"^\s*Radio type\s*:\s*(.+)$",
            "receive_rate": r"^\s*Receive rate \(Mbps\)\s*:\s*(.+)$",
            "transmit_rate": r"^\s*Transmit rate \(Mbps\)\s*:\s*(.+)$",
            "rssi": r"^\s*Rssi\s*:\s*(.+)$"
        }

        data = {}

        for key, pattern in patterns.items():
            match = re.search(
                pattern, output,
                re.MULTILINE | re.IGNORECASE
            )
            data[key] = match.group(1).strip() if match else "Not available"

        data["status"] = (
            "SUCCESS"
            if data["state"].lower() == "connected"
            else "DISCONNECTED"
        )

        data["message"] = "Wi-Fi information collected from Windows."

        return data

    except (OSError, subprocess.TimeoutExpired):
        return None


def get_linux_wifi():
    if not shutil.which("nmcli"):
        return None

    try:
        result = subprocess.run(
            ["nmcli", "-t", "-f", "DEVICE,TYPE,STATE,CONNECTION",
             "device", "status"],
            capture_output=True,
            text=True,
            timeout=15,
            errors="replace"
        )

        for line in result.stdout.splitlines():
            parts = line.split(":", 3)

            if len(parts) >= 4 and parts[1] == "wifi":
                return {
                    "adapter": parts[0],
                    "state": parts[2],
                    "ssid": parts[3] or "Not connected",
                    "status": "SUCCESS" if parts[2] == "connected" else "DISCONNECTED",
                    "message": "Linux Wi-Fi adapter detected."
                }

    except (OSError, subprocess.TimeoutExpired):
        pass

    return None


def get_wifi_info():
    data = get_windows_wifi()

    if data is None and platform.system() == "Linux":
        data = get_linux_wifi()

    if data is None:
        data = {
            "adapter": "Not available",
            "state": "Not available",
            "ssid": "Not available",
            "channel": "Not available",
            "security": "Not available",
            "signal": "Not available",
            "status": "NOT_AVAILABLE",
            "message": "Unable to access Wi-Fi information."
        }

    data["operating_system"] = platform.platform()
    data["hostname"] = platform.node()
    data["scan_time"] = datetime.now().isoformat(timespec="seconds")

    return data


def save_reports(data):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    txt_file = REPORT_DIR / f"wifi_report_{timestamp}.txt"
    csv_file = REPORT_DIR / f"wifi_report_{timestamp}.csv"
    json_file = REPORT_DIR / f"wifi_report_{timestamp}.json"

    with txt_file.open("w", encoding="utf-8") as file:
        file.write("AURUMFX PRO - WI-FI ANALYZER\n")
        file.write("=" * 50 + "\n")

        for key, value in data.items():
            file.write(f"{key}: {value}\n")

    with csv_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Property", "Value"])

        for key, value in data.items():
            writer.writerow([key, value])

    with json_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("\nREPORTS GENERATED")
    print("TXT:", txt_file)
    print("CSV:", csv_file)
    print("JSON:", json_file)


def main():
    print("=" * 55)
    print("       AURUMFX PRO - WI-FI ANALYZER")
    print("=" * 55)

    data = get_wifi_info()

    print("\nWI-FI INFORMATION")

    for key in [
        "adapter", "state", "ssid", "band",
        "channel", "signal", "security",
        "cipher", "radio", "receive_rate",
        "transmit_rate", "rssi"
    ]:
        print(f"{key.upper()}: {data.get(key, 'Not available')}")

    print("\nRESULT:", data["status"])
    print("MESSAGE:", data["message"])

    save_reports(data)

    print("\nWI-FI ANALYSIS COMPLETED")


if __name__ == "__main__":
    main()
