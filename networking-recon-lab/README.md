# Networking Recon Lab — Python Port Scanner

A lightweight, single-file TCP port scanner built in Python using the standard `socket` library.

## What It Does
- Resolves a target hostname or IP via DNS
- Scans 10 common entry-level TCP ports with a short timeout
- Attempts basic service banner grabbing (including an HTTP `HEAD` probe on port `80`)

## Usage
    python3 port_scanner.py <target_ip_or_domain>

## Output
![Port Scanner Output](./output.png)

## Ports I Mapped Today
| Category | Ports | Service(s) | What to Remember |
| :--- | :--- | :--- | :--- |
| **Remote** | `22, 23, 3389` | SSH, Telnet, RDP | SSH is encrypted; Telnet is plaintext (avoid); RDP is Windows remote desktop |
| **Web** | `80, 443` | HTTP, HTTPS | HTTP is plaintext; HTTPS uses TLS encryption |
| **Files & DB** | `21, 445, 3306` | FTP, SMB, MySQL | FTP transfers files (plaintext); SMB shares Windows files; MySQL is database access |
| **Mail** | `25` | SMTP | Sends outbound email between servers |
| **Core Network** | `53` | DNS | Translates domain names (like `scanme.nmap.org`) into IP addresses |

