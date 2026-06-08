# Classical Cryptanalysis

Two tools for breaking classical substitution ciphers, built as part of a cryptography unit at Curtin University.

## Files

### `Letter_Frequency_Analysis.py`

Performs frequency analysis against an intercepted ciphertext by comparing its letter distribution to standard English frequencies. Produces two matplotlib bar charts — one showing the ciphertext distribution, one overlaying it against English — and derives a substitution mapping ranked by frequency. Outputs a decrypted plaintext preview.

```bash
python Letter_Frequency_Analysis.py
```

Expects a file named `intercepted_message.txt` in the working directory.

### `Affine_Cipher_Brute-Force_Attack.py`

Exhaustively searches all valid affine cipher keys over a 26-character alphabet. An affine cipher encrypts as `y = (ax + b) mod 26`, where `a` must be coprime to 26. The script enumerates all 312 valid `(a, b)` pairs, decrypts the ciphertext under each, and scores the result against common English words and fragments to identify the most likely key.

```bash
python Affine_Cipher_Brute-Force_Attack.py
```

Expects a file named `intercepted_message.txt` in the working directory.

## Requirements

```
matplotlib
```

Install with:

```bash
pip install matplotlib
```

## Notes

These tools are for educational purposes and are only effective against simple monoalphabetic substitution ciphers. Neither approach is applicable to modern encryption.
