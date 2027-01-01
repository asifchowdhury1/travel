# Adding and changing content

## Which kind of change is it?
| | Already in GitHub or on YouTube | New from the Mac or external drive |
| --- | --- | --- |
| Examples | Reorder albums, change a cover, edit text, remove a photo, add a video whose link and thumbnail exist | New album, new drone clip, thumbnail from original footage |
| Where | Cloud or local | Local only |
| Drive needed | No | Yes, unless the files are on the Mac |
| Work | Edit JSON or HTML | Make web copies first, then edit JSON or HTML |

Originals never go into the repo. Only resized, metadata-free copies do. Finished videos never go in at all: they live on YouTube.

After any change: `python3 scripts/check_site.py`, look at both pages, push. See the README for deploying.

## Add a video
1. Upload it to YouTube as **Unlisted**, with embedding allowed. The id is the part after `youtu.be/`.
2. Choose an id such as `england-2024`. Save the thumbnail as `thumbs/<id>.jpg` (below).
3. Add an entry to `films` in **both** pages, in the same position. The list is newest first.

`index.html`:
```js
{id:'england-2024',at:[52.6,-1.2,2.9],pins:[['London',51.51,-.13,'l'],['Cambridge',52.2,.12,'r']],line:1,
 t:'England 2024',y:2024,dur:'2:59',where:'London and Cambridge',d:'A trip to London and Cambridge.',yt:'YOUTUBE_ID'},
```
`shelf.html`:
```js
{id:'england-2024',c:'#1d4f8c',k:'#f2f6fc',f:'josefin',a:'england',
 t:'England 2024',y:2024,dur:'2:59',where:'London and Cambridge',d:'A trip to London and Cambridge.',yt:'YOUTUBE_ID'},
```

| Field | Meaning |
| --- | --- |
| `t`, `y`, `dur` | Title, year, length as `m:ss` |
| `where`, `d` | Places, and one plain sentence. Use places Asif confirmed, and tell him about any you guessed |
| `ys`, `yl` | Only for a video covering several years: all years for the year buttons, and the label (`[2021,2022]`, `'2021–22'`) |
| `at` | Where the globe stops: latitude, longitude, zoom (about 1 is far, 3 is close) |
| `pins` | `[name, latitude, longitude, side]`, label on the `'l'` or `'r'`. Use `[]` for no pins |
| `line:1` | Joins the pins with a line |
| `c`, `k` | Tape color and lettering color |
| `f` | Lettering font: one declared at the top of `shelf.html` |
| `a` | Name of a scene in `art` in `shelf.html`. Draw a new one as SVG, 120x160, subject inside x 30-90 and y 45-115, sky left empty |

Year buttons, the globe's list of stops and tape thickness update by themselves.

## Thumbnails
- 1600x900 JPEG, sharp, no on-screen text, no strangers' faces up close, preferably an iconic view.
- From a video file:
```bash
ffmpeg -ss 2:22 -i film.mp4 -frames:v 1 -vf "scale=1600:900:force_original_aspect_ratio=increase,crop=1600:900" -map_metadata -1 -q:v 3 thumbs/<id>.jpg
```
- Look at several frames around the chosen time and take the sharpest.
- Without the original file, a local session can take the frame from Asif's own YouTube upload with `yt-dlp`. Ask him first; it is slightly softer.
- A tall picture goes in the middle with a blurred copy filling the sides.
- **When replacing one**, raise the number in `thumb=f=>...?v=5` in both pages, or visitors keep seeing the old one.

## Add a photo album
Local session, with the photos in one folder. Photos only: exported Google Photos albums often include video clips, which are skipped.

1. **Take out near-duplicates.** Work on a copy of the folder or a list, never on the originals.
   - Same people, same background: keep the best one (sharp, eyes open).
   - Same people, different background: keep both.
   - Same view several times: keep one. Clearly different angles stay.
   - The same food at different meals counts as different.
   - Remove only duplicates. Everything else stays unless Asif says so.
2. **Hold back anything private** and ask: identity documents, booking codes, street addresses, readable messages, precise locations on a screen.
3. **Make the web copies** from a folder holding just the keepers:
```bash
python3 -m venv .venv && .venv/bin/pip install pillow pillow-heif
.venv/bin/python scripts/make_album.py "<folder>" japan-2027 "Japan 2027" "Tokyo, Japan"
```
   This writes `001.jpg` (2000 px) and `001-t.jpg` (800 px) and so on, fixes rotation, drops all metadata, and writes `album.json`. Order follows the file names, which is the order Asif sees in Finder. Do not sort by the photo's date: camera and phone clocks have disagreed by about 12 hours.
4. **List it** in `media/photos/albums.json`:
```json
{"id":"japan-2027","title":"Japan 2027","place":"Tokyo, Japan","cover":"media/photos/japan-2027/012-t.jpg","count":120,"json":"media/photos/japan-2027/album.json"}
```
   Order in this file is order on the site. The year in `title` is used by the globe and by the shelf's year buttons.
5. **Put it on the globe**: add it to `albumAt` in `index.html`, with the same `at`, `pins` and `line` as a video. Without this it appears only in the list below the globe. The shelf picks it up by itself.
6. If the cover crops badly, set its position in `pos`. Each page has its own.
7. Push photos in batches of about 60, and the JSON files last.
8. **Send Asif a numbered review list**: blurry, very dark, maybe accidental, strangers up close, personal. Use the numbers shown in the photo viewer.

## Change an existing album
- Viewer numbers are positions in `album.json`, **not** file names. After a removal, later numbers move up by one.
- Remove: delete the entry, `git rm` both files, lower `count` in `albums.json`.
- Add one: use an unused file number, insert the entry where it belongs, raise `count`.
- Reorder or change the cover: edit the JSON only. Do not re-encode or rename files.
- Never rewrite git history without Asif's explicit approval.

## Home Reel (drone clips on the front page)
Order in `media/drone/clips.json` is play order. Asif may refer to a clip by its number in that order, by description, or by file path and time.

Rules for every clip:
- The camera moves, and keeps moving to the end. No hovering, and no fly-then-stop.
- No panning or tilting. Cut before it starts.
- Scenery, not people. Varied, with few repeats, and no similar subjects back to back. At most one White House (Suagazi) clip.
- Avoid straight-down rooftops, hazy shots and plain green roofs.

```bash
ffmpeg -ss 0:30 -t 10 -i source.mp4 -an -vf "scale='min(1920,iw)':-2,fps=30" -c:v libx264 -preset slow -crf 26 -pix_fmt yuv420p -map_metadata -1 -movflags +faststart media/drone/bd-48.mp4
ffmpeg -ss 1 -i media/drone/bd-48.mp4 -frames:v 1 -vf scale=1600:-2 -q:v 3 media/drone/bd-48.jpg
```
Aim for 6 to 10 seconds and under 6 MB. `-map_metadata -1` matters: drone files carry location and device details.

```json
{"src":"media/drone/bd-48.mp4","poster":"media/drone/bd-48.jpg","title":"Short name","where":"Dhaka, Bangladesh","place":"Bangladesh"}
```
Only `where` is shown, and it must name the city. Use a new file name for every new clip so browsers do not play an old one.

## Add or fix a place on the globe
Destinations are not a separate list. They are the `pins` of each video and album. Add the city to `pins`, set `line:1` if there are several, and adjust `at` so they all fit. Check at phone width too.
