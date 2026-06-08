# Cryptography Portfolio

A collection of cryptography implementations and cryptanalysis tools built during my Bachelor of Computing (Cyber Security) at Curtin University. Each project was implemented from scratch or against minimal libraries, with the goal of understanding the underlying mathematics of each algorithm rather than just calling high-level APIs.

## Projects

| Project | Description | Language |
|---|---|---|
| [DES](./des/) | Full 16-round Data Encryption Standard with PKCS#7 padding, implemented from scratch | Python |
| [Classical Cryptanalysis](./classical-cryptanalysis/) | Frequency analysis and affine cipher brute-force against monoalphabetic substitution ciphers | Python |
| [Modular Exponentiation](./modular-exponentiation/) | Left-to-right and right-to-left binary exponentiation with step-by-step traces | Python |
| [Secure Communication Toolkit](./secure-toolkit/) | Hybrid RSA/AES-256-CBC encryption with RSA-PSS digital signatures | Python |

## Topics covered

- Symmetric encryption: DES (Feistel network, S-Boxes, key schedule)
- Classical cryptanalysis: frequency analysis, affine cipher brute-force, substitution mapping
- Public-key cryptography: RSA key generation, OAEP encryption, PSS signatures
- Hybrid encryption: AES session keys wrapped with RSA
- Modular arithmetic: binary exponentiation methods used in RSA and Diffie-Hellman

## Author

Oliver — Bachelor of Computing (Cyber Security), Curtin University, graduating November 2026.
