import pytest
from insurance.batch_claim_processor import clean_currency, validate_row

def test_clean_currency():
    assert clean_currency("JKL") is None
    assert clean_currency(" 560") == 560.0
    assert clean_currency("-1") is None

def test_validate_row():
    row = {
        "claim_id": "CLM-001",
        "policy_id": "IRDAI-2023-4821",
        "claimant_name": "Arjun Sharma",
        "claim_amount": "₹1,25,000.50",
        "incident_date": "2026-01-15",
    }
    is_valid, cleaned, error = validate_row(row)

    assert is_valid is True
    assert cleaned["claim_amount"] == 125000.5
    assert error == ""

    row2 = {
        "claim_id": "CLM-001",
        "policy_id": "IRDAI-2023",
        "claimant_name": "Arjun Sharma",
        "claim_amount": "₹1,25,000.50",
        "incident_date": "2026-01-15",
    }
    is_valid, cleaned, error = validate_row(row2)

    assert is_valid is False
    assert cleaned is None
    assert "Malformed policy_id:" in error