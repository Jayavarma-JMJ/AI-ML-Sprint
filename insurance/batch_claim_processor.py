import csv
import json
import logging
import re
from pathlib import Path

INPUT_CSV = Path("dummy/sample_claims.csv").resolve()
OUTPUT_JSON = Path("dummy/cleaned_claims.json").resolve()
LOG_FILE = Path("dummy/rejected_rows.log").resolve()

logging.basicConfig(
    filename=LOG_FILE
)

logger = logging.getLogger(__name__)

def process_claims() -> None:
    cleaned_claims = []

    with INPUT_CSV.open() as csv_file:
        reader = csv.DictReader(csv_file)

        for row_num, row in enumerate(reader, start=2):
            is_valid, cleaned_data, error_reason = validate_row(row)

            if is_valid:
                cleaned_claims.append(cleaned_data)
            else:
                logger.warning(
                    "Row %d rejected | Reason: %s | Raw data: %s",
                    row_num,
                    error_reason,
                    dict(row),
                )

    with OUTPUT_JSON.open(mode="w") as json_file:
        json.dump(cleaned_claims, json_file, indent=4)
        print(json.dumps(cleaned_claims, indent=4))


# Matches IRDAI-YYYY-XXXX (year starting with 19 or 20, followed by 4 digits)
POLICY_ID_PATTERN = re.compile(r"^IRDAI-(19|20)\d{2}-\d{4}$")

# Matches ₹ symbol, commas, whitespace, or case-insensitive "INR"
CURRENCY_CLEAN_PATTERN = re.compile(r"[₹,\s]|inr", re.IGNORECASE)


def clean_currency(raw_amount: str) -> float | None:
    """Strips currency symbols, commas, and spaces, returning a float or None."""
    if not raw_amount:
        return None
    cleaned = CURRENCY_CLEAN_PATTERN.sub("", raw_amount)
    try:
        value = float(cleaned)
        return value if value > 0 else None
    except ValueError:
        return None

def validate_row(row: dict) -> tuple[bool, dict | None, str]:
    """Validates a single CSV row."""
    claim_id = (row.get("claim_id") or "").strip()
    policy_id = (row.get("policy_id") or "").strip()
    claimant_name = (row.get("claimant_name") or "").strip()
    raw_amount = (row.get("claim_amount") or "").strip()
    incident_date = (row.get("incident_date") or "").strip()

    # 1. Check for missing required fields
    missing_fields = [
        name
        for name, val in [
            ("claim_id", claim_id),
            ("policy_id", policy_id),
            ("claimant_name", claimant_name),
            ("claim_amount", raw_amount),
            ("incident_date", incident_date),
        ]
        if not val
    ]
    if missing_fields:
        return False, None, f"Missing required field(s): {', '.join(missing_fields)}"

    # 2. Validate Indian Policy ID format
    if not POLICY_ID_PATTERN.match(policy_id):
        return False, None, f"Malformed policy_id: '{policy_id}'"

    # 3. Clean and validate claim amount
    amount = clean_currency(raw_amount)
    if amount is None:
        return False, None, f"Invalid claim_amount: '{raw_amount}'"

    cleaned_record = {
        "claim_id": claim_id,
        "policy_id": policy_id,
        "claimant_name": claimant_name,
        "claim_amount": amount,
        "incident_date": incident_date,
    }
    return True, cleaned_record, ""


if __name__ == "__main__":
    process_claims()