# Security audit: aio-libs/aiohttp

Date: 2026-12-18 | Auditor: [mutsuumii](https://github.com/mutsuumii)

## Summary

Found 18 issue(s): 12 critical, 4 high, 2 medium.

## Findings

### 1. [HIGH] Hardcoded credentials

**CWE-798** | `examples/token_refresh_middleware.py` line 267

Credentials hardcoded in source. Anyone with repo access can extract them.

```
refresh_token="demo_refresh_token_12345",
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 2. [HIGH] Hardcoded credentials

**CWE-798** | `examples/fake_server.py` line 99

Credentials hardcoded in source. Anyone with repo access can extract them.

```
token = "ER34gsSGGS34XCBKd7u"
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 3. [MEDIUM] Weak hash for security use

**CWE-328** | `tests/test_client_ws.py` line 320

MD5/SHA-1 used for passwords or tokens. Both are broken for this purpose.

```
hashlib.sha1(base64.b64encode(base64.b64decode(key)) + WS_KEY).digest()
```

**Fix:** Use bcrypt, scrypt, or argon2 for passwords. SHA-256+ for integrity checks.
---

### 4. [HIGH] Path traversal via unsanitized input

**CWE-22** | `tests/test_helpers.py` line 136

File path built from user input. Attacker reads/writes arbitrary files using ../ sequences.

```
with file_path.open("w+b") as fp:
```

**Fix:** Use os.path.realpath() and verify result starts with the expected base directory.
---

### 5. [MEDIUM] Weak hash for security use

**CWE-328** | `aiohttp/web_ws.py` line 323

MD5/SHA-1 used for passwords or tokens. Both are broken for this purpose.

```
hashlib.sha1(key.encode() + WS_KEY).digest()
```

**Fix:** Use bcrypt, scrypt, or argon2 for passwords. SHA-256+ for integrity checks.
---

### 6. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_client_exceptions.py` line 42

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
err2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 7. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_client_exceptions.py` line 59

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
err2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 8. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_client_exceptions.py` line 128

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
err2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 9. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_client_exceptions.py` line 186

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
err2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 10. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_client_exceptions.py` line 252

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
err2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 11. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_client_exceptions.py` line 289

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
err2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 12. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_client_exceptions.py` line 316

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
err2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 13. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_web_exceptions.py` line 209

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
resp2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 14. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_web_exceptions.py` line 262

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
resp2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 15. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_web_exceptions.py` line 319

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
resp2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 16. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_web_exceptions.py` line 347

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
resp2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 17. [CRITICAL] Insecure deserialization

**CWE-502** | `tests/test_web_exceptions.py` line 414

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
resp2 = pickle.loads(pickled)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 18. [HIGH] Hardcoded credentials

**CWE-798** | `tests/test_web_request.py` line 633

Credentials hardcoded in source. Anyone with repo access can extract them.

```
headers = CIMultiDict(COOKIE='token="abc123"; Path=/; Secure; HttpOnly')
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---
