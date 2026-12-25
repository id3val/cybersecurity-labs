

\# RabTech Task 05: Cryptography, Key Management \& Secure Auth



\## Overview

Implemented core cryptographic controls in Python (`crypto\_lab.py`):

1\. \*\*AES-256-GCM:\*\* Authenticated symmetric encryption using a random 96-bit nonce/IV and AAD.

2\. \*\*RSA-2048 + PSS:\*\* Asymmetric key pair generation and digital signature verification (SHA-256).

3\. \*\*bcrypt (Work Factor 12):\*\* Salted, adaptive password hashing.

4\. \*\*HMAC-SHA256:\*\* Keyed-hash message authentication code for integrity verification.



\## How to Run

&#x20;   pip install cryptography bcrypt

&#x20;   python3 crypto\_lab.py



\## Proof of Execution

!\[Terminal Output](output.png)



\## Best Practices: Secret \& Key Storage and Rotation

\- \*\*Never hardcode secrets:\*\* Store keys in environment variables, `.env` files (in `.gitignore`), or a secrets manager (AWS Secrets Manager, HashiCorp Vault, Azure Key Vault).

\- \*\*Least privilege:\*\* Restrict key access only to services and roles that need it.

\- \*\*Unique nonces/IVs:\*\* Never reuse a nonce/IV with the same AES-GCM key.

\- \*\*Key rotation:\*\* Rotate keys on a schedule (e.g., every 90–180 days) and immediately after any suspected compromise.

\- \*\*Secure password storage:\*\* Use `Argon2id` or `bcrypt` with unique per-user salts—never plain SHA-256 or MD5.

\- \*\*Audit logging:\*\* Log key access and rotation events without logging raw secret values.


