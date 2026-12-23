# Task 02: Legal Scope, Asset Inventory & Threat Model

**Intern:** Bhavsar Deval Sunilbhai (`id3val`)  
**Program:** RabTech Academy — Cybersecurity & Ethical Hacking (Dec 2026 Batch)  
**Environment:** Local Isolated Lab (No real-world or third-party targets)

---

## 1. Authorized Lab Scope & Written Authorization
All testing is strictly restricted to a local, intentionally vulnerable lab hosted on my personal machine inside an isolated host-only network.

* **Authorization:** Self-authorized educational lab owned and operated solely by Bhavsar Deval Sunilbhai.
* **In-Scope Targets:**
  * Local vulnerable web app container (e.g., OWASP Juice Shop / DVWA on `127.0.0.1` / `192.168.56.x`).
  * Local testing VM (Kali Linux attacker machine on the same host-only subnet).
* **Out-of-Scope Targets (Strictly Forbidden):**
  * Any public IP address, university network, home Wi-Fi router, or third-party website.
  * Denial-of-Service (DoS), phishing, or destructive payloads.

---

## 2. Asset Inventory & Trust Boundaries

| Asset ID | Asset Name | Type | Trust Boundary | Identities / Roles | Data Class | Likely Attack Surface |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `AST-01` | Kali Testing VM | Attacker Host | Isolated Host-Only LAN | Local admin (`kali`) | Lab configs / reports | Outbound scan traffic |
| `AST-02` | Vulnerable Web App | Target Web Server | Host-Only App Zone | Guest, User, Admin | Mock user creds, test DB | HTTP/HTTPS forms, API endpoints |
| `AST-03` | Local Lab Database | Data Store | Internal Backend Zone | DB service account | Synthetic PII / test rows | SQL queries from web app |

### Simple Data-Flow Diagram
```text
[Tester / Kali VM (AST-01)]
        |
        |  HTTP/HTTPS (Trust Boundary 1: Client -> Server)
        v
[Vulnerable Web App (AST-02)]
        |
        |  SQL Queries (Trust Boundary 2: App -> Database)
        v
[Local Lab Database (AST-03)]


```

---

## 3. STRIDE Threat Model

| Category | Threat / Abuse Case | Affected Asset | Risk Level | Ranked Mitigation |
| :--- | :--- | :--- | :--- | :--- |
| **Spoofing** | Attacker uses default/weak credentials or stolen session tokens to impersonate an admin. | `AST-02` | High | Enforce strong unique passwords, MFA, and secure `HttpOnly` session cookies. |
| **Tampering** | SQL Injection or modified HTTP requests alter database records or prices. | `AST-02`, `AST-03` | High | Use parameterized queries (prepared statements) and strict server-side input validation. |
| **Repudiation** | Actions performed during testing or by a user cannot be traced later. | `AST-02` | Medium | Enable structured, timestamped logging of auth events and admin actions. |
| **Information Disclosure** | Verbose error messages or exposed backups leak stack traces and test data. | `AST-02`, `AST-03` | High | Disable debug mode in production, return generic errors, and encrypt sensitive fields. |
| **Denial of Service** | Heavy automated fuzzing or unthrottled requests exhaust local CPU/memory. | `AST-02` | Medium | Add rate limiting and cap scanner thread counts during lab tests. |
| **Elevation of Privilege** | Standard user accesses admin endpoints directly (Broken Access Control / IDOR). | `AST-02` | Critical | Enforce role-based access control (RBAC) checks on every server endpoint. |

---

## 4. Rules of Engagement (RoE)
* **Test Windows:** Self-paced sessions between Dec 21, 2026 – Jan 20, 2027 (isolated local environment only).
* **Evidence Handling:** All screenshots, scan outputs, and logs are saved locally and sanitized (no real credentials or personal IPs) before uploading to GitHub.
* **Escalation:** Since all targets are local lab VMs, no external incident escalation is required; any unexpected host-network exposure triggers immediate shutdown.
* **Stop Conditions:** Testing stops immediately if:
  1. Traffic accidentally leaves the host-only subnet.
  2. The host laptop experiences instability or runaway resource usage.
  3. Any non-target system is detected on the scan range.