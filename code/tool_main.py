# Student Name: Kavinayagam
# Roll Number: 727823TUCY010
# Project Name: Directory & File Brute-Forcer
# Date: 2026-03-28

import sys, requests

COMMON_PATHS = ["admin", "login", "uploads", "backup", "robots.txt", "config.php"]

def scan(base_url):
    results = []
    for path in COMMON_PATHS:
        url = f"{base_url.rstrip('/')}/{path}"
        try:
            r = requests.get(url, timeout=3)
            print(f"[{r.status_code}] /{path}")
            results.append((path, r.status_code))
        except Exception as e:
            print(f"[ERROR] /{path} -> {e}")
    return results

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1"
    scan(target)
