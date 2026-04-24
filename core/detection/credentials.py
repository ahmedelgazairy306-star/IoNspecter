import os
import re

def detect_credentials(path):
    results = []

    for root, _, files in os.walk(path):
        for file in files:
            full_path = os.path.join(root, file)

            try:
                with open(full_path, "r", errors="ignore") as f:
                    data = f.read()

                    if "password" in data.lower():
                        results.append({
                            "type": "keyword",
                            "value": "password found",
                            "source": full_path,
                            "confidence": "medium"
                        })

                    ips = re.findall(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b", data)
                    for ip in ips:
                        results.append({
                            "type": "ip",
                            "value": ip,
                            "source": full_path,
                            "confidence": "high"
                        })

            except:
                continue

    return results
