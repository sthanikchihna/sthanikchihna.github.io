"""Checks every species before publishing and explains problems in plain words.

Errors stop the build, so the live site stays as it was. Notes do not stop it.
"""
import json, os, re, sys, urllib.request
import yaml
from species import ROOT, FOLDER, load, published

errors, notes = [], []
IMAGES = (".jpg", ".jpeg", ".png", ".webp")
SOUNDS = (".mp3", ".wav", ".m4a", ".ogg")


def media(who, what, path, kinds):
    if not path:
        return
    if not (ROOT / "assets" / path).is_file():
        errors.append(f"{who}: the {what} file '{path}' was not found. Upload it again.")
    elif not path.lower().endswith(kinds):
        errors.append(f"{who}: the {what} file '{path}' is the wrong type. Use {' or '.join(kinds[:2])}.")


def rows(data, key):
    return [r for r in (data.get(key) or []) if isinstance(r, dict)]


try:
    pages = load()
except yaml.YAMLError as e:
    print(f"::error::A species file could not be read: {str(e).splitlines()[0]}")
    sys.exit(1)

seen = {}
for name, d in pages:
    who = d.get("title") or name
    code = str(d.get("code") or "").strip()
    if code in seen and code:
        errors.append(f"{who}: code {code} is already used by {seen[code]}. Choose another code.")
    seen.setdefault(code, who)
    if not published(d):
        continue
    if not re.fullmatch(r"[A-Z][0-9]{3}", code):
        errors.append(f"{who}: needs a short code such as B014 before it can be published.")
    media(who, "main photo", d.get("hero"), IMAGES)
    for p in rows(d, "photos"):
        media(who, "photo", p.get("file"), IMAGES)
        if not p.get("creator") or not p.get("licence"):
            notes.append(f"{who}: a gallery photo has no photographer or licence.")
    for s in rows(d, "sounds"):
        media(who, "sound", s.get("file"), SOUNDS)
        if not s.get("credit") or not s.get("licence"):
            notes.append(f"{who}: a sound has no recordist or licence.")
    for l in rows(d, "lookalikes"):
        media(who, "look-alike photo", l.get("image"), IMAGES)
    for i, q in enumerate(rows(d, "quiz"), 1):
        n = len(q.get("options") or [])
        if not n or not 1 <= int(q.get("answer") or 0) <= n:
            errors.append(f"{who}: quiz question {i} needs a correct option number between 1 and {n or 'the number of options'}.")
        for k in ("sound_a", "sound_b"):
            media(who, "quiz sound", q.get(k), SOUNDS)
    text = " ".join(str(r.get(k) or "") for key in ("photos", "sounds", "lookalikes", "videos")
                    for r in rows(d, key) for k in ("licence", "credit")) + " " + str(d.get("hero_credit") or "")
    if re.search(r"\bBY-NC|\bCC[ -]?NC|NonCommercial", text, re.I):
        errors.append(f"{who}: uses non-commercial (NC) media. Replace it, or get permission and choose 'Used with permission'.")
    if not d.get("hero"):
        notes.append(f"{who}: has no main photo.")
    elif not d.get("hero_credit"):
        notes.append(f"{who}: the main photo has no credit line.")
    if d.get("sample"):
        notes.append(f"{who}: still shows the 'sample page' note.")

names = {n for n, _ in pages}
for p in FOLDER.glob("*.*.md"):
    if not p.name.startswith("_") and p.name.split(".")[0] not in names:
        errors.append(f"{p.name}: has no English page with the same file name.")

# Printed codes must keep working: compare with the codes on the live site.
if len(sys.argv) > 1:
    try:
        with urllib.request.urlopen(sys.argv[1].rstrip("/") + "/qr/codes.json", timeout=10) as r:
            live = json.load(r)
        now = {d["code"].strip(): n for n, d in pages if published(d) and d.get("code")}
        for c, n in live.items():
            if c not in now:
                notes.append(f"Code {c} ({n}) was live and is now gone. Any printed bookmark with it will stop working.")
            elif now[c] != n:
                notes.append(f"Code {c} used to open {n} and now opens {now[c]}. Check this is intended.")
    except Exception:
        pass  # first build, or the site is not reachable

for n in notes:
    print(f"::warning::{n}")
for e in errors:
    print(f"::error::{e}")
summary = os.environ.get("GITHUB_STEP_SUMMARY")
if summary:
    with open(summary, "a", encoding="utf-8") as f:
        f.write("## Species check\n\n")
        f.write("".join(f"- ❌ {e}\n" for e in errors) + "".join(f"- ⚠️ {n}\n" for n in notes) or "Everything looks good.\n")
        if errors:
            f.write("\nNothing was published. Fix the ❌ items in the editor and save again.\n")
print(f"{len(pages)} species checked, {len(errors)} error(s), {len(notes)} note(s)")
sys.exit(1 if errors else 0)
