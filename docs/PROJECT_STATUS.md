# Project status

Last updated January 1, 2027. Update this file when something here changes.

## Current state
- Live and working: https://asifchowdhury1.github.io/travel/, deployed from `main`.
- Two designs are live: the globe (`index.html`) and the shelf (`shelf.html`).
- 10 videos, 4 albums with 838 photos, 28 drone clips.
- Size: about 683 MB of the 1 GB limit, which leaves room for roughly 450 more photos.
- Claude Code Cloud is the primary development environment. Local Claude Code is used to import media from the MacBook or the external drive.

## Verified
**On the Mac, January 1, 2027**, from a fresh clone: every listed file is present and the live pages match the repo. In Chrome at desktop and phone size, all 14 globe stops, the player, albums, photo viewer and Back button worked, with no errors. All 10 YouTube videos allow embedding, and one was played through the pop-up.

**In Claude Code Cloud, January 1, 2027:**
- `check_site.py` passed, and the live pages and the album and clip lists matched `main`.
- Both designs were tested in Chromium at desktop and emulated iPhone size, with no page errors: the Home Reel, all 14 globe stops, the first album on each page, the photo viewer and Back.
- YouTube reports all 10 videos as available. The player was opened on the live globe page and showed the right title and length, but the footage did not play because its domain is not approved.

**Not checked anywhere:** a real iPhone, or Safari.

## Needs Asif
1. **Choose the globe or the shelf.** Until then new content goes into both. When he chooses, that design becomes `index.html`; ask before removing the other.
2. **Confirm the approximate pins**: Suagazi, Oregon, Northern California, Germany, and "the farm" in Texas 2021 (Summer).

## Known limitations
- Cloud sessions cannot play YouTube footage, give a preview link, test Safari or a real iPhone, or reach the Mac and external drive. Approved domains and details are in the [README](../README.md#working-locally-and-in-the-cloud).
- The `films` list and shared code are duplicated in the two pages.
- The repo holds about 800 MB of history as well as the files, so a clone is large.
- At the current rate the site fits about two more large albums. After that, photos need another host, or smaller copies.
- Share previews always show the Europe 2016 thumbnail.
- Old `._*` files from macOS are in the repo. They are harmless and can be deleted.
- `favicon-512.png` is not used by any page.
- Files in this repo, including these docs, can also be opened under the live address.

## Unfinished work
None in progress. Asif says when he wants something new; do not add features or sections ahead of that.
