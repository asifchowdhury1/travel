#!/usr/bin/env python3
"""Make web copies of a folder of photos and write its album.json.

    pip install pillow pillow-heif      (in a virtual environment)
    python scripts/make_album.py SOURCE_FOLDER ALBUM_ID "Title 2026" "City, Country"

SOURCE_FOLDER should hold only the photos to publish, near-duplicates already taken out.
Originals are only read. Photos follow file-name order. Writes media/photos/ALBUM_ID/
and stops if that folder exists. albums.json and index.html are edited by hand
(see docs/CONTENT_WORKFLOW.md).
"""
import io
import json
import os
import re
import sys

from PIL import Image, ImageCms, ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()
if len(sys.argv) != 5:
    sys.exit(__doc__)
source, album, title, place = sys.argv[1:]
if not re.fullmatch(r"[a-z0-9-]+", album):
    sys.exit("ALBUM_ID: lowercase letters, digits and hyphens only, like qatar-2026")
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rel = f"media/photos/{album}"
out = os.path.join(root, rel)


def natural(name):
    return [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", name)]


names = sorted((n for n in os.listdir(source)
                if not n.startswith(".") and n.lower().endswith((".jpg", ".jpeg", ".png", ".heic"))), key=natural)
if not names:
    sys.exit("no photos found")
os.makedirs(out)  # fails on purpose if the album already exists

srgb = ImageCms.createProfile("sRGB")
photos = []
for i, name in enumerate(names, 1):
    im = ImageOps.exif_transpose(Image.open(os.path.join(source, name)))
    icc = im.info.get("icc_profile")
    im = im.convert("RGB") if im.mode != "RGB" else im
    if icc:
        try:
            im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), srgb)
        except ImageCms.PyCMSError:
            print("color profile skipped:", name)
    entry = {}
    for key, suffix, edge, quality in (("src", "", 2000, 82), ("thumb", "-t", 800, 78)):
        small = im.copy()
        small.thumbnail((edge, edge), Image.LANCZOS)
        clean = Image.new("RGB", small.size)  # a new image carries no metadata
        clean.paste(small)
        clean.save(os.path.join(out, f"{i:03}{suffix}.jpg"), quality=quality, optimize=True, progressive=True)
        entry[key] = f"{rel}/{i:03}{suffix}.jpg"
        if key == "src":
            w, h = clean.size
    photos.append({**entry, "w": w, "h": h})
    print(f"{i:03}  {name}")

with open(os.path.join(out, "album.json"), "w", encoding="utf-8") as f:
    json.dump({"title": title, "place": place, "photos": photos}, f, ensure_ascii=False, indent=1)
print(f"{len(photos)} photos in {rel}")
