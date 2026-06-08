from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding as sym_padding
from cryptography.exceptions import InvalidSignature
import os
import base64

def generate_keys():
    """Generates a 2048-bit RSA key pair and saves them as PEM files."""
    ## RSA generates two mathematically linked keys: Public (to encrypt/verify) and Private (to decrypt/sign)
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )

    ## Serialize private key to PEM format 
    with open("private.pem", "wb") as f:
        f.write(private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        ))

    public_key = private_key.public_key()

    ## Serialize public key to PEM format
    with open("public.pem", "wb") as f:
        f.write(public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ))

    print("Keys saved to private.pem and public.pem")

def encrypt_document(input_file, public_key_file, output_file):
    """Encrypts a file using Hybrid Encryption: AES for data, RSA for the AES key."""
    with open(public_key_file, "rb") as f:
        public_key = serialization.load_pem_public_key(f.read())

    with open(input_file, "rb") as f:
        plaintext = f.read()

    ## 1. Generate a random AES-256 key and Initialization Vector (IV)
    aes_key = os.urandom(32)
    iv = os.urandom(16)

    ## 2. Pad the plaintext 
    padder = sym_padding.PKCS7(128).padder()
    padded_plaintext = padder.update(plaintext) + padder.finalize()

    ## 3. Encrypt the data using AES-CBC
    cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv))
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_plaintext) + encryptor.finalize()

    ## 4. Encrypt the AES key with RSA
    encrypted_aes_key = public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    ## 5. Write the encrypted key, IV, and ciphertext to the file 
    with open(output_file, "wb") as f:
        f.write(base64.b64encode(encrypted_aes_key) + b"\n")
        f.write(base64.b64encode(iv) + b"\n")
        f.write(base64.b64encode(ciphertext) + b"\n")

    print(f"Encrypted output saved to {output_file}")

def decrypt_document(encrypted_file, private_key_file):
    """Decrypts a file by first recovering the AES key with RSA, then decrypting the data."""
    with open(private_key_file, "rb") as f:
        private_key = serialization.load_pem_private_key(f.read(), password=None)

    ## Read and decode the three components of the encrypted file
    with open(encrypted_file, "rb") as f:
        encrypted_aes_key = base64.b64decode(f.readline().strip())
        iv = base64.b64decode(f.readline().strip())
        ciphertext = base64.b64decode(f.readline().strip())

    ## 1. Decrypt the AES key using the RSA Private Key
    aes_key = private_key.decrypt(
        encrypted_aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    ## 2. Decrypt the ciphertext using the recovered AES key
    cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv))
    decryptor = cipher.decryptor()
    padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()

    ## 3. Remove the PKCS7 padding
    unpadder = sym_padding.PKCS7(128).unpadder()
    plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()

    print(plaintext.decode("utf-8"))

def sign_document(input_file, private_key_file, signature_file):
    """Creates a digital signature to prove authenticity and integrity."""
    with open(private_key_file, "rb") as f:
        private_key = serialization.load_pem_private_key(f.read(), password=None)

    with open(input_file, "rb") as f:
        message = f.read()

    ## Signs a SHA-256 hash of the message using the private key
    signature = private_key.sign(
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    with open(signature_file, "wb") as f:
        f.write(signature)

    print(f"Signature saved to {signature_file}")

def verify_signature(input_file, signature_file, public_key_file):
    """Verifies that the file was signed by the owner of the public key."""
    with open(public_key_file, "rb") as f:
        public_key = serialization.load_pem_public_key(f.read())

    with open(input_file, "rb") as f:
        message = f.read()

    with open(signature_file, "rb") as f:
        signature = f.read()

    try:
        ## Re-hashes the message and compares it to the decrypted signature
        public_key.verify(
            signature,
            message,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        print("Signature verification successful: document is authentic.")
    except InvalidSignature:
        print("Signature verification failed: document tampered with or wrong key.")

def main():
    with open("confidential_message.txt", "w") as f:
        f.write("This is a secret message for your eyes only.")
        
    generate_keys()
    encrypt_document("confidential_message.txt", "public.pem", "secure_message.enc")
    decrypt_document("secure_message.enc", "private.pem")
    sign_document("confidential_message.txt", "private.pem", "digital_signature.sig")
    verify_signature("confidential_message.txt", "digital_signature.sig", "public.pem")

if __name__ == "__main__":
    main()