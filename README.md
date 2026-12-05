# Digital Evidence Integrity System (DEIS)

**Secure Digital Evidence Management**

DEIS is a Python-based web application designed to protect digital evidence using cryptographic security techniques. It provides evidence encryption, digital signatures, secure key management, and integrity verification.

---

## Project Overview

The Digital Evidence Integrity System (DEIS) aims to provide a secure way to upload, encrypt, store, and verify digital evidence while maintaining its integrity and authenticity.

## Key Features

- **SHA-256 Hashing:** Generates unique cryptographic fingerprints for evidence files.
- **AES-256-GCM Encryption:** Provides authenticated encryption for digital evidence.
- **RSA Digital Signatures:** Supports evidence authenticity and integrity verification.
- **Evidence Integrity Verification:** Detects modifications to stored evidence.
- **Secure Key Management:** Uses a password-protected encrypted key vault.
- **Cross-Platform Credential Storage:** Integrates with operating system keyring services.
- **SQLite Database:** Stores evidence metadata and verification records.
- **Flask Web Interface:** Provides an interface for evidence upload and verification.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Web Framework | Flask |
| Database | SQLite |
| Frontend | HTML, CSS |
| Cryptographic Libraries | Python Cryptography |
| Key Management | Python Keyring |
| Password-Based Key Derivation | Scrypt |
| Version Control | Git and GitHub |
| Development Environment | VS Code |

## Tested Platforms

- Windows 11
- Kali Linux

---

## Security Algorithms

- SHA-256
- AES-256-GCM
- RSA-PSS with SHA-256
- Scrypt for password-based key derivation

---

## Secure Key Management (M9)

DEIS implements a password-protected encrypted key vault to protect sensitive cryptographic keys.

### Security Components

- AES-256-GCM protects stored cryptographic keys.
- Scrypt derives the vault encryption key from the master password.
- Python Keyring integrates with Windows Credential Manager.
- Kali Linux uses the SecretService keyring backend.
- AES keys and RSA private keys are stored inside the encrypted vault.
- RSA public keys are maintained separately.
- Existing cryptographic keys are preserved during migration.
- Wrong-password and vault-tampering detection are implemented.

### Testing Results

- Key vault creation and migration tests: 6/6 passed.
- Existing vault reuse tests passed.
- Wrong-password rejection tests passed.
- Vault tampering detection tests passed.
- Existing evidence verification after migration passed.
- Fresh vault creation and unlocking tested on both platforms.
- Evidence upload and verification tested on both platforms.

### Platform Compatibility

| Platform | Keyring Backend | Status |
|---|---|---|
| Windows 11 | WinVaultKeyring | Tested |
| Kali Linux | SecretService | Tested |

---

## Project Documentation

- [Project Proposal](PROJECT_PROPOSAL.md)
- [Development Roadmap](ROADMAP.md)

---

## Development Phases

| Phase | Description | Status |
|---|---|---|
| 1 | Project Foundation | Completed |
| 2 | Advanced Cryptographic Integration and Key Management | In Progress |
| 3 | Evidence Management | Planned |
| 4 | User Authentication and Audit Trail | Planned |
| 5 | Testing and Security Review | Planned |
| 6 | Documentation and Final Release | Planned |

## Current Development Progress

- **M1–M7:** Project Foundation completed.
- **M8:** AES-256-GCM Evidence Encryption — completed and merged into master.
- **M9:** Secure Key Management — implementation and Windows/Kali Linux testing completed; GitHub Pull Request #2 awaiting review and merge.
- **M10–M30:** Planned.

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Naqiii-ii/Digital-Evidence-Integrity-System.git
cd Digital-Evidence-Integrity-System
```

### 2. Create a Virtual Environment

**Windows:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**Kali Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Credential Storage

Configure the operating system keyring and provision the DEIS master password before initializing the encrypted key vault.

The keyring service must be available to the application.

### 5. Run the Application

```bash
python run.py
```

Open the application locally:

```text
http://127.0.0.1:5000
```

---

## Security and Sensitive Files

The project uses `.gitignore` to exclude sensitive files and local application data.

The following items must not be committed to the public repository:

- Master passwords.
- AES encryption keys.
- RSA private keys.
- Encrypted key vaults.
- Local database and evidence files.
- Private cryptographic backups.

The application is intended for local academic demonstration. Production deployment requires additional security review and operational controls.

---

## Development Workflow

Each milestone follows this workflow:

1. Understand the milestone requirements.
2. Implement the required functionality.
3. Run relevant tests.
4. Fix identified issues.
5. Update project documentation.
6. Commit changes to a dedicated Git branch.
7. Push the branch to GitHub.
8. Create and review a Pull Request.
9. Merge verified changes into the master branch.

---

## Academic Project

DEIS is an academic software project developed to demonstrate digital evidence protection through cryptographic encryption, hashing, digital signatures, and secure key management.

**Project Goal:** To develop a secure, reliable, and user-friendly digital evidence management system that supports evidence integrity verification and authenticity protection.