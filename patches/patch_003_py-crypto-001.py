# Weak hash for security use
# CWE-328 | Severity: MEDIUM
# File: tests/test_client_ws.py line 320

**Risk:** MD5/SHA-1 used for passwords or tokens. Both are broken for this purpose.

**Fix:** Use bcrypt, scrypt, or argon2 for passwords. SHA-256+ for integrity checks.
