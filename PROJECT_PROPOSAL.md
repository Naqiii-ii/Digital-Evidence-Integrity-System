# Digital Evidence Integrity System (DEIS)

## 1. Project Overview
The Digital Evidence Integrity System (DEIS) is a secure digital evidence management application designed to protect digital files and verify their authenticity and integrity.

The system uses cryptographic techniques to ensure that evidence remains protected against unauthorized modification.

## 2. Problem Statement
Digital evidence can be modified, corrupted, or accessed without authorization. Without proper integrity verification, its authenticity may become questionable.

DEIS addresses this problem by providing cryptographic hashing, authenticated encryption, and digital signatures.

## 3. Project Objectives
- Securely upload and store digital evidence.
- Generate SHA-256 hashes for evidence files.
- Encrypt evidence using AES-256-GCM.
- Generate and verify RSA digital signatures.
- Detect unauthorized modifications.
- Maintain evidence records using SQLite.
- Provide a simple web-based interface.

## 4. Scope
The initial scope includes:
- Digital evidence upload.
- Evidence integrity verification.
- Cryptographic encryption and decryption.
- Digital signature generation and verification.
- Evidence record management.

Future scope may include user authentication, role-based access control, audit logs, and evidence chain-of-custody tracking.

## 5. Tools and Technologies

| Tool / Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Evidence metadata database |
| HTML | Web page structure |
| CSS | User interface styling |
| Git | Version control |
| GitHub | Source code hosting |
| VS Code | Development environment |
| Kali Linux | Security testing environment |
| hashlib | SHA-256 hashing |
| cryptography | AES-GCM and RSA operations |

## 6. Security Algorithms

### SHA-256
Generates a 256-bit cryptographic hash to identify changes in evidence files.

### AES-256-GCM
Provides authenticated encryption to protect the confidentiality and integrity of evidence.

### RSA Digital Signatures
Uses public-key cryptography with RSA-PSS and SHA-256 to sign and verify evidence authenticity.

## 7. Development Methodology
The project follows an incremental development approach. Each phase introduces specific functionality, followed by implementation, testing, and documentation.

## 8. Expected Outcomes
- A functional digital evidence management web application.
- Secure evidence encryption.
- Reliable file integrity verification.
- Digital signature generation and verification.
- Organized evidence metadata records.
- Documented and tested security features.

## 9. Project Limitations
The initial version is intended for local demonstration and academic purposes. Production deployment would require stronger key management, authentication, access controls, secure backups, and audit logging.

## 10. References
- NIST FIPS 180-4: Secure Hash Standard.
  https://csrc.nist.gov/pubs/fips/180-4/upd1/final
- NIST FIPS 197: Advanced Encryption Standard.
  https://csrc.nist.gov/pubs/fips/197/final
- NIST SP 800-38D: Galois/Counter Mode.
  https://csrc.nist.gov/pubs/sp/800/38/d/final
- NIST FIPS 186-5: Digital Signature Standard.
  https://csrc.nist.gov/pubs/fips/186-5/final
- Flask Documentation.
  https://flask.palletsprojects.com/
- Python Cryptography Documentation.
  https://cryptography.io/
