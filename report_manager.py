
import csv
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"

CATEGORIES = {
    "1": ("Wi-Fi Reports", "wifi_report_"),
    "2": ("Network Reports", "network_report_"),
    "3": ("Security Reports", "security_report_"),
    "4": ("Nearby Wi-Fi Reports", "nearby_wifi_"),
}


def get_reports(prefix=None):
    if not REPORT_DIR.exists():
        return []

    files = [
        file for file in REPORT_DIR.iterdir()
        if file.is_file()
        and (prefix is None or file.name.startswith(prefix))
        and file.suffix.lower() in (".txt", ".json", ".csv")
    ]

    return sorted(
        files,
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )


def show_reports():
    print("\nREPORT INVENTORY")
    print("-" * 55)

    files = get_reports()

    print("Total report files:", len(files))

    for number, file in enumerate(files, start=1):
        modified = datetime.fromtimestamp(
            file.stat().st_mtime
        ).strftime("%Y-%m-%d %H:%M:%S")

        print(f"\n{number}. {file.name}")
        print(f"   Size: {file.stat().st_size} bytes")
        print(f"   Modified: {modified}")


def show_categories():
    print("\nREPORT CATEGORIES")
    print("-" * 55)

    for key, (name, prefix) in CATEGORIES.items():
        count = len(get_reports(prefix))
        print(f"{key}. {name}: {count} files")


def preview_report():
    files = get_reports()

    if not files:
        print("No reports available.")
        return

    show_reports()

    try:
        choice = int(input("\nEnter report number (0 to cancel): "))

        if choice == 0:
            return

        if choice < 1 or choice > len(files):
            print("Invalid report number.")
            return

        selected = files[choice - 1]

        print("\nREPORT PREVIEW")
        print("=" * 55)

        if selected.suffix.lower() == ".json":
            with selected.open("r", encoding="utf-8") as file:
                data = json.load(file)
            print(json.dumps(data, indent=4))

        elif selected.suffix.lower() == ".csv":
            with selected.open("r", encoding="utf-8", newline="") as file:
                reader = csv.reader(file)
                for row_number, row in enumerate(reader):
                    if row_number >= 30:
                        print("Preview limited to 30 rows.")
                        break
                    print(" | ".join(row))

        else:
            with selected.open("r", encoding="utf-8") as file:
                print(file.read(10000))

    except (ValueError, OSError, json.JSONDecodeError, csv.Error) as error:
        print("Preview error:", error)


def filter_category():
    show_categories()

    choice = input("\nChoose category (1-4, or 0 to cancel): ").strip()

    if choice == "0":
        return

    if choice not in CATEGORIES:
        print("Invalid category.")
        return

    name, prefix = CATEGORIES[choice]
    files = get_reports(prefix)

    print(f"\n{name}")
    print("-" * 55)
    print("Total files:", len(files))

    for number, file in enumerate(files, start=1):
        print(f"{number}. {file.name} ({file.stat().st_size} bytes)")


def main():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    while True:
        print("\n" + "=" * 55)
        print("       AURUMFX PRO - REPORT MANAGER")
        print("=" * 55)
        print("1. Show all reports")
        print("2. Show report categories")
        print("3. Filter reports by category")
        print("4. Preview a report")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            show_reports()
        elif choice == "2":
            show_categories()
        elif choice == "3":
            filter_category()
        elif choice == "4":
            preview_report()
        elif choice == "5":
            print("Report Manager closed.")
            break
        else:
            print("Invalid choice. Select 1 to 5.")


if __name__ == "__main__":
    main()
