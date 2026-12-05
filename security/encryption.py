import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

NONCE_SIZE = 12


def generate_key():
    return AESGCM.generate_key(bit_length=256)


def encrypt_data(data, key):
    aes = AESGCM(key)
    nonce = os.urandom(NONCE_SIZE)
    encrypted_data = aes.encrypt(nonce, data, None)

    return nonce, encrypted_data


def decrypt_data(nonce, encrypted_data, key):
    aes = AESGCM(key)

    return aes.decrypt(nonce, encrypted_data, None)


def encrypt_file(file_path, key):
    with open(file_path, "rb") as file:
        data = file.read()

    return encrypt_data(data, key)


def decrypt_file(nonce, encrypted_data, key, output_path):
    decrypted_data = decrypt_data(nonce, encrypted_data, key)

    with open(output_path, "wb") as file:
                file.write(decrypted_data)