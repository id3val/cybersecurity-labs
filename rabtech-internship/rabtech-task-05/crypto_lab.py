import os, hmac, hashlib, bcrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

print("=== 1. AES-256-GCM ===")
k = AESGCM.generate_key(bit_length=256)
a = AESGCM(k)
n = os.urandom(12)
msg = b"RabTech Task 05 Payload"
ct = a.encrypt(n, msg, b"aad")
print("Nonce    :", n.hex())
print("Cipher   :", ct.hex()[:40] + "...")
print("Decrypted:", a.decrypt(n, ct, b"aad").decode(), "\n")

print("=== 2. RSA-2048 Signature ===")
priv = rsa.generate_private_key(65537, 2048)
pub = priv.public_key()
sig = priv.sign(msg, padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH), hashes.SHA256())
pub.verify(sig, msg, padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH), hashes.SHA256())
print("Sig      :", sig.hex()[:40] + "...")
print("Status   : VALID\n")

print("=== 3. bcrypt Hash ===")
pw = b"Str0ng!Pass#2026"
h = bcrypt.hashpw(pw, bcrypt.gensalt(rounds=12))
print("Hash     :", h.decode())
print("Valid    :", bcrypt.checkpw(pw, h))
print("Wrong    :", bcrypt.checkpw(b"wrong", h), "\n")

print("=== 4. HMAC-SHA256 ===")
print("HMAC     :", hmac.new(os.urandom(32), msg, hashlib.sha256).hexdigest())
python3 crypto_lab.py

