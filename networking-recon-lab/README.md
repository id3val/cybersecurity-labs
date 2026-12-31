# Networking Recon Lab — Python Port Scanner

A lightweight, single-file TCP port scanner built in Python using the standard `socket` library.

## Features
- Resolves a target hostname or IP via DNS
- Scans the top 10 common entry-level ports (`21, 22, 23, 25, 53, 80, 443, 445, 3306, 3389`)
- Grabs basic service banners when available (including HTTP probes on port 80)

## Usage
```bash
python3 port_scanner.py <target_ip_or_domain>

```

## Output
![Port Scanner Output](./output.png)


