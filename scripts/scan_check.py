"""Check that live Scan works: photo of a textbook page -> 6 levels.

Usage (from the repo root, Python 3 only, nothing to install):
    python scripts/scan_check.py                         # uses scripts/scan-test-page.png, Hindi
    python scripts/scan_check.py my_photo.jpg mr         # your own photo, Marathi

Prints PASS when the server read the page itself (not the sample page) and every
sentence came back with all 6 levels. Run it before the demo; the free server
sleeps, so the first try can take about a minute.
"""
import json
import os
import mimetypes
import sys
import time
import urllib.request
import uuid
from pathlib import Path

API = os.environ.get("SETU_API", "https://setu-api-bali.onrender.com")
img = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("scan-test-page.png")
lang = sys.argv[2] if len(sys.argv) > 2 else "hi"


def call(path, data=None, headers=None, timeout=150):
    req = urllib.request.Request(API + path, data=data, headers=headers or {})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


print("Waking the server...")
print(" ", call("/health"))
st = call("/students", json.dumps({"name": "Scan check", "language": lang}).encode(),
          {"Content-Type": "application/json"})

boundary = uuid.uuid4().hex
mime = mimetypes.guess_type(img.name)[0] or "image/jpeg"
parts = []
for k, v in (("student_id", st["student_id"]), ("lang", lang)):
    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="image"; filename="{img.name}"\r\n'
             f'Content-Type: {mime}\r\n\r\n'.encode() + img.read_bytes() + b"\r\n")
body = b"".join(parts) + f"--{boundary}--\r\n".encode()

print(f"Scanning {img} ({lang})...")
t = time.time()
out = call("/scan", body, {"Content-Type": f"multipart/form-data; boundary={boundary}"})
secs = time.time() - t

sents = out["sentences"]
for s in sents:
    lv = s["levels"]
    print(f"\n[{s['id']}] terms={s.get('terms')}")
    for k in ("1", "3", "5", "6"):
        print(f"  L{k}: {lv.get(k, '(missing)')}")
full = all(all(lv in s["levels"] and s["levels"][lv] for lv in "123456") for s in sents)
print(f"\n{len(sents)} sentences in {secs:.0f}s, mock={out['mock']}, warning={out['warning']!r}")
if not out["mock"] and sents and full:
    print("PASS: live Scan works")
else:
    print("FAIL: the server sent the sample page or missing levels. Read the warning above.")
    sys.exit(1)
