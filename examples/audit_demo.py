"""Offline guest-account review using synthetic records."""
import json

def review_guests(records, inactivity_days=90):
    """Flag active guest accounts meeting an illustrative review threshold."""
    if type(inactivity_days) is not int or inactivity_days < 0:
        raise ValueError("threshold must be a nonnegative integer")
    findings = []
    for record in records:
        days = record.get("days_inactive")
        if record.get("guest") is not True or record.get("enabled") is not True:
            continue
        if type(days) is not int or days < 0:
            continue
        if days >= inactivity_days:
            findings.append({"id": record["id"], "rule": "GUEST_INACTIVITY_REVIEW",
                             "days_inactive": days, "recommendation": "Review access with the owner"})
    return findings

if __name__ == "__main__":
    sample = [{"id": "demo-001", "guest": True, "enabled": True, "days_inactive": 120},
              {"id": "demo-002", "guest": True, "enabled": True, "days_inactive": 12}]
    print(json.dumps(review_guests(sample), indent=2))
