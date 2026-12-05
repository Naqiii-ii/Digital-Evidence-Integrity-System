import unittest

from cryptography.exceptions import InvalidTag

from security.encryption import (
    generate_key,
    encrypt_data,
    decrypt_data
)


class TestAESGCM(unittest.TestCase):

    def test_encryption_and_decryption(self):
        key = generate_key()
        original_data = b"Digital Evidence Integrity System"

        nonce, encrypted_data = encrypt_data(original_data, key)
        decrypted_data = decrypt_data(nonce, encrypted_data, key)

        self.assertEqual(original_data, decrypted_data)

    def test_nonce_is_unique(self):
        key = generate_key()
        data = b"Test Evidence"

        nonce1, _ = encrypt_data(data, key)
        nonce2, _ = encrypt_data(data, key)

        self.assertNotEqual(nonce1, nonce2)

    def test_modified_ciphertext_is_rejected(self):
        key = generate_key()
        data = b"Original Evidence"

        nonce, encrypted_data = encrypt_data(data, key)

        modified_data = bytearray(encrypted_data)
        modified_data[0] ^= 1

        with self.assertRaises(InvalidTag):
            decrypt_data(nonce, bytes(modified_data), key)


if __name__ == "__main__":
    unittest.main(verbosity=2)