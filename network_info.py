
import csv
import json
import socket
import uuid
import platform
import subprocess
from datetime import datetime
from pathlib import Path


# Project report directory
BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)


def run_command(command):
    """Execute a system command safely."""
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=15,
            check=False
        )
        return result.stdout.strip() or result.stderr.strip() or "No output"

    except (OSError, subprocess.TimeoutExpired) as error:
        return f"Command unavailable: {error}"


def get_local_ip():
    """Detect local network IP."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            sock.connect(("8.8.8.8", 80))
            return sock.getsockname()[0]
        finally:
            sock.close()
    except OSError:
        return "Unavailable"


def get_gateway(system):
    """Detect default gateway."""
    if system == "Linux":
        output = run_command(["ip", "route", "show", "default"])

        for line in output.splitlines():
            parts = line.split()
            if "via" in parts:
                return parts[parts.index("via") + 1]

    elif system == "Windows":
        output = run_command(["ipconfig"])

        for line in output.splitlines():
            if "Default Gateway" in line:
                value = line.split(":", 1)[-1].strip()
                if value:
                    return value

    return "Unavailable"


def get_mac_address():
    """Get MAC address reported by the operating system."""
    node = uuid.getnode()

    return ":".join(
        f"{(node >> shift) & 0xff:02x}"
        for shift in range(40, -1, -8)
    )


def get_interfaces(system):
    """Detect network interfaces."""
    if system == "Linux":
        return run_command(["ip", "-br", "addr"])

    elif system == "Windows":
        return run_command(["ipconfig", "/all"])

    return "Unsupported operating system"


def test_dns():
    """Test DNS resolution."""
    try:
        address = socket.gethostbyname("example.com")
        return {
            "status": "PASS",
            "resolved_ip": address
        }
    except OSError as error:
        return {
            "status": "FAIL",
            "message": str(error)
        }


def test_internet():
    """Test internet connectivity."""
    try:
        connection = socket.create_connection(
            ("1.1.1.1", 443),
            timeout=5
        )
        connection.close()

        return {
            "status": "PASS",
            "message": "Internet connection available"
        }

    except OSError as error:
        return {
            "status": "FAIL",
            "message": str(error)
        }


def get_network_info():
    system = platform.system()

    data = {
        "status": "SUCCESS",
        "scan_time": datetime.now().isoformat(timespec="seconds"),
        "operating_system": platform.platform(),
        "hostname": socket.gethostname(),
        "local_ip": get_local_ip(),
        "mac_address": get_mac_address(),
        "default_gateway": get_gateway(system),
        "network_interfaces": get_interfaces(system),
        "dns_test": test_dns(),
        "internet_test": test_internet()
    }

    return data


def save_reports(data):
    """Generate TXT, CSV and JSON reports."""

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    txt_file = REPORT_DIR / f"network_report_{timestamp}.txt"
    csv_file = REPORT_DIR / f"network_report_{timestamp}.csv"
    json_file = REPORT_DIR / f"network_report_{timestamp}.json"

    # TXT report
    with txt_file.open("w", encoding="utf-8") as file:
        for key, value in data.items():
            file.write(f"{key}: {value}\n")

    # CSV report
    with csv_file.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(["Property", "Value"])

        for key, value in data.items():
            if isinstance(value, (dict, list)):
                value = json.dumps(value)
            writer.writerow([key, value])

    # JSON report
    with json_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("\nREPORTS GENERATED SUCCESSFULLY")
    print("-" * 50)
    print(f"TXT : {txt_file}")
    print(f"CSV : {csv_file}")
    print(f"JSON: {json_file}")


def main():
    print("=" * 50)
    print("AURUMFX PRO - NETWORK INVENTORY")
    print("=" * 50)

    data = get_network_info()

    print("\nNETWORK INFORMATION")
    print("-" * 50)

    print("Operating System:", data["operating_system"])
    print("Hostname:", data["hostname"])
    print("Local IP:", data["local_ip"])
    print("MAC Address:", data["mac_address"])
    print("Default Gateway:", data["default_gateway"])

    print("\nDNS TEST:", data["dns_test"]["status"])
    print("INTERNET TEST:", data["internet_test"]["status"])

    print("\nNETWORK INTERFACES")
    print(data["network_interfaces"])

    save_reports(data)

    print("=" * 50)
    print("NETWORK INVENTORY COMPLETED")
    print("=" * 50)


if __name__ == "__main__":
    main()
