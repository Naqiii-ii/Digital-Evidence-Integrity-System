from security.hashing import calculate_file_hash

file_hash = calculate_file_hash("sample.txt")

print("File: sample.txt")
print("SHA-256 Hash:", file_hash)
