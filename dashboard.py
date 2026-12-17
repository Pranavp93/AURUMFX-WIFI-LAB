
import os
from pathlib import Path
from datetime import datetime


def main():
    print("=" * 55)
    print("       AURUMFX PRO - SECURITY DASHBOARD")
    print("=" * 55)

    # Project directory
    BASE_DIR = Path(__file__).resolve().parent
    reports_dir = BASE_DIR / "reports"

    print("\nAvailable Reports:")
    print("-" * 55)

    # Check reports folder
    if not reports_dir.exists():
        print("Reports folder not found. Creating it...")
        reports_dir.mkdir(parents=True, exist_ok=True)

    # List report files
    files = sorted(
        reports_dir.iterdir(),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )

    report_files = [file for file in files if file.is_file()]

    if not report_files:
        print("No reports available yet.")
    else:
        for file in report_files:
            modified = datetime.fromtimestamp(
                file.stat().st_mtime
            ).strftime("%Y-%m-%d %H:%M:%S")

            size = file.stat().st_size

            print(f"File: {file.name}")
            print(f"Size: {size} bytes")
            print(f"Modified: {modified}")
            print("-" * 55)

    print("\nAURUMFX PRO Dashboard Loaded Successfully.")


if __name__ == "__main__":
    main()
