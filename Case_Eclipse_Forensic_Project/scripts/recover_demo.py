\
#!/usr/bin/env python3
"""Rebuild the provided classroom recovery set from the original samples."""
from pathlib import Path
import shutil, zipfile
src=Path("evidence/original")
dst=Path("evidence/recovered")
dst.mkdir(parents=True,exist_ok=True)
for name in ("deleted_message_recovered.txt","renamed_document.dat","compressed_evidence.zip"):
    shutil.copy2(src/name,dst/name)
with zipfile.ZipFile(src/"compressed_evidence.zip") as z:
    z.extractall(dst/"archive_extracted")
print("Synthetic recovery set prepared at", dst)
