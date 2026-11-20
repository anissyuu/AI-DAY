"""AES-256-GCM helpers for locking each doll with the previous stage's key.

A decrypted stage payload always starts with MAGIC so a solver can verify a
candidate key is correct (right key -> valid GCM tag AND magic prefix).
"""
import os
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

MAGIC = b"RUSDOLL1"  # prepended to every plaintext payload before encryption


def key_from_hex(hexstr):
    """64 hex chars -> 32-byte AES-256 key."""
    b = bytes.fromhex(hexstr.strip())
    if len(b) != 32:
        raise ValueError(f"expected 32 bytes, got {len(b)}")
    return b


def key_from_passphrase(passphrase):
    """Arbitrary string -> 32-byte key via SHA-256 (used by stages that yield text)."""
    return hashlib.sha256(passphrase.encode()).digest()


def encrypt(key, plaintext, out_path):
    aes = AESGCM(key)
    nonce = os.urandom(12)
    blob = nonce + aes.encrypt(nonce, MAGIC + plaintext, None)
    with open(out_path, "wb") as f:
        f.write(blob)
    return out_path


def decrypt(key, in_path):
    """Returns plaintext bytes (magic stripped) or raises on wrong key."""
    with open(in_path, "rb") as f:
        blob = f.read()
    nonce, ct = blob[:12], blob[12:]
    pt = AESGCM(key).decrypt(nonce, ct, None)  # raises InvalidTag on wrong key
    if not pt.startswith(MAGIC):
        raise ValueError("magic mismatch")
    return pt[len(MAGIC):]


def try_key(key, in_path):
    """Non-throwing check: returns plaintext bytes or None."""
    try:
        return decrypt(key, in_path)
    except Exception:
        return None
