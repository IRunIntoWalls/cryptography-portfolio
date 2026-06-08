# Secure Communication Toolkit

A hybrid encryption and digital signature toolkit built in Python as part of a cryptography unit at Curtin University. Demonstrates how RSA and AES are combined in practice — RSA alone is too slow for bulk data, so AES handles the data and RSA secures the key.

## What it does

- Generates a 2048-bit RSA key pair saved as PEM files
- Encrypts a file using AES-256-CBC, then wraps the AES key with RSA-OAEP
- Decrypts the file by recovering the AES key with the RSA private key
- Signs a file using RSA-PSS with SHA-256
- Verifies the signature to confirm authenticity and detect tampering

## Usage

```bash
pip install cryptography
python secure_toolkit.py
```

Running `main()` exercises the full pipeline against a sample message:

1. Generates `private.pem` and `public.pem`
2. Encrypts `confidential_message.txt` → `secure_message.enc`
3. Decrypts `secure_message.enc` and prints the plaintext
4. Signs `confidential_message.txt` → `digital_signature.sig`
5. Verifies the signature and reports the result

## Encryption format

The `.enc` output file contains three Base64-encoded lines:

```
<RSA-encrypted AES key>
<AES IV>
<AES-CBC ciphertext>
```

## Requirements

```
cryptography
```

Install with:

```bash
pip install cryptography
```

## Notes

This toolkit uses production-grade primitives (RSA-OAEP, AES-256-CBC, RSA-PSS) from the Python `cryptography` library. It is intended as an educational demonstration of hybrid encryption architecture, not a production secure messaging system.
