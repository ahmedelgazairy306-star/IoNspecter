import os
import re

SUSPICIOUS_KEYWORDS = [
    "telnet",
    "wget",
    "curl",
    "nc",
    "netcat",
    "backdoor",
    "password",
    "root",
    "admin"
]

IP_REGEX = r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"
DOMAIN_REGEX = r"[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

def scan_iocs(path):
    results = []

    for root, _, files in os.walk(path):
        for file in files:
            full_path = os.path.join(root, file)

            try:
                with open(full_path, "r", errors="ignore") as f:
                    data = f.read().lower()

                    for kw in SUSPICIOUS_KEYWORDS:
                        if kw in data:
                            results.append({
                                "type": "suspicious_keyword",
                                "value": kw,
                                "source": full_path,
                                "confidence": "medium"
                            })

                    ips = re.findall(IP_REGEX, data)
                    for ip in ips:
                        results.append({
                            "type": "ip",
                            "value": ip,
                            "source": full_path,
                            "confidence": "high"
                        })

                    domains = re.findall(DOMAIN_REGEX, data)
                    for d in domains:
                        results.append({
                            "type": "domain",
                            "value": d,
                            "source": full_path,
                            "confidence": "medium"
                        })

            except:
                continue

    return results
