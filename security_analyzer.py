
import json
from pathlib import Path
from datetime import datetime

# Create reports directory
reports_dir = Path(__file__).resolve().parent / "reports"
reports_dir.mkdir(parents=True, exist_ok=True)

# Example report data
report_data = {
    "project": "AURUMFX PRO",
    "module": "Security Analyzer",
    "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "checks": {
        "DNS": "PASS"
    }
}

# Generate JSON report
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
json_file = reports_dir / f"security_report_{timestamp}.json"

with open(json_file, "w", encoding="utf-8") as file:
    json.dump(report_data, file, indent=4)

print(f"JSON Report: {json_file}")
