import json
from datetime import datetime

MITIGATIONS = {
    "SQL Injection": "Use parameterized queries and prepared statements.",
    "XSS": "Apply output encoding and Content Security Policy (CSP).",
    "Security Headers": "Configure CSP, X-Frame-Options and X-Content-Type-Options.",
    "Open Ports": "Close unused ports and restrict access using firewall rules."
}

def classify_risk(result):
    text = str(result)
    if "Vulnerable" in text:
        return "HIGH"
    elif "Missing" in text:
        return "MEDIUM"
    elif "Not Vulnerable" in text:
        return "LOW"
    else:
        return "INFO"

def generate_report(target, results):
    report = {
        "Target": target,
        "Scan Time": str(datetime.now()),
        "Findings": []
    }

    for vuln, result in results.items():
        report["Findings"].append({
            "Vulnerability": vuln,
            "Result": result,
            "Risk Level": classify_risk(result),
            "Mitigation": MITIGATIONS.get(vuln, "Follow OWASP security best practices")
        })

    with open("security_report.json", "w") as f:
        json.dump(report, f, indent=4)

    print("\n[+] Enterprise Security Report Generated: security_report.json")
