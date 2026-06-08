# Modular Exponentiation

A side-by-side implementation of two binary modular exponentiation algorithms in Python, built as part of a cryptography unit at Curtin University. Modular exponentiation — computing `base^exp mod m` efficiently — is the core operation underlying RSA and Diffie-Hellman.

## Algorithms

### Left-to-Right (MSB-first)

Scans the binary representation of the exponent from most significant to least significant bit. At each step it squares the running result, then multiplies by the base if the current bit is 1. Requires one squaring and at most one multiplication per bit.

### Right-to-Left (LSB-first)

Scans the exponent from least significant to most significant bit. Maintains a running base power (`base^(2^i) mod m`) and accumulates it into the result whenever the current bit is 1. Equivalent in complexity but processes bits in the opposite direction.

## Usage

```bash
python modular_exponentiation.py
```

The script runs both methods against a hardcoded example (`7^35 mod 53`) and prints a step-by-step trace of each, including which bits trigger multiplication. To change the inputs, edit the `base`, `exp`, and `mod` variables in `main()`.

**Example output:**

```
=================================================================
Left-to-Right Binary Method
=================================================================
Exponent bits (MSB to LSB): 100011

Step   Bit   Operation                                     Result
-----------------------------------------------------------------
1      1     square -> 1, multiply -> 7                   7
2      0     square -> 49                                  49
...

Result: 7^35 mod 53 = 12
```

## Requirements

- Python 3.x  
- No external dependencies
