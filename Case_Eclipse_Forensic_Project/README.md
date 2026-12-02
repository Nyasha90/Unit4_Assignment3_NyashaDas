# Case Eclipse — Digital Forensics Capstone (Simulation)

> **Important authenticity note:** This repository is a classroom simulation. All files, SIM records, timestamps, communications, and the disk-image marker are synthetic. No physical laptop or SIM card was acquired, no real deleted data was recovered, and FTK Imager / Autopsy / MOBILedit were not actually run. Replace the sample results with your own lab screenshots and tool output if your instructor requires live tool execution.

## Case objective
Demonstrate a defensible workflow for disk imaging, hash verification, SIM/mobile evidence review, file recovery documentation, tool evaluation, anti-forensics awareness, and an expert-style report.

## Repository map
- `evidence/original/` — synthetic source files for the exercise.
- `evidence/acquired/` — small, deliberately constructed demo image (not a physical disk image).
- `evidence/recovered/` — sample recovered-file set.
- `evidence/simulated_sim/` — five synthetic SIM-style records in CSV.
- `scripts/` — SHA-256 verification, ledger generation, recovery preparation, and marker inspection.
- `reports/` — final report and evidence ledger.
- `tool_evaluation/` — tool comparison and anti-forensics notes.
- `logs/` — sample command output.
- `screenshots/` — add your own screenshots here.
- `.github/workflows/` — basic repository validation workflow.

## Requirements
- Python 3.9+
- Optional: FTK Imager, Autopsy, MOBILedit/SIM tool for a real lab demonstration (availability/licensing varies).

## Run the demonstration
From the repository root:

```bash
python scripts/hash_verify.py evidence/original/system_notes.txt evidence/original/system_notes.txt
python scripts/slack_demo.py
python scripts/recover_demo.py
python scripts/evidence_ledger.py
```

To verify the supplied demo image against a byte-for-byte copy, create one and run:

```bash
cp evidence/acquired/case_eclipse_demo.img evidence/acquired/case_eclipse_demo_copy.img
python scripts/hash_verify.py evidence/acquired/case_eclipse_demo.img evidence/acquired/case_eclipse_demo_copy.img
```

## Suggested real-tool workflow
1. Obtain written authorization and document device custody.
2. Use a hardware write blocker where appropriate; acquire a forensic image with FTK Imager or `dd` in a controlled lab.
3. Hash the source and image using SHA-256; preserve logs and examiner details.
4. Load a verified image into Autopsy; inspect deleted files, unallocated space, and file-system slack where supported.
5. For SIM evidence, use a compatible reader/tool and document device compatibility, extraction mode, and limitations. Never experiment on a live personal SIM.
6. Export recovered files read-only, calculate hashes, and complete the evidence ledger.
7. Capture screenshots showing tool name/version, case identifier, and relevant result without exposing personal data.

## Evidence integrity
Never edit the original evidence. Work from verified forensic copies. Record date/time in UTC, tool version, examiner, acquisition method, hash algorithm, and any errors. A matching hash supports bit-for-bit integrity of the compared files; it does not prove that the source itself is authentic.

## Legal and ethical limits
Only examine devices and accounts with valid consent or legal authority. Follow applicable institutional policy and Indian law, including relevant evidence and data-protection requirements. This educational project is not legal advice or a certification of admissibility.

## Authorship declaration
This repository contains generated synthetic teaching artefacts and scripts. The student should review, understand, run, and adapt the work; add their own screenshots and document any actual tool use accurately before submission.
