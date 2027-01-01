#!/usr/bin/env python3
"""Check the site before pushing. Standard library only; run from anywhere.

Exits 1 if a listed file is missing, a count is wrong, the two pages disagree on
the videos, or a photo or clip still carries location data.
"""
import json
import os
import re
import shutil
import subprocess
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ("index.html", "shelf.html")
LIMIT_MB = 1000  # GitHub Pages limit for the published site
errors, notes = [], []


def path(p):
    return os.path.join(ROOT, p)


def need(p, why):
    if not os.path.isfile(path(p)):
        errors.append(f"missing {p} ({why})")


def films(page):
    s = open(path(page), encoding="utf-8").read()
    rows = re.findall(r"\{id:'([^']+)'.*?yt:'([^']+)'", s)
    if not rows:
        errors.append(f"{page}: no videos found")
    for p in re.findall(r'(?:src|href)="([^"#$:]+)"', s) + re.findall(r"url\(([\w./-]+)\)", s):
        need(p.split("?")[0], page)
    if shutil.which("node"):
        js = re.search(r"<script>([\s\S]*?)</script>", s).group(1)
        r = subprocess.run(["node", "-e", "new Function(require('fs').readFileSync(0,'utf8'))"],
                           input=js, text=True, capture_output=True)
        if r.returncode:
            errors.append(f"{page}: JavaScript does not parse: {r.stderr.strip().splitlines()[-1]}")
    return rows


def jpeg_has_gps(p):
    """True if the EXIF block has a GPS directory (tag 0x8825)."""
    b = open(path(p), "rb").read(70000)
    i = b.find(b"Exif\0\0")
    if i < 0:
        return False
    t = b[i + 6:]
    e = ">" if t[:2] == b"MM" else "<"
    try:
        o = struct.unpack(e + "I", t[4:8])[0]
        n = struct.unpack(e + "H", t[o:o + 2])[0]
        return any(struct.unpack(e + "H", t[o + 2 + 12 * k:o + 4 + 12 * k])[0] == 0x8825 for k in range(n))
    except struct.error:
        return False


def check_clip(p):
    b = open(path(p), "rb").read()
    m = b.find(b"mdat")
    head = b[:m]
    if b"moov" not in head:
        errors.append(f"{p}: not web-optimized (encode with -movflags +faststart)")
    if b"\xa9xyz" in head or b"location" in head or b"SN=" in head:
        errors.append(f"{p}: carries location or device data (strip with -map_metadata -1)")


lists = {p: films(p) for p in PAGES}
if lists[PAGES[0]] != lists[PAGES[1]]:
    errors.append("index.html and shelf.html list different videos (same order, ids and YouTube ids expected)")
for fid, _ in lists[PAGES[0]]:
    need(f"thumbs/{fid}.jpg", "video thumbnail")

clips = json.load(open(path("media/drone/clips.json"), encoding="utf-8"))
for c in clips:
    need(c["src"], "clips.json")
    need(c["poster"], "clips.json")
    if os.path.isfile(path(c["src"])):
        check_clip(c["src"])

albums = json.load(open(path("media/photos/albums.json"), encoding="utf-8"))
index = open(path("index.html"), encoding="utf-8").read()
photos = 0
for a in albums:
    need(a["cover"], "albums.json cover")
    need(a["json"], "albums.json")
    al = json.load(open(path(a["json"]), encoding="utf-8"))
    photos += len(al["photos"])
    if a["count"] != len(al["photos"]):
        errors.append(f"{a['id']}: albums.json says {a['count']} photos, album.json has {len(al['photos'])}")
    if f"'{a['id']}':{{at:" not in index:
        notes.append(f"{a['id']}: no entry in albumAt (index.html), so it has no stop on the globe")
    for p in al["photos"]:
        for f in (p["src"], p["thumb"]):
            need(f, a["id"])
            if os.path.isfile(path(f)) and jpeg_has_gps(f):
                errors.append(f"{f}: contains GPS location")

size = 0
for d, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in (".git", ".claude")]
    size += sum(os.path.getsize(os.path.join(d, f)) for f in files)
mb = size / 1e6
if mb > LIMIT_MB:
    errors.append(f"site is {mb:.0f} MB, over the 1 GB GitHub Pages limit")
elif mb > LIMIT_MB * .9:
    notes.append("site is over 90% of the 1 GB GitHub Pages limit")

print(f"{len(lists[PAGES[0]])} videos, {len(albums)} albums, {photos} photos, {len(clips)} clips, {mb:.0f} MB")
for n in notes:
    print("note: ", n)
for e in errors:
    print("ERROR:", e)
print("FAILED" if errors else "OK")
sys.exit(bool(errors))
