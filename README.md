# Asif Chowdhury

Personal site for videos, photo albums and drone footage: one link to share.

**Live:** https://asifchowdhury1.github.io/travel/ · second design: [shelf.html](https://asifchowdhury1.github.io/travel/shelf.html)

## Technology
- Hand-written HTML, CSS and JavaScript. No framework, packages, build step, server, database or API keys.
- WebGL 2 and canvas for the globe on the home page.
- Videos are unlisted YouTube uploads played in a pop-up. Everything else is served from this repo.
- Hosted on GitHub Pages.

## Structure
| Path | What it is |
| --- | --- |
| `index.html` | Home page, the globe design |
| `shelf.html` | Second design, everything on a shelf |
| `thumbs/` | One 1600x900 JPEG per video, named by video id |
| `media/drone/` | Home Reel clips, posters and `clips.json` |
| `media/photos/` | `albums.json`, and one folder per album with photos, thumbnails and `album.json` |
| `media/globe-night.webp`, `media/globe-lines.bin` | Night-lights texture, and coastlines and borders |
| `hero.jpg`, `hero-cutout.webp` | About photo, and the cut-out that puts the heading behind the head |
| `fonts/` | Self-hosted fonts |
| `scripts/check_site.py` | Checks to run before pushing |
| `scripts/make_album.py` | Makes web copies of a folder of photos |
| `docs/` | Context, content steps and status |
| `.nojekyll` | Tells GitHub Pages to serve files as they are |

## Local setup
You need git and Python 3. Nothing to install for site work.

```bash
git clone https://github.com/asifchowdhury1/travel.git
cd travel
python3 -m http.server 8000
```
Open http://localhost:8000. Opening the HTML file directly does not work, because the page loads its lists with `fetch`.
The clone is about 1.5 GB on disk, including history.

Importing media needs more, on the computer that has the originals: `ffmpeg` for video, and Pillow with pillow-heif for photos. See [docs/CONTENT_WORKFLOW.md](docs/CONTENT_WORKFLOW.md).

## Testing
```bash
python3 scripts/check_site.py
```
It checks that every listed file exists, counts match, both pages list the same videos, the JavaScript parses (if Node is installed), no photo or clip carries location data, and the site is under 1 GB. Then check both pages in a browser at desktop and phone width.

## Deployment
GitHub Pages, "Deploy from a branch": branch `main`, folder `/ (root)`. There is no custom domain and no workflow file. **Every push to `main` goes live**, normally in 1 to 2 minutes.

```bash
gh api "repos/asifchowdhury1/travel/actions/runs?branch=main&per_page=1" --jq '.workflow_runs[0] | [.head_sha, .status, .conclusion] | @tsv'
```
Wait for `completed success` on your commit. Without `gh`, look at the repo's Actions tab. Browsers and GitHub cache files for up to about 10 minutes; adding `?v=<new number>` to the address gets a fresh page.

To undo a bad deploy: `git revert <commit>` and push.

## Working locally and in the cloud
GitHub is the source of truth. Claude Code Cloud is the primary place to develop the site. Local Claude Code is for importing media from the MacBook or the external drive. The two share nothing except what has been pushed.

| Use | For |
| --- | --- |
| Cloud, the default (claude.ai/code or the Code tab in the Claude phone app) | Design, fixes, features, text, and content already in the repo or on YouTube |
| Local, on the Mac | Importing photos, footage or frames from the computer or external drive |

**Cloud**
1. Start a session on `asifchowdhury1/travel`, from `main`.
2. Claude works on its own branch, pushes it and opens a pull request.
3. Look at the screenshots, since a pull request has no preview address. Merge it when you approve. That publishes it.

**Local**
1. Get the latest: `git switch main && git pull --ff-only`
2. Small, finished change: commit on `main`, then `git push`. That publishes it.
3. Larger or experimental change: `git switch -c <name>`, commit, `git push -u origin <name>`, open a pull request, and merge once Asif approves.

**Switching**
- Leaving the Mac: commit and push. Cloud sessions cannot see unpushed work.
- Back on the Mac: pull before anything else.
- To continue a cloud branch locally: `git fetch origin && git switch <branch>`
- If `git pull --ff-only` refuses, both sides changed. Merge `origin/main` and check the result. Do not force-push.
- Avoid having two sessions edit the same page at the same time.
- Large media: push in batches of about 60 photos, with the JSON lists last, so the site never lists a file that is not there yet.

**Cloud environment.** No setup script, environment variables, secrets or build command are needed. Python 3, Node, ffmpeg, Pillow and a Chromium browser for testing are already there.

Network access is limited to approved domains. These were added for this site on January 1, 2027, and are saved in the environment for later sessions:

| Domain | For |
| --- | --- |
| `asifchowdhury1.github.io` | Checking the live site after a deploy |
| `www.youtube.com`, `i.ytimg.com`, `www.google.com` | Loading the YouTube player and checking that videos are available |

What a cloud session still cannot do:
- **Play a video through.** The player opens with the right title and length, but the footage comes from `*.googlevideo.com`, which is not approved. Asif can add it in the environment's settings; until then, play a video yourself after a deploy that affects them.
- **Give a preview link.** Unpublished changes are shown as screenshots.
- **Test a real iPhone or Safari**, or judge how smooth the globe feels. Phone size is emulated in Chromium, and graphics run in software.
- **Reach the Mac or the external drive.** New photos and footage need a local session.

Claude Code reads `CLAUDE.md`. Codex and other agents read `AGENTS.md`. Both carry the same rules.
