
import json
from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"


def load_latest_report(prefix):
    files = sorted(
        REPORT_DIR.glob(f"{prefix}*.json"),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )

    if not files:
        return None

    try:
        with files[0].open("r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        print(f"Report error: {error}")
        return None


def show_network_report():
    print("\nLATEST NETWORK INVENTORY")
    print("-" * 55)

    data = load_latest_report("network_report_")

    if not data:
        print("No network report available.")
        return

    print("Hostname:", data.get("hostname", "Unknown"))
    print("Local IP:", data.get("local_ip", "Unknown"))
    print("Gateway:", data.get("default_gateway", "Unknown"))

    for name in ("dns_test", "internet_test"):
        result = data.get(name, {})
        if isinstance(result, dict):
            print(f"{name.upper()}: {result.get('status', 'UNKNOWN')}")


def show_wifi_report():
    print("\nLATEST WI-FI INFORMATION")
    print("-" * 55)

    data = load_latest_report("wifi_report_")

    if not data:
        print("No Wi-Fi report available.")
        return

    fields = [
        ("Adapter", "adapter"),
        ("Connection", "state"),
        ("SSID", "ssid"),
        ("Band", "band"),
        ("Channel", "channel"),
        ("Signal", "signal"),
        ("Security", "security"),
        ("Cipher", "cipher"),
        ("Status", "status")
    ]

    for label, key in fields:
        print(f"{label}: {data.get(key, 'Unknown')}")


def show_security_report():
    print("\nLATEST SECURITY ANALYSIS")
    print("-" * 55)

    data = load_latest_report("security_report_")

    if not data:
        print("No security report available.")
        return

    for name, result in data.get("checks", {}).items():
        if isinstance(result, dict):
            status = result.get("status", "UNKNOWN")
            message = result.get(
                "message",
                result.get("gateway", result.get("resolved_ip", ""))
            )
            print(f"{name}: {status} - {message}")
        else:
            print(f"{name}: UNKNOWN")


def show_security_score():
    print("\nSECURITY SCORE")
    print("-" * 55)

    data = load_latest_report("security_report_")

    if not data:
        print("No security report available.")
        return

    checks = data.get("checks", {})

    if not checks:
        print("No security checks found.")
        return

    counts = {
        "PASS": 0,
        "FAIL": 0,
        "WARNING": 0,
        "UNKNOWN": 0
    }

    for result in checks.values():
        status = (
            result.get("status", "UNKNOWN")
            if isinstance(result, dict)
            else "UNKNOWN"
        )
        status = str(status).upper()

        if status in counts:
            counts[status] += 1
        else:
            counts["UNKNOWN"] += 1

    total = sum(counts.values())
    score = (counts["PASS"] / total) * 100

    print("Total Checks:", total)
    print("Passed:", counts["PASS"])
    print("Failed:", counts["FAIL"])
    print("Warnings:", counts["WARNING"])
    print("Unknown:", counts["UNKNOWN"])
    print(f"Security Check Score: {score:.1f}%")

    if counts["FAIL"] > 0:
        print("Overall Status: ATTENTION REQUIRED")
    elif counts["WARNING"] > 0 or counts["UNKNOWN"] > 0:
        print("Overall Status: REVIEW REQUIRED")
    else:
        print("Overall Status: CHECKS PASSED")


def show_available_reports():
    print("\nAVAILABLE REPORTS")
    print("-" * 55)

    files = sorted(
        REPORT_DIR.iterdir(),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )

    report_files = [file for file in files if file.is_file()]

    print("Total reports:", len(report_files))

    for file in report_files:
        modified = datetime.fromtimestamp(
            file.stat().st_mtime
        ).strftime("%Y-%m-%d %H:%M:%S")

        print(f"\nFile: {file.name}")
        print(f"Size: {file.stat().st_size} bytes")
        print(f"Modified: {modified}")


def main():
    print("=" * 55)
    print("       AURUMFX PRO - SECURITY DASHBOARD")
    print("=" * 55)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    print("Dashboard Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    show_network_report()
    show_wifi_report()
    show_security_report()
    show_security_score()
    show_available_reports()

    print("\n" + "=" * 55)
    print("AURUMFX PRO Dashboard Loaded Successfully.")
    print("=" * 55)


if __name__ == "__main__":
    main()
