"""Make print-ready SVG QR codes. The build runs this by itself; you never need to.

Usage: python tools/make_qr.py SITE_ADDRESS OUTPUT_FOLDER
"""
import json, pathlib, sys
import segno
from species import load, published

site = sys.argv[1].rstrip("/")
out = pathlib.Path(sys.argv[2]) / "qr"
out.mkdir(parents=True, exist_ok=True)
codes = {}
for name, data in load():
    if published(data) and data.get("code"):
        code = data["code"].strip()
        segno.make(f"{site}/q/{code}/", error="q", micro=False).save(
            out / f"{code}.svg", scale=10, border=4, dark="#000000", light="#ffffff")
        codes[code] = name
(out / "codes.json").write_text(json.dumps(codes))
print(f"{len(codes)} QR code(s) made")
