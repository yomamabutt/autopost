---
name: tiny-genius
description: Make the next Tiny Genius random-facts videos (vertical 2D explainers with narrator, sidekick, sound effects and captions) for TikTok, Instagram Reels and YouTube Shorts. Use when the user says "next 3 vids", "make more videos", names Tiny Genius, or asks to restyle one.
---

# Tiny Genius videos

Work in `reels/`. Copy the newest reel folder as a starting point; `reels/README.md` has the commands.

## Rules for every video
- 61 to 80 seconds. TikTok only pays for videos over 1 minute.
- **The hook is a question** ("Why do your ears pop on a plane?"). Question hooks beat statements on all three apps in the first nine videos.
- Accurate facts first, then jokes: a few silly beats, like the sausage-stylus one. Say "most", "about" or "roughly" when that is the truth.
- The narrator (cap, blue shirt) explains. The sidekick (red shirt) speaks 3 to 5 short lines, saying what the viewer is thinking.
- Give most lines a sound effect on the exact word. The engine adds whooshes and camera cuts by itself.
- `cover` repeats the hook and `question` asks viewers something easy to answer. Both show on the end screen; the last line uses scene `ask`.
- Do not repeat a topic. Done: plane windows, fake coins, microwave, headphones, blue sky, gloves on phones, onions, fridge, GPS, tickling, manhole covers, bread in the fridge, ice, ears on planes, bananas.

## Steps
1. `bash reels/tools/setup.sh` if the tools are not installed yet.
2. Write `script.json` (about 205 to 220 words) and one drawing function per scene in `render.py`.
3. Run `tts.py`, then read its "check" lines: they show words the speech checker heard differently.
4. Run `sheet.py` and look at the sheet. Fix overlaps, text past the card edge, and pictures that contradict the narration.
5. Render, then check length, 1080x1920, and that there are no silent gaps.
6. Add the caption, hashtags, YouTube title and pinned comment to `POSTING_KIT.txt`, and send the videos.

Never post, or buy views or followers. The user approves and posts.
