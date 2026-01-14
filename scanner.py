from sqli import check_sqli
from xss import check_xss
from headers import check_headers
from ports import check_ports
from report_generator import generate_report

def scan(target):
    print("[+] Starting Security Scan on:", target)

    results = {}
    results["SQL Injection"] = check_sqli(target)
    results["XSS"] = check_xss(target)
    results["Security Headers"] = check_headers(target)
    results["Open Ports"] = check_ports(target)

    generate_report(target, results)

if __name__ == "__main__":
    url = input("Enter target URL: ")
    scan(url)
