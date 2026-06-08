# DES Encryption Tool

A from-scratch implementation of the Data Encryption Standard (DES) in Python, built as part of a cryptography unit at Curtin University.

## What it does

Encrypts and decrypts plaintext files using full 16-round DES. The implementation covers the complete algorithm without relying on any cryptography libraries:

- Initial and inverse permutations (IP / IP⁻¹)
- Key schedule: PC-1, PC-2, and the 16-round shift schedule producing 48-bit subkeys
- Feistel rounds: expansion (E), XOR with subkey, S-Box substitution, P-Box permutation
- PKCS#7 padding on both key and plaintext blocks
- Ciphertext output as uppercase hex; decryption reads hex back to plaintext

## Usage

```bash
python DES_Encryption.py
```

You will be prompted to choose encrypt or decrypt, provide a filename, and enter a key. The result is printed to the terminal and saved to `result.txt`.

**Encrypt:**
```
--- DES Cryptography Tool 2026 ---
Would you like to (E)ncrypt or (D)ecrypt? E
Enter the filename (e.g., message.txt): message.txt
Please enter a key of any length: mysecret
```

**Decrypt:**
```
Would you like to (E)ncrypt or (D)ecrypt? D
Enter the filename (e.g., message.txt): result.txt
Please enter a key of any length: mysecret
```

## Requirements

- Python 3.x
- No external dependencies

## Notes

This is an educational implementation. DES is considered cryptographically broken and should not be used to protect real data. For production use, prefer AES-256.
