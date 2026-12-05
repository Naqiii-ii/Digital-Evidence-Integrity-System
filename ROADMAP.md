# DEIS – Digital Evidence Integrity System

## Project Roadmap

**Project:** Digital Evidence Integrity System (DEIS)
**Purpose:** Secure Digital Evidence Management
**Development Approach:** Incremental Development
---

# Phase 1 – Project Foundation

**Status: Completed**

### Milestones

- M1: Project structure and development environment setup.
- M2: Flask application and SQLite database integration.
- M3: SHA-256 hashing implementation.
- M4: AES-256-GCM encryption and decryption module.
- M5: RSA digital signature generation and verification module.
- M6: Evidence upload and basic integrity verification.
- M7: Initial testing, project organization, and Git version control.

### Deliverable

A functional Flask application supporting evidence upload, hashing, encryption, digital signatures, and basic integrity verification.

---

# Phase 2 – Advanced Cryptographic Integration and Key Management

**Status: In Progress**

### Milestones

- M8: Integrate AES-256-GCM encryption into the evidence upload and verification workflow. (COMPLETED)
- M9: Implement secure encryption key management and password-protected key storage. (IN PROGRESS)
- M10: Implement cross-platform secure secret storage and key recovery.
- M11: Strengthen RSA digital signature management and verification.
- M12: Perform complete cryptographic workflow integration and regression testing.

### M8 Achievements

- Integrated AES-256-GCM into evidence uploads.
- Implemented in-memory SHA-256 hashing.
- Stored encrypted evidence with its nonce.
- Implemented in-memory evidence decryption.
- Integrated RSA digital signatures into evidence uploads.
- Implemented SHA-256 and RSA signature verification.
- Added AES encryption and tampering detection tests.

### M9 Achievements

- Implemented automatic AES and RSA key initialization.
- Added centralized key management.
- Implemented a password-protected encrypted key vault.
- Used Scrypt for password-based key derivation.
- Implemented existing key migration and persistence.
- Integrated Windows Credential Manager through Python keyring.
- Removed plaintext AES and RSA private key files from active storage.
- Added wrong-password and vault-tampering detection.
- Added six automated key vault tests.
- Verified existing evidence after key migration.

### Deliverable

A secure cryptographic infrastructure with encrypted key storage, persistent key management, digital signatures, and automated evidence verification.

---

# Phase 3 – Evidence Management

**Status: Planned**

### Milestones

- M13: Improve evidence records and metadata management.
- M14: Implement controlled evidence download and decryption.
- M15: Implement evidence search, filtering, and sorting.
- M16: Improve file validation, upload restrictions, and error handling.

### Deliverable

A complete evidence management interface supporting organized evidence records and controlled access to stored evidence.

---

# Phase 4 – User Authentication and Audit Trail

**Status: Planned**

### Milestones

- M17: Implement secure user registration and authentication.
- M18: Implement role-based access control (RBAC).
- M19: Implement evidence activity monitoring and audit logs.
- M20: Implement chain-of-custody tracking for digital evidence.

### Deliverable

An access-controlled evidence management system with traceable user activities and evidence handling records.

---

# Phase 5 – Testing and Security Review

**Status: Planned**

### Milestones

- M21: Develop comprehensive unit tests for all security modules.
- M22: Perform application integration and end-to-end testing.
- M23: Implement evidence modification and tampering detection tests.
- M24: Perform input validation, file handling, and security reviews.
- M25: Fix identified bugs and improve application security.

### Deliverable

A thoroughly tested application with verified cryptographic functionality, reliable evidence handling, and improved security controls.

---

# Phase 6 – Documentation and Final Release

**Status: Planned**

### Milestones

- M26: Complete project README and technical documentation.
- M27: Add application screenshots and demonstration materials.
- M28: Document installation, configuration, and usage on Windows and Kali Linux.
- M29: Prepare the final academic project report and presentation.
- M30: Prepare the final GitHub release.

### Deliverable

A fully documented Digital Evidence Integrity System ready for academic demonstration and project submission.

---

# Development Workflow

Each milestone will follow this development process:

1. Understand the milestone requirements.
2. Inspect the existing project architecture.
3. Implement the required functionality.
4. Run relevant unit and integration tests.
5. Fix errors and verify functionality.
6. Update project documentation.
7. Commit changes to a dedicated Git branch.
8. Push changes to GitHub.
9. Create and review a Pull Request.
10. Merge verified changes into the master branch.

---

# Version Control Strategy

- Maintain `master` as the stable project branch.
- Create a dedicated branch for each milestone.
- Use meaningful commit messages.
- Never commit passwords, private keys, encryption keys, or actual evidence files.
- Keep sensitive configuration and cryptographic backups outside the public repository.
- Merge milestone branches through reviewed Pull Requests.

---

# Security Principles

DEIS development will follow these security principles:

- Use established cryptographic libraries instead of implementing cryptographic algorithms from scratch.
- Protect digital evidence using authenticated encryption.
- Maintain evidence integrity through SHA-256 hashing.
- Use RSA digital signatures to support authenticity verification.
- Protect private cryptographic keys through secure key management.
- Prevent accidental exposure of sensitive files and credentials.
- Maintain reliable evidence records and audit trails.
- Verify application behavior through automated security tests.

---

# Project Progress Summary

| Phase | Description | Status |
|---|---|---|
| Phase 1 | Project Foundation | Completed |
| Phase 2 | Cryptographic Integration and Key Management | In Progress |
| Phase 3 | Evidence Management | Planned |
| Phase 4 | Authentication and Audit Trail | Planned |
| Phase 5 | Testing and Security Review | Planned |
| Phase 6 | Documentation and Final Release | Planned |

## Current Development Status

- M1–M7: Completed.
- M8: Completed and merged into master.
- M9: Implementation and Windows integration tests passed; final review and GitHub merge pending.
- M10–M30: Planned.

**Project Goal:** Develop a secure, reliable, and user-friendly digital evidence management system with cryptographic integrity verification, protected key storage, and traceable evidence handling.

---

*Note: Milestones are considered completed only after implementation, testing, documentation, and verification. Planned features are not treated as completed until they have been successfully implemented.*