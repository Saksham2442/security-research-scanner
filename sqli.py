import requests

payloads = ["'", "' OR '1'='1", "' OR 1=1--"]

def check_sqli(url):
    print("[*] Checking SQL Injection...")
    vulnerable = False

    for payload in payloads:
        test_url = url + payload
        try:
            r = requests.get(test_url, timeout=5)
            if "sql" in r.text.lower() or "syntax" in r.text.lower():
                vulnerable = True
        except:
            pass

    return "Vulnerable" if vulnerable else "Not Vulnerable"
