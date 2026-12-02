# Tool Evaluation — Case Eclipse

**Evaluation basis:** desk-based comparison of typical capabilities, not a measured benchmark. Exact features depend on version, license, operating system, and evidence type. No tool was executed as part of this synthetic repository.

| Criterion | FTK Imager | Autopsy | MOBILedit (mobile/SIM) |
|---|---|---|---|
| Primary role | Acquisition, preview, hashing, image handling | Open-source digital forensic analysis platform | Mobile-device data extraction/analysis suite |
| Interface | GUI; workflow-oriented acquisition and preview | GUI; case-based analysis | GUI; device-dependent workflows |
| Logging | Acquisition and processing logs/reports | Case reports and ingest/module logs | Extraction reports/logs vary by edition |
| Format support | Common forensic image formats; verify version support | Multiple disk-image and file-system sources; modules extend analysis | Depends on supported handset/SIM, connector, and edition |
| Accuracy | Depends on acquisition method, write-blocking, and source condition | Depends on ingest modules, parsers, and validation | Depends on device/SIM access, encryption, and supported protocols |
| Legal acceptability | Tool output alone does not establish admissibility | Tool output alone does not establish admissibility | Tool output alone does not establish admissibility |
| Best use in this case | Acquire and hash a forensic image | Analyze deleted files, metadata, and unallocated space | Demonstrate mobile/SIM extraction where supported |

## Assessment
For a repeatable classroom workflow, FTK Imager is suitable for acquisition and verification, Autopsy for structured analysis, and a mobile forensic suite for supported mobile evidence. A tool should be validated against known test data, its version recorded, and important findings corroborated independently. Do not claim that any tool recovered data unless the extraction was actually performed and logged.
