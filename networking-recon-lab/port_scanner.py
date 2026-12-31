#!/usr/bin/env python3
import socket
import sys
from datetime import datetime

# Top 10 entry-level ports and their standard services
PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
}

def grab_banner(sock, port):
    """Attempt to grab a basic service banner."""
    try:
        # HTTP needs a request before it sends a response
        if port == 80:
            sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
        banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
        if banner:
            # Return just the first line to keep output clean
            return banner.splitlines()[0][:60]
    except Exception:
        pass
    return "No banner"

def scan_target(target):
    # 1. Resolve hostname to IP
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"[-] Error: Could not resolve hostname '{target}'.")
        sys.exit(1)

    print("=" * 55)
    print(f"Target       : {target} ({target_ip})")
    print(f"Scan Started : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 55)

    open_ports = 0

    # 2. Scan the 10 ports using TCP sockets
    for port, service in PORTS.items():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.0)
        try:
            result = sock.connect_ex((target_ip, port))
            if result == 0:
                open_ports += 1
                banner = grab_banner(sock, port)
                print(f"[+] {port:<5}/tcp  OPEN   {service:<7} | {banner}")
        except KeyboardInterrupt:
            print("\n[!] Scan interrupted by user.")
            sys.exit(0)
        except Exception:
            pass
        finally:
            sock.close()

    print("=" * 55)
    print(f"Scan Complete: {open_ports} open port(s) found out of {len(PORTS)}.")
    print("=" * 55)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <target_ip_or_domain>")
        sys.exit(1)
    scan_target(sys.argv[1])


