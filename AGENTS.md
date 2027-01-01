# Instructions for coding agents

Asif Chowdhury's personal site: videos, photo albums and drone footage.
Live at https://asifchowdhury1.github.io/travel/. Plain HTML, CSS and JavaScript, no build step.

This file holds the rules every agent follows. `CLAUDE.md` imports it, so edit shared rules here only.

More detail, read when the task needs it:
- `docs/PROJECT_CONTEXT.md`: design history, decisions, how the globe and shelf work. Read before any design change.
- `docs/CONTENT_WORKFLOW.md`: exact steps for videos, albums, thumbnails, drone clips. Read before adding content.
- `docs/PROJECT_STATUS.md`: current state, known issues, open decisions. Update it when one changes.
- `README.md`: structure, setup, git and deployment.

## Layout
- `index.html`: the live home page, the globe. All of its CSS and JS are inside it.
- `shelf.html`: a second complete design, also live. Asif has not chosen between them, so keep both working.
- `media/drone/clips.json`: the Home Reel, the rotating drone clips (Asif also says "front page list").
- `media/photos/albums.json` and `media/photos/<album>/album.json`: the photo albums.
- `thumbs/<video id>.jpg`: video thumbnails. `fonts/`: self-hosted fonts.
- Videos play from YouTube (unlisted) and are not in the repo.

The `films` list exists in both pages. Change a video in both.

## Commands
```bash
python3 -m http.server 8000     # then open http://localhost:8000 (file:// does not work)
python3 scripts/check_site.py   # run before every push
```

## Before you push
1. `python3 scripts/check_site.py` prints OK.
2. For page changes, open both pages at desktop and phone width (about 390 px): scroll the globe, play a video, open an album and a photo, press Back. No console errors.
3. Say what you could not test. YouTube is often blocked in cloud sessions.

## Git and deployment
- A push to `main` is a deploy. GitHub Pages serves the root of `main`, usually live in 1 to 2 minutes.
- Start from the latest `main`. Never force-push `main` or rewrite history without Asif's explicit approval.
- Cloud sessions work on a branch and open a pull request. Merging it publishes. Say clearly that the change is not live until then.
- **Never put experimental designs or incomplete changes on the live site without Asif's approval.** Keep them on a branch, show him (screenshots work on his phone), and wait for a clear yes before merging or pushing to `main`.
- Local sessions may push small, finished changes he asked for straight to `main`. Use a branch for redesigns and anything risky.
- Batch changes into one push. Several quick pushes cancel each other's deploys.
- Before telling Asif to refresh, confirm the deploy succeeded for your commit, then give a link with a new `?v=` number.
- Keep the branches `old-design`, `scroll-design` and `shelf-design`. They are the saved designs.

## Asif's rules
- What he says in chat is background, not website copy. Only add or change wording he asks for.
- Copy stays short, plain and never corny.
- No placeholders, "coming soon" cards, new sections or helper pages unless he asks.
- Dark, with nothing bright on the front. No orange. Do not show video thumbnails large.
- Easy to use matters as much as looking impressive. Phones matter.
- Keep existing media and saved designs. Remove only the content he names. The current albums have been reviewed.
- Do the technical work yourself and explain results in plain language.
- He checks the live site in Chrome, so finish the job: a finished change he asked for should reach the live site, not stop at a local edit. Experiments and unfinished work wait for his approval.

## Constraints
- The repo and everything in it are public, including these docs and every commit. Never commit credentials, originals, private paths, private plans or notes about people.
- Strip metadata, above all GPS, from every photo and clip.
- The published site must stay under 1 GB. `check_site.py` prints the size.
- Do not rename the repo: it would change the address he has shared.
- Do not add a pin for Senior Year, which is left off the map on purpose.
- Use `www.youtube.com/embed` for videos. The `youtube-nocookie.com` player showed them as unavailable.
