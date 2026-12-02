\
#!/usr/bin/env python3
"""Calculate SHA-256 hashes and verify a copied evidence image."""
import argparse, hashlib
from pathlib import Path

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("source", help="Original evidence file")
    p.add_argument("copy", help="Acquired/copy file")
    args = p.parse_args()
    source, copy = Path(args.source), Path(args.copy)
    hs, hc = sha256(source), sha256(copy)
    print(f"SOURCE  {source}  SHA256={hs}")
    print(f"COPY    {copy}  SHA256={hc}")
    print("INTEGRITY:", "PASS" if hs == hc else "FAIL")
    raise SystemExit(0 if hs == hc else 1)

if __name__ == "__main__":
    main()
