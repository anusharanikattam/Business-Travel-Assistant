import math

from langchain_core.tools import tool


# Cap table from data/hotel_limits.txt (INR per night, taxes included).
# Update both places together if the limits change.
HOTEL_CAPS = {
    "A": {"metro": 4000, "other": 3000},
    "B": {"metro": 3000, "other": 2200},
    "C": {"metro": 2000, "other": 1500},
}

CITY_LABELS = {
    "metro": "Metro",
    "other": "Other",
}


@tool
def estimate_hotel_reimbursement(
    grade: str,
    city_category: str,
    nights: int,
    nightly_charge: float,
) -> dict:
    """Estimate the reimbursable amount for a hotel stay.

    Amounts are in INR. This tool does not book travel, approve
    expenses or calculate actual payments.
    """

    if grade not in HOTEL_CAPS:
        raise ValueError("Grade must be A, B or C.")

    if city_category not in CITY_LABELS:
        raise ValueError("City category must be metro or other.")

    if nights < 1:
        raise ValueError("Number of nights must be at least 1.")

    if not math.isfinite(nightly_charge) or nightly_charge < 0:
        raise ValueError(
            "Nightly charge must be a finite, non-negative number."
        )

    nightly_cap = HOTEL_CAPS[grade][city_category]
    actual_total = nights * nightly_charge
    eligible_estimate = nights * min(nightly_charge, nightly_cap)
    excess_amount = actual_total - eligible_estimate

    return {
        "nightly_cap": round(float(nightly_cap), 2),
        "actual_total": round(actual_total, 2),
        "eligible_estimate": round(eligible_estimate, 2),
        "excess_amount": round(excess_amount, 2),
    }
