
import csv
import json
import socket
import ssl
from datetime import datetime
from pathlib import Path

from network_info import test_dns, test_internet, get_gateway

# Project directories
BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)


def check_https():
    """Test HTTPS connectivity using TLS."""
    try:
        context = ssl.create_default_context()

        with socket.create_connection(
            ("example.com", 443), timeout=5
        ) as connection:
            with context.wrap_socket(
                connection, server_hostname="example.com"
            ):
                return {
                    "status": "PASS",
                    "message": "HTTPS and TLS connection successful"
                }

    except (OSError, ssl.SSLError) as error:
        return {
            "status": "FAIL",
            "message": str(error)
        }


def check_gateway():
    """Check whether a default gateway is configured."""
    gateway = get_gateway("Linux")

    if gateway != "Unavailable":
        return {
            "status": "PASS",
            "gateway": gateway
        }

    return {
        "status": "WARNING",
        "message": "Default gateway not detected"
    }


def run_security_checks():
    """Run defensive network connectivity checks."""

    return {
        "DNS": test_dns(),
        "Internet": test_internet(),
        "HTTPS": check_https(),
        "Default Gateway": check_gateway()
    }


def save_reports(report):
    """Save TXT, CSV and JSON reports."""

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    json_file = REPORT_DIR / f"security_report_{timestamp}.json"
    txt_file = REPORT_DIR / f"security_report_{timestamp}.txt"
    csv_file = REPORT_DIR / f"security_report_{timestamp}.csv"

    # JSON report
    with json_file.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    # TXT report
    with txt_file.open("w", encoding="utf-8") as file:
        file.write("AURUMFX PRO - SECURITY ANALYSIS\n")
        file.write("=" * 45 + "\n")
        file.write(f"Date: {report['date']}\n\n")

        for name, result in report["checks"].items():
            file.write(f"{name}: {result}\n")

    # CSV report
    with csv_file.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(["Check", "Result"])

        for name, result in report["checks"].items():
            writer.writerow([name, json.dumps(result)])

    return txt_file, csv_file, json_file


def main():
    print("=" * 55)
    print("       AURUMFX PRO - SECURITY ANALYZER")
    print("=" * 55)

    checks = run_security_checks()

    report = {
        "project": "AURUMFX PRO",
        "module": "Security Analyzer",
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "checks": checks
    }

    for name, result in checks.items():
        print(f"\n{name}: {result['status']}")
        print(result.get("message", result.get("gateway", result.get("resolved_ip", ""))))

    txt_file, csv_file, json_file = save_reports(report)

    print("\nREPORTS GENERATED")
    print("TXT :", txt_file)
    print("CSV :", csv_file)
    print("JSON:", json_file)

    print("\nSECURITY ANALYSIS COMPLETED")


if __name__ == "__main__":
    main()
