# Anti-forensics technique: file wiping

## Concept
File wiping attempts to make deleted content unrecoverable by overwriting storage locations. On modern SSDs, wear levelling, TRIM, encryption, and controller behaviour can complicate assumptions about overwrite success.

## Simulated detection discussion
The repository does not perform destructive wiping. The synthetic disk image includes a known marker so the student can demonstrate byte searching and hash verification safely. A missing marker in a real image would not, by itself, prove wiping: it may never have existed, may be outside the acquired area, or may be inaccessible due to encryption or acquisition limitations.

## Countermeasures
- Acquire promptly under authorization and preserve the original.
- Use a validated acquisition method and write blocker where applicable.
- Record device type, file system, TRIM status if known, encryption state, and acquisition errors.
- Compare file-system metadata, logs, backups, cloud copies (with authority), and independent sources.
- Preserve hashes and a complete chain-of-custody record.
