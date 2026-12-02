\
#!/usr/bin/env python3
"""Create a CSV inventory of recovered files with hashes and metadata."""
import csv, hashlib, mimetypes, sys
from pathlib import Path
from datetime import datetime, timezone

root = Path(sys.argv[1] if len(sys.argv) > 1 else "evidence/recovered")
out = Path(sys.argv[2] if len(sys.argv) > 2 else "reports/evidence_ledger.csv")
out.parent.mkdir(parents=True, exist_ok=True)

def digest(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(65536),b""): h.update(b)
    return h.hexdigest()

with out.open("w", newline="", encoding="utf-8") as f:
    w=csv.writer(f)
    w.writerow(["evidence_id","relative_path","size_bytes","sha256","detected_mime","modified_utc","status","recovered_by","notes"])
    for i,p in enumerate(sorted(root.rglob("*")),1):
        if p.is_file():
            w.writerow([f"CE-REC-{i:03}",str(p),p.stat().st_size,digest(p),
                        mimetypes.guess_type(p.name)[0] or "unknown",
                        datetime.fromtimestamp(p.stat().st_mtime,timezone.utc).isoformat(),
                        "SIMULATED_RECOVERED","Python inventory script",
                        "Training sample; validate file type/content manually"])
print(f"Wrote {out}")
