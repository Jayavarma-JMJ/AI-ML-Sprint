import argparse
import csv
import json
from datetime import datetime
from pathlib import Path

import httpx


def save_report(pincode: int, post_offices: list[dict], file_format: str) -> Path:
    # 1. Create the outputs/ directory if it doesn't exist yet
    output_path = Path("APIs/outputs")
    output_path.mkdir(exist_ok=True)

    # 2. Build a timestamped filename (no spaces or colons so it works on all OSes)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filepath = output_path / f"pincode_{pincode}_{timestamp}.{file_format}"

    # 3. Save as JSON or CSV
    if file_format == "json":
        report = {
            "pincode": str(pincode),
            "post_offices": post_offices,
        }
        # report2 = post_offices[0]
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)

    elif file_format == "csv":
        # Use the keys from the first post office as column headers
        headers = list(post_offices[0].keys())
        # headers.reverse()
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(post_offices)

    return filepath


def pincode_api(code, file_format):
    pincode = code
    url = f"https://api.postalpincode.in/pincode/{pincode}"
    try:
        response = httpx.get(url, timeout = 5.0)
        response.raise_for_status()
        data = response.json()
        # print(data)
        post_offices = data[0].get("PostOffice") or []

        if not post_offices:
            print(f"No post offices found for {code}.")
            return

        saved_path = save_report(code, post_offices, file_format)
        print(f"\nSaved report to: {saved_path}")
        
    except httpx.HTTPError as err:
        print(err)

parser = argparse.ArgumentParser(
    description="Test Pincode API"
)

parser.add_argument(
    "--pincode","-p",
    type=int,
    default = 100000,
    help="Enter the 6 digit pincode"
)
parser.add_argument(
        "-f", "--format",
        choices=["json", "csv"],
        default="json",
        help="Output file format (default: json)",
    )

args = parser.parse_args()
print(args)
pincode_api(args.pincode, args.format)
