import requests

def check_headers(url):
    print("[*] Checking Security Headers...")
    r = requests.get(url, timeout=5)
    headers = r.headers

    required = ["Content-Security-Policy", "X-Frame-Options", "X-Content-Type-Options"]
    missing = []

    for h in required:
        if h not in headers:
            missing.append(h)

    if missing:
        return "Missing Headers: " + ", ".join(missing)
    else:
        return "All Security Headers Present"
