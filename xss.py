import requests

payload = "<script>alert(1)</script>"

def check_xss(url):
    print("[*] Checking XSS...")
    try:
        r = requests.get(url + payload, timeout=5)
        if payload in r.text:
            return "Vulnerable"
    except:
        pass
    return "Not Vulnerable"
