# Digital Evidence Integrity System (DEIS)

**Secure Digital Evidence Management**

DEIS is a Python-based web application designed to protect digital evidence using cryptographic security techniques.

## Key Features

- SHA-256 Hashing
- AES-256-GCM Encryption
- RSA Digital Signatures
- Evidence Integrity Verification
- SQLite Database
- Flask Web Interface

## Technology Stack

- Python
- Flask
- SQLite
- HTML/CSS
- Cryptography
- Git and GitHub
- VS Code
- Kali Linux

## Project Documentation

- [Project Proposal](PROJECT_PROPOSAL.md)
- [Development Roadmap](ROADMAP.md)

## Development Phases

| Phase | Description | Status |
|---|---|---|
| 1 | Project Foundation | Completed |
| 2 | Advanced Cryptographic Integration | Planned |
| 3 | Evidence Management | Planned |
| 4 | Access Control and Audit Trail | Planned |
| 5 | Testing and Security Review | Planned |
| 6 | Documentation and Final Release | Planned |

## Security Algorithms

- SHA-256
- AES-256-GCM
- RSA-PSS with SHA-256


## Secure Key Management (M9)

DEIS uses a password-protected encrypted key vault.

### Security Components

- AES-256-GCM protects stored cryptographic keys.
- Scrypt derives the vault encryption key from the master password.
- Python keyring integrates with Windows Credential Manager.
- RSA private keys are stored inside the encrypted vault.
- Existing cryptographic keys are preserved during migration.

### Testing

- Key vault creation and migration tests.
- Existing vault reuse tests.
- Wrong-password rejection tests.
- Vault tampering detection tests.
- Evidence verification after key migration.

## Academic Project

This project is an academic prototype intended for local demonstration.