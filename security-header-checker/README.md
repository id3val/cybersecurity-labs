# Security Header Checker (`header-check.py`)

A lightweight Python script that checks a target URL for common HTTP security headers and flags basic information disclosure headers (`Server` and `X-Powered-By`).

## What It Checks
- **Strict-Transport-Security (HSTS)** – Forces HTTPS connections
- **Content-Security-Policy (CSP)** – Helps mitigate XSS attacks
- **X-Frame-Options** – Protects against clickjacking
- **X-Content-Type-Options** – Prevents MIME-type sniffing
- **Referrer-Policy** – Controls referrer data sent on outbound links
- **Permissions-Policy** – Restricts browser feature access (camera, mic, etc.)

## Usage
```bash
python3 header-check.py example.com
```

## Requirements
- Python 3
- `requests` (`sudo apt install python3-requests` on Kali/Debian)

## Disclaimer
For educational and authorized testing purposes only.
