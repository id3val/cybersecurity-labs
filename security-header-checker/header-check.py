import sys
import requests

# Key HTTP security headers and why attackers care when they are missing
SECURITY_HEADERS = {
    "Strict-Transport-Security": "Forces HTTPS so traffic can't be downgraded to HTTP (HSTS).",
    "Content-Security-Policy": "Controls where scripts/styles load from to block XSS attacks (CSP).",
    "X-Frame-Options": "Prevents the site from being embedded in an iframe (clickjacking).",
    "X-Content-Type-Options": "Stops browsers from guessing file types (MIME sniffing).",
    "Referrer-Policy": "Controls how much URL info is leaked when clicking external links.",
    "Permissions-Policy": "Locks down browser features like camera, mic, and location.",
}

def check_headers(url):
    # Add https:// if the user forgets it
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    print(f"\n[*] Checking security headers for: {url}\n" + "-" * 55)

    try:
        # timeout=10 stops it from hanging forever on dead sites
        response = requests.get(url, timeout=10)
    except requests.RequestException as e:
        print(f"[!] Error connecting to {url}: {e}")
        return

    print(f"[+] Status Code: {response.status_code}\n")

    score = 0
    for header, description in SECURITY_HEADERS.items():
        if header in response.headers:
            print(f"[PASS] {header}")
            print(f"       Value: {response.headers[header]}")
            score += 1
        else:
            print(f"[MISS] {header}")
            print(f"       Risk : {description}")

    # Bonus red-team info: check if the server leaks its software version
    print("\n" + "-" * 55)
    print(f"Score: {score}/{len(SECURITY_HEADERS)} security headers present.")

    server_banner = response.headers.get("Server")
    powered_by = response.headers.get("X-Powered-By")
    if server_banner or powered_by:
        print("\n[INFO] Information Disclosure Headers Found:")
        if server_banner:
            print(f"       Server       : {server_banner}")
        if powered_by:
            print(f"       X-Powered-By : {powered_by}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 header-check.py <url>")
        print("Example: python3 header-check.py example.com")
        sys.exit(1)

    check_headers(sys.argv[1])
