def calculate_risk(creds, iocs, fs_data):
    score = 0

    if creds:
        score += 40
        for c in creds:
            if "root" in str(c).lower():
                score += 20

    for item in iocs:
        if item["type"] == "ip":
            score += 10
        elif item["type"] == "domain":
            score += 8
        elif item["type"] == "suspicious_keyword":
            score += 15

    configs = fs_data.get("configs", [])
    for c in configs:
        if "shadow" in c or "passwd" in c:
            score += 25

    if score >= 80:
        level = "HIGH"
    elif score >= 40:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "score": score,
        "level": level
    }
