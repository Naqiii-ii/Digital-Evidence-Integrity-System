from security.encryption import generate_key, encrypt_file, decrypt_file

key = generate_key()

nonce, encrypted_data = encrypt_file("sample.txt", key)

with open("encrypted.bin", "wb") as file:
    file.write(encrypted_data)

decrypt_file(nonce, encrypted_data, key, "decrypted.txt")

print("Encryption: Successful")
print("Decryption: Successful")

with open("sample.txt", "rb") as original:
    with open("decrypted.txt", "rb") as decrypted:
        print("Files Match:", original.read() == decrypted.read())
