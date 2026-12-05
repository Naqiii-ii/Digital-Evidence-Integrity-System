from security.signatures import generate_keys, sign_data, verify_signature

private_key, public_key = generate_keys()

data = b"Digital Evidence Integrity Test"

signature = sign_data(data, private_key)

print("Signature Created: Successful")

valid = verify_signature(data, signature, public_key)
print("Original Data Verified:", valid)

modified_data = b"Modified Digital Evidence"

tampered = verify_signature(modified_data, signature, public_key)
print("Modified Data Verified:", tampered)
