# Project context

Background for anyone picking this project up. Drawn from Asif's conversations with Claude between December 17 and 29, 2026, and from the code. Later decisions replace earlier ones.

This file is public. It leaves out personal details on purpose.

## Purpose
- **Start (Dec 17):** a good-looking page for his travel videos, so he can send one link when someone asks for them.
- **Now (since Dec 19):** not only travel. A home for his videos, photo albums and drone footage, added to over time. The site is called **Asif Chowdhury**, under the line "The life of".
- It is a long-running work in progress.

## Confirmed preferences
Design
- Modern and impressive, with something moving, and still easy for anyone to use.
- New ideas matter more than more animation. Scrolling is welcome when it helps.
- Dark. A bright front screen was rejected (Dec 28).
- No orange (Dec 28). It was the accent color of the second design.
- He does not want most video thumbnails shown large, because he does not think they are strong enough (Dec 29).
- He liked colors matched to each video's thumbnail.

Words
- Simple, never corny. He rejected a caption listing mountain passes and stadiums, and asked for basic descriptions.
- What he says in chat is context, not copy. This was a repeated correction.
- About is only "Hi, I'm Asif." and a button. He tried intro lines and dropped them.
- The spinning badge shows only his name.
- American spelling. Season in parentheses: "Texas 2021 (Summer)".
- Button text is simply "Watch" or "Start watching".

Structure
- One **Videos** section. No category labels such as films or recaps, no drone gallery, no placeholders (Dec 19).
- Videos are newest first. Album order is his choice: Qatar, Saudi Arabia, Bangladesh, Sonargaon.
- He will say when he wants a new section or feature.

Working style
- He checks the live site in Chrome and expects requested changes to be there.
- He prefers plain-language explanations, with the technical work done for him.

Rules for choosing photos and drone clips are in [CONTENT_WORKFLOW.md](CONTENT_WORKFLOW.md).

## Design history
| Dates | Design | Where | What he said |
| --- | --- | --- | --- |
| Dec 17 | First page: dark green and coral, film cards. Called "Postcards in Motion", then "Miles in Frame", then "Asif's Travels" | commits `c5e6c05` to `4c7cd04` | "Boring", "basic" |
| Dec 18 to 28 | Cinematic dark theme with an orange accent, film grain and a clip reel. Renamed "Asif Chowdhury" on Dec 19 | branch `old-design` | Liked it at first, later wanted something better |
| Dec 28 | Scrolling design: footage playing inside the letters of his name, a full-screen color for each video. First bright, then dark | branch `scroll-design` | "Okay"; thumbnails too big |
| Dec 29 | **Shelf**: videos as illustrated tapes, albums as photo books, footage on the wall behind | `shelf.html`, live. Branch `shelf-design` has it as the home page | "This is cool too" |
| Dec 29 | **Globe**: videos and albums at their places on Earth at night | `index.html`, live | No overall verdict yet. Asked for Medina to be added |

The saved branches have no web address. To see one: `git switch old-design`, run the local server, then `git switch main`. They are snapshots and do not receive new content. The branch `europe-thumb` only delivered one thumbnail, which is already on `main`.

## How the globe works (`index.html`)
- **Opening:** the Home Reel fills the screen. Scrolling shrinks it to a dot over Dhaka while the camera pulls back to show Earth.
- **Stops:** scrolling flies between places: the four albums in `albums.json` order, then the videos in `films` order. Each stop shows a title, place, small picture and a play or open button, with labeled pins and flight lines.
- **After the last stop:** a normal list of all videos with year buttons, all albums, and About.
- **Shortcuts:** Videos, Photos and About at the top, and on wide screens a list of stops on the right. Pins can be clicked. Each stop has an address such as `#stop-england-2024`.
- **Drawing:** a WebGL 2 shader draws the globe from `media/globe-night.webp` (NASA night lights). A canvas above it draws coastlines from `media/globe-lines.bin`, pins and lines. `measure()` makes one camera position per section, and `frame()` moves between them with the scroll.
- **Without WebGL 2**, the lights are missing, but lines, pins and all content still work.

`globe-lines.bin` is a list of 16-bit integers: the number of coastlines, then for each line its point count and longitude, latitude pairs multiplied by 182. Coastlines come first, then borders. The script that made it was not kept.

## How the shelf works (`shelf.html`)
- One screen on a computer, no scrolling. Pointing at a tape or book slides it out with a small picture and details. Clicking opens it.
- Longer videos are thicker tapes. Each has its own color, lettering and drawn scene.
- Year buttons slide other items down behind the shelf.
- On phones the tapes lie in a stack that scrolls.

## Shared by both pages
- **Home Reel:** two video elements crossfade through `clips.json`, loading only the current and next clip. It pauses when hidden. If the list is empty, video thumbnails rotate instead. The corner shows only the city.
- **Player:** a YouTube pop-up with previous and next.
- **Albums:** a grid, then a full-screen viewer with arrows, keyboard and swipe.
- **Back** closes the top layer instead of leaving the site.
- **Phones** (860 px and below) have their own layouts. The list of stops is hidden on the globe page.
- **Reduced motion:** animations are off and the reel shows a still.
- JSON lists are fetched fresh every time. Thumbnails use a `?v=` number instead.

The two pages share no code. A fix to a shared behavior must be made in both.

## Decisions and reasons
| Decision | Why |
| --- | --- |
| GitHub Pages | Free, and the site is static |
| YouTube unlisted, not Google Photos | Google Photos links failed on a phone and took people away from the site |
| `www.youtube.com/embed` | The no-cookie player showed the videos as unavailable |
| Photos in the repo, not linked albums | They work on every phone and match the site |
| Photos at 2000 px and 800 px | Looks sharp, loads fast, about 0.7 MB per photo in total |
| All photo metadata removed | The site is public |
| Senior Year has no pin | Left off the map on purpose |
| Address still ends in `/travel` | Renaming the repo would break links he has shared |
| Site work needs only the repo | It can be done from any computer or in the cloud |

## Content, as of December 29, 2026
10 videos: Farm 2026, England 2024, Senior Year (2021–22), Texas 2021 (Summer), Texas 2021 (Winter), Bangladesh 2018, Europe 2017, Atlanta 2017, Pacific Northwest 2017, Europe 2016.

4 albums, 838 photos: Qatar 2026 (51), Saudi Arabia 2026 (223), Bangladesh 2026 (397), Sonargaon 2026 (167).

28 Home Reel clips, all from Bangladesh: Dhaka, Suagazi and Sonargaon.

## Assumptions, not confirmed by him
- Pin positions for Suagazi, Oregon, Northern California and Germany are approximate.
- Europe 2017 as Madrid, Lisbon and Barcelona, and England 2024 as London, Cambridge and Manchester, were read from the footage. He was asked about Europe 2017 and did not correct it.
- "The farm" in Texas 2021 (Summer) is pinned at Centerville, the same place as Farm 2026.
