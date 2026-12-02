\
#!/usr/bin/env python3
"""Inspect the known synthetic slack-space marker in the demo image."""
from pathlib import Path
import sys
p=Path(sys.argv[1] if len(sys.argv)>1 else "evidence/acquired/case_eclipse_demo.img")
data=p.read_bytes()
marker=b"SLACK_SPACE_DEMO:"
idx=data.find(marker)
if idx < 0:
    print("Marker not found.")
    raise SystemExit(1)
end=data.find(b"\\x00", idx)
print(f"Image: {p}")
print(f"Marker offset: {idx}")
print("Extracted bytes:", data[idx:end].decode("utf-8",errors="replace"))
print("NOTE: This is a deliberately planted synthetic marker, not a real forensic slack-space recovery.")
