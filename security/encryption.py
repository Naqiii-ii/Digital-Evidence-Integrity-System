import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def generate_key():
    return AESGCM.generate_key(bit_length=256)

def encrypt_file(file_path, key):
    aes = AESGCM(key)
    nonce = os.urandom(12)

    with open(file_path, "rb") as file:
        data = file.read()

    encrypted_data = aes.encrypt(nonce, data, None)

    return nonce, encrypted_data

def decrypt_file(nonce, encrypted_data, key, output_path):
    aes = AESGCM(key)
    decrypted_data = aes.decrypt(nonce, encrypted_data, None)

    with open(output_path, "wb") as file:
        file.write(decrypted_data)
