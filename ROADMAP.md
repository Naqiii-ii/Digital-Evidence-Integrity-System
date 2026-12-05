
# DEIS - Project Roadmap

## Development Plan

The Digital Evidence Integrity System (DEIS) will be developed incrementally through six development phases, each containing specific milestones and deliverables.

## Phase 1 - Project Foundation

**Status: Completed**

### Milestones

- M1: Project structure and environment setup.
- M2: Flask application and SQLite database.
- M3: SHA-256 hashing implementation.
- M4: AES-256-GCM encryption module.
- M5: RSA digital signature module.
- M6: Evidence upload and basic integrity verification.
- M7: Initial testing, documentation, and Git setup.

**Deliverable:**

A functional web application with evidence upload, SHA-256 hashing, basic encryption, digital signatures, and integrity verification.

## Phase 2 - Advanced Cryptographic Integration

**Status: In Progress**

### Milestones

- M8: Integrate AES-256-GCM encryption into the evidence upload workflow. (COMPLETED)
- M9: Implement secure encryption key management.
- M10: Harden RSA digital signature generation and integration.
- M11: Strengthen digital signature verification and authenticity checks.
- M12: Perform complete encryption, decryption, signing, and verification workflow testing.

**M8 Achievements:**

- Integrated AES-256-GCM into evidence uploads.
- Implemented in-memory data hashing.
- Stored encrypted evidence on disk.
- Preserved the AES nonce with encrypted data.
- Implemented in-memory evidence decryption.
- Verified decrypted evidence using SHA-256.
- Verified RSA digital signatures.
- Added AES encryption and tampering tests.

**Deliverable:**

An integrated cryptographic workflow that encrypts evidence and verifies its integrity and authenticity.

## Phase 3 - Evidence Management

**Status: Planned**

### Milestones

- M13: Improve evidence records and metadata management.
- M14: Implement controlled evidence download and decryption.
- M15: Add evidence search and filtering.
- M16: Improve file validation and error handling.

**Deliverable:**

A more complete digital evidence management workflow.

## Phase 4 - Access Control and Audit Trail

**Status: Planned**

### Milestones

- M17: Implement user authentication.
- M18: Implement role-based access control.
- M19: Add evidence activity and audit logs.
- M20: Implement chain-of-custody record tracking.

**Deliverable:**

Controlled access to evidence and traceable evidence handling.

## Phase 5 - Testing and Security Review

**Status: Planned**

### Milestones

- M21: Perform unit testing of security modules.
- M22: Perform application integration testing.
- M23: Test file modification and integrity detection.
- M24: Perform input validation and security review.
- M25: Fix identified bugs and security issues.

**Deliverable:**

A tested and security-reviewed academic application.

## Phase 6 - Documentation and Final Release

**Status: Planned**

### Milestones

- M26: Complete README documentation.
- M27: Add application screenshots.
- M28: Document installation and application usage.
- M29: Prepare the final project report.
- M30: Prepare the final GitHub release.

**Deliverable:**

A fully documented DEIS project ready for academic demonstration.

---

## Development Workflow

Each milestone will follow this development process:

1. Understand the milestone requirements.
2. Implement the required functionality.
3. Run relevant tests.
4. Identify and fix errors.
5. Update project documentation.
6. Commit and push verified changes to GitHub.

## Version Control Strategy

- Maintain the main branch for stable project versions.
- Create separate branches for individual milestones.
- Use meaningful commit messages.
- Test changes before merging them into the main branch.
- Maintain a history of project development on GitHub.

## Important Notes

- Milestones may be adjusted as development progresses.
- A milestone is considered complete only after implementation and successful testing.
- Planned features must not be marked as completed before verification.
- Encryption keys, private keys, databases, and actual evidence files must not be committed to the public repository.

---

## Project Progress Summary

| Phase | Description | Status |
|---|---|---|
| Phase 1 | Project Foundation | Completed |
| Phase 2 | Advanced Cryptographic Integration | In Progress |
| Phase 3 | Evidence Management | Planned |
| Phase 4 | Access Control and Audit Trail | Planned |
| Phase 5 | Testing and Security Review | Planned |
| Phase 6 | Documentation and Final Release | Planned |

**Current Progress: Phase 1 Completed, Phase 2 In Progress.**
